# python-temporal: TGRASS API

The temporal framework (TGRASS) is driven from Python: `grass.temporal`
(`~/dev/grass/python/grass/temporal/`) implements the space-time dataset (STDS)
classes and the temporal algebra engine on top of a per-mapset SQL metadata
database. The `t.*` modules are thin wrappers over this package. Everything
below is verified against `python/grass/temporal/` in `~/dev/grass`; the SQL
schema templates live in `~/dev/grass/lib/temporal/SQL/`.

## Mandatory init and connections

```python
import grass.temporal as tgis
tgis.init()                     # core.py:570 — MUST run before anything
dbif = tgis.SQLDatabaseInterfaceConnection()  # core.py:1105
dbif.connect()
```

- `tgis.init(raise_fatal_error=False, skip_db_version_check=False,
  skip_db_init=False)` (core.py:570) sets the module globals from `g.gisenv`
  and `t.connect` (backend `tgis_backend`/`tgis_database` via
  `get_tgis_backend()`/`get_tgis_database()`, :120/:134), spawns the message and
  C-library interface subprocesses (`c_libraries_interface.py`), and creates or
  version-checks the temporal DB (`create_temporal_database` :910,
  `upgrade_temporal_database` :1016). Re-run it if `MAPSET`, `LOCATION_NAME`,
  `GISDBASE` or the `t.connect` settings change.
- Environment knobs read here: `GRASS_TGIS_PROFILE`, `GRASS_TGIS_RAISE_ON_ERROR`,
  `TGIS_DISABLE_MAPSET_CHECK`, `TGIS_DISABLE_TIMESTAMP_WRITE`.
- Connections: `SQLDatabaseInterfaceConnection` (dbmi wrapper) or the shared
  `DBConnection` (core.py:1325); helpers `init_dbif(dbif)` (:1662) create one on
  demand and hand it back. Cursors use `dbif.execute(sql)` / `dbif.fetchall()`.

## Dataset class hierarchy

```
AbstractDataset (abstract_dataset.py:22)          id = name[@mapset], time extents
└─ AbstractMapDataset (abstract_map_dataset.py)   per-map timestamps, spatial extent
   ├─ RasterDataset      (space_time_datasets.py:67)
   ├─ Raster3DDataset    (space_time_datasets.py:490)
   └─ VectorDataset      (space_time_datasets.py:879)
└─ AbstractSpaceTimeDataset (abstract_space_time_dataset.py:46)   collection (STDS)
   ├─ SpaceTimeRasterDataset   (space_time_datasets.py:1218)  "strds"
   ├─ SpaceTimeRaster3DDataset (space_time_datasets.py:1334)  "str3ds"
   └─ SpaceTimeVectorDataset   (space_time_datasets.py:1455)  "stvds"
```

`factory.py` maps type strings (`"raster"`, `"strds"`, ...) and ids to fresh
instances (used everywhere in `t.*` modules). Comparison-key classes
`AbstractDatasetComparisonKeyStartTime`/`...EndTime` (abstract_dataset.py:577/628)
order maps for topology operations.

## Lifecycle: open, register, run, unregister

```python
strds = tgis.dataset_factory("strds", "ndvi@PERMANENT")     # or factory semantics
strds.load()                        # existing STDS from DB
from grass.temporal.open_stds import open_new_stds, open_old_stds, check_new_stds
```

- `grass.temporal.open_stds`: `open_old_stds(name, type, dbif)`,
  `open_new_stds(...)`, `check_new_stds(...)` (overwrite semantics),
  `open_new_map_dataset`/`check_new_map_dataset` for single maps
  (open_stds.py:65–348).
- Registration on the object: `AbstractSpaceTimeDataset.register_map(map,
  dbif=...)` (:2512) / `unregister_map(map, dbif=..., execute=True)` (:2713),
  `is_map_registered` (:2474), `insert` (:373), `delete` (:2401),
  `rename` (:2323), `update_from_registered_maps` (:2798) — the last one
  recomputes STDS extent/granularity/count after bulk registration.
- The `t.register` module drives
  `grass.temporal.register.register_maps_in_space_time_dataset` with
  `file=`/`maps=`/`start=`/`end=`/`increment=`/`interval`/`fs=`. Register-file
  format (register.py:89–124), fields separated by `|` (default `fs`):
  `mapname|[start_time]|[end_time]|[semantic_label]` — presence of columns is
  auto-detected (`start_time_in_file`, `end_time_in_file`,
  `semantic_label_in_file`); `increment` requires `start`, `end` and `increment`
  are mutually exclusive, `interval` is a flag making intervals when only
  `start` is given.
- Query/aggregate machinery worth knowing: `get_registered_maps(...)`
  (:1826) and `get_registered_maps_as_objects*` (:1551+),
  `sample_by_dataset`/`sample_by_dataset_sql` (:625/850),
  `check_temporal_topology` (:553), `count_gaps` (:486), `shift`/`snap`
  (:2043/:2218), `resample_maplist_by_granularity` (:1198),
  `get_granularity`/`set_granularity` (:308/321).

## Time model: absolute vs relative, semantic types

Templates `lib/temporal/SQL/stds_tables_template.sql` + `map_tables_template.sql`
(instantiated per STDS type via `strds_metadata_table.sql` etc.):

- Map ids are `VARCHAR name@mapset` (`name(:layer)@mapset` for vector layers,
  map_tables_template.sql:16 comment) — **there is no numeric TIMEID column**;
  `GRASS_MAP_base` stores `creator`, `temporal_type`
  (`"absolute"|"relative"|NULL`), `creation_time`. TODO verify any `TIMEID`
  concept in older TGRASS docs.
- `GRASS_MAP_relative_time`: INTEGER `start_time`/`end_time` + `unit`
  (comment lists `years, months, days, minutes, seconds`; TODO verify `hours`),
  `GRASS_MAP_absolute_time`: `TIMESTAMP` start/end (end NULL = single point in
  time). `STDS_base` additionally has `semantic_type VARCHAR NOT NULL` —
  `min|max|mean|sum` guiding aggregation/decomposition (e.g.
  `set_aggregation_type`, abstract_space_time_dataset.py:222).
- Per-map **semantic labels** (imagery band ids, `grass/semantic_label/`) are
  first-class query keys: `get_name(semantic_label=True)` (:71),
  `_update_where_statement_by_semantic_label` (:1661) lets
  `get_registered_maps(where=...)` filter by label.
- Map timestamps are mirrored from the maps' own timestamp files
  (`G_read_raster_timestamp`/`G_write_raster_timestamp`, defs/gis.h:836/837)
  during registration — hence `TGIS_DISABLE_TIMESTAMP_WRITE`. Vector maps carry
  a `timestamp` element (`GV_TIMESTAMP_ELEMENT`, vect/dig_defines.h:32).

## Temporal algebra

```bash
t.rast.mapcalc  input=ndvi_avg expression='... '  # per-step mapcalc
t.rast.algebra  expression="C = A {+,} B"          # spatio-temporal algebra
```

- Python side: `temporal_raster_algebra.py`, `temporal_vector_algebra.py`,
  `temporal_raster3d_algebra.py` extend `temporal_raster_base_algebra.py` /
  `temporal_algebra.py`; the grammar is parsed with the bundled PLY
  (`grass/temporal/ply/`).
- Operator semantics in `temporal_operator.py` (the `:`/`/`/`|`/`^` output
  spacing and relation operators of `t.rast.algebra`), and topology relations in
  `spatio_temporal_relationships.py`: `set_temporal_relationship` (:606),
  `set_spatial_relationship` (:718),
  `count_temporal_topology_relationships` (:779),
  `create_temporal_relation_sql_where_statement` (:815). Relations use the
  Allen-style names (equals, starts, during, precedes, overlaps, ...)
  understood also in `where=` clauses of `t.list`/`t.rast.extract`.
- Aggregation (`aggregation.py`, `t.rast.aggregate`) picks per-map reducer by
  the STDS `semantic_type`; `univar_statistics.py` implements
  `t.rast.univar`-style sampling.

## Gotchas

- One `tgis.init()` per process; it spawns subprocesses — call
  `core.stop_subprocesses()` (:484) in long-lived hosts (the GUI does).
- Registration writes both the TGIS tables and (unless disabled) map timestamp
  files; running two `t.register` calls in parallel on one STDS races the SQL.
- `dbif` objects are not thread-safe; open one per thread.
