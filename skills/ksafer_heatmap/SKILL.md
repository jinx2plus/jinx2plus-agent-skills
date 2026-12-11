---
name: ksafer_heatmap
description: Convert road-risk segment workbooks to line GeoPackages and ranked JPG office maps. Use for 국도 주의구간 or 고위험구간 Excel sheets with 원_LINK_IDS, MOCTLINKALL, 청별 위험순위 지도, or separate 읍면지역 and 동지역 map images.
---

# Excel → GPKG → JPG

Identify the input workbook, worksheet, office (`CHUNG`), network snapshot or PostGIS connection, requested output formats and style reference. For five-office holiday mapping, the usual offices are DAEJEON, BUSAN, SEOUL, WONJU and IKSAN. Preserve source row order, group definitions, attributes and ranks. Ask about ambiguous office or worksheet assignments.

## Build GeoPackages

Use [scripts/xlsx_to_gpkg.py](scripts/xlsx_to_gpkg.py) for one workbook sheet and office per invocation. Supply either `--network` with a MOCTLINKALL GeoPackage (and `--network-layer` if needed), or `--psql` with an authorized PostgreSQL environment or service. See [the WAYS1 workflow](references/ways1-qgis.md) for the local connection and JPG renderer. Use `--help` for arguments.

- Treat IDs as text. Match every pipe-delimited ID in `원_LINK_IDS` by `(CHUNG, LINK_ID)`, using grade 103 for these national road maps. Preserve all line parts, XY coordinates and vertex order in one EPSG:32652 MultiLineString per row. For the 2D map workflow, strip M explicitly from measured PostGIS lines and reject Z inputs.
- Keep the workbook's nonblank named columns. Check row counts, exact attributes, ordered geometry and file integrity by reopening the GPKG. Report ambiguous, missing or invalid links before delivering affected maps. Avoid replacing missing geometry with straight lines or silently dropping links.
- Use a read-only database transaction, verify the transaction mode and keep connection values in the existing local configuration. Generate new outputs in a named folder.

## Render JPGs

Reuse the approved QGIS style and extent when supplied. The WAYS1 style uses Esri Light Gray, pale-blue `SIDO_ALL` filtered by `CHUNG`, black national roads from `MOCTLINKALL` filtered by `CHUNG` and `ROAD_RANK = '103'`, and red highlighted risk segments. Preserve Esri attribution.

Label the groups with the workbook's `그룹순위` when present. Use separate panels for 읍면지역 and 동지역 so ranks restarting at one are unambiguous. Use the actual workbook groups for other maps. Export a separate JPG per panel when requested, keeping its title and map attribution. For WAYS1 filenames, execution and ordered splits, open [the local QGIS workflow](references/ways1-qgis.md).

Verify every intended rank was rendered, inspect a sample at full size and confirm all JPG files open. Report the number of maps and their output paths. Treat GPKGs and QGIS projects as input files and render from read-only copies where the provider can update SQLite journal metadata.
