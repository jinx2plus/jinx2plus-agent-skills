# WAYS1 QGIS workflow

The Windows workstation's known workspace is
`<TAMSPython>\heatmap` under the TAMSPython repository root. Use the current workspace paths if moved.

## Excel input and GPKG

Use local Python with openpyxl, pandas, GeoPandas, Shapely and Pyogrio. For a verified local network snapshot:

```powershell
python -B -X utf8 "<skill-dir>\scripts\xlsx_to_gpkg.py" "<input.xlsx>" --chung DAEJEON --network "<MOCTLINKALL.gpkg>" --output "<new-folder>\KSAFER_설명절_대전.gpkg"
```

For PostGIS, replace `--network ...` with `--psql "<psql.exe>"`. Pass the known connection via a configured PostgreSQL service (`--pg-service`) or process-local libpq environment. The site's existing PostGIS XML profile and credential files are located by `db_settings()` in `render_holiday_risk_maps.py`. If a service is unavailable, reuse that site's existing profile via QGIS Python to populate a child process's environment. Use the returned `-h/-p/-d/-U` values as `PGHOST/PGPORT/PGDATABASE/PGUSER`, and inherit the process-local `PGPASSWORD`. Run the GPKG helper with the installed standard Python that has the required libraries. Keep all connection values out of generated scripts, command arguments, logs and deliverables.

Use `--sheet` for workbooks with several tabs. When the worksheet provides a different header for the segment's link list, verify its meaning and pass it with `--link-list-column`. Keep the original GPKG attribute names. The helper writes the `risk_segments` layer and `chung` metadata.

## JPG generation

Reuse the workspace's `render_holiday_risk_maps.py` with the existing QGIS Python launcher. The renderer reads the style from `../LINKID_260105/heatmap260618.qgz` and extent and panel dimensions from `261109/<office>.jpg` and its `.jgw` file. `261109/DAEJEON.jpg` is the approved visual reference. The renderer loads the local PostGIS profile and fetches Esri tiles. Confirm those inputs and QGIS version exist before starting.

```powershell
& '<QGIS install>\bin\python-qgis-ltr.bat' -B -X utf8 .\render_holiday_risk_maps.py --input "<gpkg-folder>" --output "<new-jpg-folder>"
```

Set `TEMP`, `TMP` and `QGIS_CUSTOM_CONFIG_PATH` for the run to a temporary workspace folder on the same drive. Restore the calling environment and clean up per workspace instructions. Both paths in the command are explicit so the script's historical dataset defaults do not select the wrong work.

The current renderer expects `risk_segments`, `그룹순위` and the exact holiday field `지역 구분` with 읍면지역 and 동지역 values. It derives the office from the third underscore-delimited filename component (`대전`, `부산`, `서울`, `원주`, `익산`). Its historical winter-IKSAN branch uses `지역구분` and the two existing office groups 전주·남원 and 광주·순천. Use consistent input filenames for a compatible batch. If a new schema or group naming differs, adapt the renderer's routing and filter expressions to the confirmed workbook fields and check that each feature appears exactly once.

The renderer checks labels by feature ID and rank text and fails if groups are incomplete. The holiday panels share an extent. Keep the original class-specific ranks, including smaller groups. For split JPGs, crop at the reference panel widths with the renderer's 14 px separator. The winter IKSAN panel widths differ. Preserve each title and copy the complete map attribution footer to each crop. Reopen outputs and verify the original file hashes.
