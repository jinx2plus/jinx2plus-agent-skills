"""Attach MOCTLINKALL geometry to one office's Excel worksheet."""

import argparse
from contextlib import closing
import csv
import io
import os
from pathlib import Path
import sqlite3
import subprocess
from uuid import uuid4

import geopandas as gpd
import pandas as pd
import pyogrio
import shapely
from openpyxl import load_workbook
from shapely.geometry import MultiLineString


LAYER = 'risk_segments'
CRS = 'EPSG:32652'


def link_id(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'LINK_ID must be nonempty Excel text: {value!r}')
    return value.strip()


def load_sheet(path, sheet, link_column):
    with closing(load_workbook(path, read_only=True, data_only=True)) as workbook:
        if sheet is None and len(workbook.sheetnames) != 1:
            raise ValueError(f'Select --sheet from {workbook.sheetnames}')
        table = workbook[sheet] if sheet else workbook.active
        header, *body = table.values
    names = [name for name in header if name is not None]
    if (not all(isinstance(name, str) and name.strip() for name in names)
            or len(names) != len({name.casefold() for name in names})
            or {'fid', 'geom', 'geometry'} & {name.casefold() for name in names}
            or not {'LINK_ID', link_column}.issubset(names)):
        raise ValueError('Invalid header or missing LINK_ID/link-list column')
    if any(name is None and val is not None for row in body for name, val in zip(header, row)):
        raise ValueError('Values found under a blank worksheet header')
    records = [tuple(val for name, val in zip(header, row) if name is not None)
               for row in body if any(val is not None for val in row)]
    if not records:
        raise ValueError('No segment rows')
    segments = []
    for record in records:
        fields = dict(zip(names, record))
        ids = tuple(map(link_id, link_id(fields[link_column]).split('|')))
        if len(ids) != len(set(ids)) or link_id(fields['LINK_ID']) not in ids:
            raise ValueError(f'Invalid link list for {fields["LINK_ID"]}')
        if fields.get('대표_LINK_ID') is not None and link_id(fields['대표_LINK_ID']) not in ids:
            raise ValueError(f'Representative LINK_ID is not part of {fields["LINK_ID"]}')
        if fields.get('전체링크수') is not None and fields['전체링크수'] != len(ids):
            raise ValueError(f'Link count differs for {fields["LINK_ID"]}')
        segments.append(ids)
    return names, records, segments


def sql_literal(value):
    return "'" + value.replace("'", "''") + "'"


def db_links(args, ids, where):
    joined = ','.join(sql_literal(item) for item in sorted(ids))
    command = [args.psql, '-X', '-q', '-w', '-A', '-t', '--csv', '-v', 'ON_ERROR_STOP=1']
    env = dict(os.environ, PGCLIENTENCODING='UTF8', PGCONNECT_TIMEOUT='10')
    if args.pg_service:
        env['PGSERVICE'] = args.pg_service
    sql = f"""
    BEGIN READ ONLY;
    SHOW transaction_read_only;
    SET LOCAL statement_timeout = '60s';
    SET LOCAL standard_conforming_strings = on;
    SELECT "LINK_ID", ST_SRID(geom), ST_Zmflag(geom),
           encode(ST_AsBinary(ST_Force2D(geom)), 'hex')
    FROM public."MOCTLINKALL" WHERE {where} AND "LINK_ID" IN ({joined});
    COMMIT;
    """
    result = subprocess.run(command, input=sql.encode('utf-8'), env=env, capture_output=True, timeout=75)
    if result.returncode:
        raise RuntimeError(f'Read-only MOCTLINKALL query failed (psql {result.returncode})')
    rows = csv.reader(io.StringIO(result.stdout.decode('utf-8')))
    if next(rows, None) != ['on']:
        raise RuntimeError('PostgreSQL transaction_read_only was not on')
    for key, srid, zmflag, wkb in rows:
        if srid != '32652' or zmflag not in ('0', '1') or not wkb:
            raise ValueError(f'Invalid source row {key}: SRID={srid}, ZM={zmflag}, WKB={bool(wkb)}')
        yield key, shapely.from_wkb(bytes.fromhex(wkb))


def file_links(args, ids, where):
    path = args.network.resolve()
    wal = path.with_name(path.name + '-wal')
    if wal.exists() and wal.stat().st_size:
        raise ValueError('Network GeoPackage has an active WAL')
    with closing(sqlite3.connect(path.as_uri() + '?immutable=1', uri=True)) as handle:
        layers = handle.execute('SELECT table_name, z, m FROM gpkg_geometry_columns').fetchall()
    selected = [row for row in layers if args.network_layer is None or args.network_layer == row[0]]
    if len(selected) != 1 or selected[0][1:] != (0, 0):
        raise ValueError('Select one 2D MOCTLINKALL layer with --network-layer')
    networks = pyogrio.read_dataframe(
        path, layer=selected[0][0], columns=['LINK_ID'], where=where, IMMUTABLE='YES',
    )
    if networks.crs is None or networks.crs.to_epsg() != 32652:
        raise ValueError('Network GeoPackage must use EPSG:32652')
    for key, geometry in zip(networks['LINK_ID'], networks.geometry, strict=True):
        if key in ids:
            yield key, geometry


def assemble(args, segments):
    ids = set().union(*map(set, segments))
    where = f'"CHUNG" = {sql_literal(args.chung)} AND "ROAD_RANK" = \'103\''
    source = db_links(args, ids, where) if args.psql else file_links(args, ids, where)
    parts = {}
    for key, geometry in source:
        if key in parts:
            raise ValueError(f'Ambiguous MOCTLINKALL row for {args.chung}/{key}')
        if (geometry is None or geometry.is_empty or not geometry.is_valid or geometry.has_z
                or geometry.geom_type not in ('LineString', 'MultiLineString')):
            raise ValueError(f'Invalid source line for {args.chung}/{key}')
        parts[key] = (geometry,) if geometry.geom_type == 'LineString' else tuple(geometry.geoms)
    missing = sorted(ids - parts.keys())
    if missing:
        raise ValueError(f'{len(missing)} missing MOCTLINKALL keys for {args.chung}: {missing[:20]}')
    return [MultiLineString([part for key in row for part in parts[key]]) for row in segments], len(ids)


def save(args, names, records, geometries, link_count):
    dest = args.output.resolve()
    if dest.suffix.lower() != '.gpkg' or dest.exists():
        raise ValueError('Specify a new .gpkg output path')
    dest.parent.mkdir(parents=True, exist_ok=True)
    pending = dest.with_name(f'.{dest.stem}.{uuid4().hex}.gpkg')
    frame = gpd.GeoDataFrame(pd.DataFrame.from_records(records, columns=names), geometry=geometries, crs=CRS)
    pyogrio.write_dataframe(frame, pending, layer=LAYER, driver='GPKG', layer_metadata={
        'chung': args.chung, 'source_workbook': args.xlsx.name,
        'geometry_source': 'PostGIS public.MOCTLINKALL' if args.psql else args.network.name,
        'geometry_join': f'CHUNG + LINK_ID, split from {args.link_list_column}',
    })
    actual = pyogrio.read_dataframe(pending, layer=LAYER, IMMUTABLE='YES')
    if (list(actual.columns) != names + ['geometry'] or actual.crs.to_epsg() != 32652
            or shapely.to_wkb(actual.geometry).tolist() != shapely.to_wkb(geometries).tolist()):
        raise RuntimeError(f'Schema or geometry verification failed: {pending}')
    for restored, original in zip(actual[names].itertuples(index=False, name=None), records, strict=True):
        if not all(pd.isna(a) if b is None else a == b for a, b in zip(restored, original, strict=True)):
            raise RuntimeError(f'Workbook attribute round-trip failed: {pending}')
    with closing(sqlite3.connect(pending.as_uri() + '?immutable=1', uri=True)) as handle:
        if (handle.execute('PRAGMA quick_check').fetchall() != [('ok',)]
                or handle.execute('SELECT geometry_type_name, srs_id FROM gpkg_geometry_columns').fetchall()
                != [('MULTILINESTRING', 32652)]):
            raise RuntimeError(f'GeoPackage integrity verification failed: {pending}')
    if os.name == 'nt':
        pending.rename(dest)
    else:
        os.link(pending, dest)
        pending.unlink()
    print(f'{dest} | {args.chung} | {len(records)} segments | {link_count} matched links | {CRS}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('xlsx', type=Path)
    parser.add_argument('--sheet')
    parser.add_argument('--chung', required=True)
    parser.add_argument('--link-list-column', default='원_LINK_IDS')
    parser.add_argument('--output', type=Path, required=True)
    sources = parser.add_mutually_exclusive_group(required=True)
    sources.add_argument('--network', type=Path)
    sources.add_argument('--psql', help='psql path or executable name, using libpq environment')
    parser.add_argument('--network-layer')
    parser.add_argument('--pg-service')
    args = parser.parse_args()
    if (args.network_layer and not args.network) or (args.pg_service and not args.psql):
        parser.error('--network-layer requires --network; --pg-service requires --psql')
    names, records, segments = load_sheet(args.xlsx, args.sheet, args.link_list_column)
    geometries, link_count = assemble(args, segments)
    save(args, names, records, geometries, link_count)


if __name__ == '__main__':
    main()
