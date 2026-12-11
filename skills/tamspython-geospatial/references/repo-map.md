# TAMSPython Repository Map

Use this file only when you need a quick reminder of the shared modules and common entry scripts.

## Shared modules

- `db_utils.py`
  PostGIS/PostgreSQL fetch and upload helpers. Watch for `geom`/`geometry` conversion and forced 2D upload behavior.
- `geom_utils.py`
  Geometry-column renaming, hole removal, polygon merge helpers, uppercase-column normalization.
- `tams_processing.py`
  Node-link relationships, opposite-link detection, dummy-node synchronization, node classification, IC/IS polygon generation.

## Common entry scripts

- `INTEGRATED_MAIN_*`
  End-to-end TAMS orchestration.
- `TAcalc_*`
  Accident and regional matching flows.
- `NODELINKID_*` and `LINKID_*`
  Link/node and ID-heavy processing flows with stronger topology sensitivity.
- `drjm_*`
  Road-register or editing-related processing variants.

## Common repository conventions

- Latest date suffix is often active, but `_FINAL` and `_F` matter.
- New processing normally standardizes to `EPSG:32652`.
- DTG raw coordinates may start in `EPSG:4326`.
- Large processing should avoid naive full-memory joins.

## Typical checks

```powershell
python test_db_conn.py
python quick_test.py
python test_office.py
python sisul_parquet_analysis_final.py
```
