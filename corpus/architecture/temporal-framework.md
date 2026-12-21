# TGRASS: the temporal framework internals

TGRASS stores time in SQL, not in the map files: a per-mapset temporal database
(SQLite by default) holds map/STDS metadata and registration, while the policy
and algebra live in `python/grass/temporal/` and a thin C glue in
`lib/temporal/`. Schema templates are `lib/temporal/SQL/*.sql`; the Python
class hierarchy is `abstract_dataset.py` → `abstract_map_dataset.py` /
`abstract_space_time_dataset.py` → `space_time_datasets.py`. This page is the
internals view; the calling API is
[languages/python-temporal.md](../languages/python-temporal.md).

## Storage layout (lib/temporal/SQL)

Templates are instantiated per dataset kind by
`create_temporal_database` (`python/grass/temporal/core.py:910`), with
`GRASS_MAP`/`STDS` placeholders swapped per type:

- `map_tables_template.sql` -> `raster_base|raster3d_base|vector_base` etc.:
  `*_base` (`id VARCHAR` PK — `name@mapset`, or `name(:layer)@mapset` for
  vector layers — `name`, `mapset`, `layer`, `creator`, `temporal_type`
  (`"absolute"|"relative"|NULL`), `creation_time`),
  `*_relative_time` (INTEGER `start_time`/`end_time` + `unit`;
  comment lists `years, months, days, minutes, seconds` — TODO verify hours),
  `*_absolute_time` (`TIMESTAMP start_time/end_time`, end NULL = single
  instant), `*_spatial_extent` (n/s/e/w/t/b + proj).
- `stds_tables_template.sql` -> the STDS side (`STDS_base`,
  `STDS_relative_time`, `STDS_absolute_time`, `STDS_spatial_extent`):
  `STDS_base.semantic_type VARCHAR NOT NULL` — *"`min`, `max`, `mean` or
  `sum`"* — selects the aggregation/decomposition semantics
  (used e.g. by `aggregate.py`). Per-type detail tables
  `{strds,str3ds,stvds}_metadata_table.sql` add `title`, `command` (creator
  command line), counts and — for `strds_metadata` —
  `number_of_semantic_labels`
  (`lib/temporal/SQL/strds_metadata_table.sql:21`).
- Views `{strds,str3ds,stvds,raster,raster3d,vector}_views.sql` join base +
  time + extent + metadata into the flat per-map/STDS lookup used by SQL
  `where=` strings.
- Registration links: `stds_map_register_table_template.sql` (the
  map<->STDS register table, `stds_map_register`); extent/metadata refresh
  happens through `update_stds_*_extent_template.sql` /
  `update_*_metadata_template.sql` — DB triggers (`*_delete_trigger.sql`)
  cascade cleanups; indexes in `sqlite3_indexes.sql`/`postgresql_indexes.sql`.
- Versioning: `tgis_metadata` table (`core._create_tgis_metadata_table`,
  :1079) records schema version; `upgrade_db_2_to_3.sql` +
  `core.upgrade_temporal_database` (:1016) migrate.

## Identity and the time model

- Map id is the textual `name@mapset` — **there is no numeric TIMEID in the
  schema**; TODO verify any `TIMEID` terminology from older TGRASS writing.
  `AbstractDataset.__init__(ident)` and `create_map_register_name()`
  (abstract_space_time_dataset.py:63/89) hold/derive it.
- Absolute time: two `TIMESTAMP` columns mapped through
  `lib/datetime` (`struct DateTime`, grass/datetime.h:17–26;
  `datetime_scan/format/increment`, defs/datetime.h). Relative time: integer
  counts + unit — `set_relative_time_unit` (abstract_space_time_dataset.py:353).
  A dataset's `temporal_type` is fixed at creation; `count_temporal_types`
  (:447) classifies heterogeneous registrations before `update_from_registered_maps`
  (:2798) recomputes extent/granularity (`get_granularity` :308).
- **Two different "semantic" notions**:
  1. `semantic_type` — STDS-level reducer identity (`min|max|mean|sum`);
  2. **semantic labels** — per-map imagery band ids
     (`python/grass/semantic_label/`, backed by per-map metadata in
     `lib/raster/raster_metadata.c`): STDS count them
     (`number_of_semantic_labels`) and queries filter by them
     (`_update_where_statement_by_semantic_label`,
     abstract_space_time_dataset.py:1661).
- Map timestamps are mirrored to/from the maps' native timestamp elements
  (`G_write_raster_timestamp` defs/gis.h:837, `GV_TIMESTAMP_ELEMENT`
  "timestamp" in `vector/<map>/`, vect/dig_defines.h:32). The write-back can be
  disabled (`TGIS_DISABLE_TIMESTAMP_WRITE`, `core.get_enable_timestamp_write`
  :252) — read-only mapsets/imports use that.

## Registration and the register file

`t.register` ends in
`grass.temporal.register.register_maps_in_space_time_dataset(...)` (register.py):

- inputs: `maps=` or `file=` (a register file or any readline object), plus
  `start=`, `end=`, `increment=`, `interval` flag, `fs=` separator.
- register file columns, auto-detected (register.py:89–124):
  `mapname|[start]|[end]|[semantic_label]`, default separator `|`.
  Constraints enforced there: `increment` needs `start`; `end`/`increment` and
  `end`/`interval` mutually exclusive; `interval` needs `start`; `maps`/`file`
  mutually exclusive.
- Writes go through `AbstractSpaceTimeDataset.register_map` (:2512) /
  `unregister_map` (:2713) into `stds_map_register`, then
  `update_from_registered_maps` refreshes the STDS aggregates.

## Class internals (python/grass/temporal)

- `abstract_dataset.py:22` `AbstractDataset` — ident, temporal extent,
  comparison keys (`AbstractDatasetComparisonKeyStartTime`/`...EndTime`
  :577/628) used to sort maps for topology ops.
- `abstract_map_dataset.py` — per-map half (timestamps, semantic label, spatial
  extent); concrete `RasterDataset`/`Raster3DDataset`/`VectorDataset`
  (`space_time_datasets.py:67/490/879`).
- `abstract_space_time_dataset.py:46` `AbstractSpaceTimeDataset` — the STDS
  engine: topology (`check_temporal_topology` :553,
  `print_spatio_temporal_relationships` :510), sampling
  (`sample_by_dataset_sql` :850), extraction of map lists
  (`get_registered_maps` :1826, `get_registered_maps_as_objects_*` :1497+),
  cleanup ops (`count_gaps` :486, `shift` :2043, `snap` :2218,
  `resample_maplist_by_granularity` :1198). Concrete STDSs
  (`space_time_datasets.py:1218/1334/1455`).
- `factory.py` resolves ids/type strings to instances (used by every `t.*`
  module's `open_stds` handling: `open_old_stds`/`open_new_stds`/
  `check_new_stds`, open_stds.py:65–235).
- Connections: `core.SQLDatabaseInterfaceConnection` (:1105) wraps one dbmi
  connection (`init_dbif` :1662); `core.DBConnection` (:1325) manages the
  mapset-global one. `init()` (:570) also spawns the **message interface** and
  **C-library interface** subprocesses (`c_libraries_interface.py`,
  `_init_tgis_c_library_interface` :309) — long-lived hosts must call
  `core.stop_subprocesses()` (:484).

## Algebra machinery

- PLY grammar (`grass/temporal/ply/`) parses `t.rast.algebra`/`t.vect.algebra`
  expressions: `temporal_algebra.py` (framework) +
  `temporal_raster_base_algebra.py` + `{temporal_raster,temporal_vector,
  temporal_raster3d}_algebra.py`; `mapcalc.py` drives `t.rast.mapcalc`.
- Operator tokens (`:` `/` `|` `^` output spacing, relations, `#`/`%` sampling
  etc.) are decoded in `temporal_operator.py`; the semantics of temporal
  relations live in `spatio_temporal_relationships.py`
  (`set_temporal_relationship` :606, `set_spatial_relationship` :718,
  `count_temporal_topology_relationships` :779,
  `create_temporal_relation_sql_where_statement` :815 — the same relation names
  compile straight into SQL `where` fragments).
- `aggregation.py` (`t.rast.aggregate*`) picks the reducer per STDS
  `semantic_type`; `univar_statistics.py` implements `t.rast.univar`-style
  sampling via `sample_by_dataset`; `stds_export.py`/`stds_import.py` serialize
  STDS bundles (tar with register files + `t.register` manifests).

## Gotchas

- `init()` must run before anything and re-run after session changes; it may
  *create* the temporal DB in the mapset — use `skip_db_init=True` in read-only
  tooling (core.py:570 docstring lists the trigger variables).
- Registration touches both SQL and map timestamp files; two concurrent
  `t.register` runs on one STDS race the register table and STDS aggregates.
- `semantic_type` is NOT NULL at the STDS level but chosen at creation; wrong
  value silently changes `t.rast.aggregate` output semantics.
- Views are per-mapset; cross-mapset queries need `t.rast.extract`-style
  copy or the `get_available_temporal_mapsets` helper (core.py:501).
