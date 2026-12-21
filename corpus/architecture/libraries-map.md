# The lib/ tree: who owns what

GRASS links modules against ~38 C libraries in `~/dev/grass/lib/`. Public headers
install to `$GISBASE/include/grass/` (e.g. `grass/gis.h`); prototypes live
separately in `grass/defs/<lib>.h` (e.g. `grass/defs/raster.h`) — grep those for
signatures, `grass/*.h` for structs/macros. Each entry below: what the library
owns, its data types, and entry functions with the declaring header. Generated
index of all 4 500 prototypes with source `file:line`: `corpus/api/c/`.

## lib/gis — core session, parser, regions, env, compression

- Owns: module parser (`parser*.c` incl. `parser_standard_options.c`,
  `parser_interface.c`, `parser_json.c`, ...), error handling, gisenv,
  `struct Cell_head` (grass/gis.h:445), `struct TimeStamp` (:619), cellhd
  serialization (`rd_cellhd.c`, `adj_cellhd.c`), row compression codecs
  (`compress.c`, `cmpr{rle,zlib,bz2,lz4,zstd}.c`), color parsing
  (`color_rules.c`, `named_colr.c`), key-value stores (`key_value1..4.c`),
  tempfiles, mapset element helpers (`open_misc.c`, `find_*.c`).
- Entry: `G_gisinit`, `G_parser`, `G_define_standard_option` (grass/defs/gis.h),
  `G_fatal_error`/`G_warning`/`G_message` (defs/gis.h:354/356/350),
  `G_compress`/`G_expand` (defs/gis.h:241/242),
  `G_write_timestamp`/`G_read_raster_timestamp` (defs/gis.h:830/836),
  `G_tempfile` (:812).

## lib/raster — 2D raster engine

- Owns: open/read/write of cell/fcell/null/quant (files `close.c`, `get_row.c`
  style), current window logic, reclass/quant rules, categories (`cats.c`),
  colors I/O, histograms, semantic-label metadata (`raster_metadata.c`).
  Types `CELL/FCELL/DCELL`, `RASTER_MAP_TYPE` in grass/gis.h; structs
  `Range/FPRange` + `struct Colors` (grass/colors.h).
- Entry: `Rast_open_old` (grass/defs/raster.h:446), `Rast_open_new` (:460),
  `Rast_get_row` (:328) / `Rast_get_c_row`/`Rast_get_d_row` (:329/331),
  `Rast_put_row` (:469), `Rast_set_window` (:581),
  `Rast_is_null_value` (:425), `Rast_write_colors` (:257).

## lib/raster3d — 3D raster (voxel) engine

- Owns: tiled 3D storage, tile cache, type conversion for FCELL/DCELL volumes;
  struct `RASTER3D_cache` etc. Header: grass/raster3d.h, prototypes
  grass/defs/raster3d.h. Modern prefix is `Rast3d_*` (the `G3d_*` names are the
  pre-7 spelling — TODO verify any surviving aliases).
- Entry: `Rast3d_cache_new`(defs/raster3d.h:6,:5), `Rast3d_cache_lock` (:14),
  `Rast3d_write_colors` (defs/raster3d.h:75). Open/get/put value twins of the
  2D API (`Rast3d_openCellOld` style) — TODO verify exact open/put spellings
  against `corpus/api/c/`.

## lib/calc — mapcalc expression operators

- Owns: the row-wise evaluator behind `r.mapcalc`/`r3.mapcalc`/`r.mapcalc`
  derivatives: one file per operator (`xadd.c`, `xmul.c`, `xif.c`, `xisnull.c`,
  `xrand.c`, `xround.c`, `xshiftl.c`, `xmin/xmedian/xmode.c`, ...), dispatch and
  type checking in `calc.c`/`function.c`/`check.c`. Header: grass/calc.h.
- Entry: `calculate(expand*)?` style hooks consumed by
  `raster/r.mapcalc/{expression.c,map.c,map3.c}` (see
  [raster-engine](raster-engine.md)). Exact symbols: TODO verify against
  grass/calc.h.

## lib/vector — vector engine (plus sub-libs)

- Owns (`lib/vector/`): `Vlib/` (high-level `Vect_*`), `diglib/` (low-level
  plus/topology primitives), `rtree/` (spatial index, header grass/rtree.h +
  internal `lib/vector/rtree/rtree.h`), `neta/`? (grass/neta.h network
  analysis — implemented here or elsewhere: TODO verify). Types: `struct
  Map_info` (grass/vect/dig_structs.h:1231), `struct bound_box` (:62),
  `line_pnts`/`line_cats`, `Plus_head`.
- Entry: `Vect_open_old`/`Vect_open_new` (grass/defs/vector.h:233/239),
  `Vect_read_line` (:275, level 2 only), `Vect_write_line` (:265),
  `Vect_build` (:247), `Vect_add_dblink` (:92), `Vect_get_field` (:105),
  `Vect_write_colors` (defs/vector.h:637).
- `dgl/` sub-lib (grass/dgl.h, include/grass/dgl/): directed graph edges/nodes
  behind `v.net.*`.

## lib/db — attribute database (dbmi)

- Owns: the SQL abstraction (`grass/dbmi.h` + `grass/defs/dbmi.h`, `sqlp.h`
  SQL parser grass/sqlp.h), driver stubs (`dbstubs.h`), login/connection
  handling; `dbmi_base/default_name.c` decides the sqlite default:
  `$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db` (line 132).
- Entry: `db_open_database`-family, `db_add_column` (defs/dbmi.h),
  `db_alloc_cursor_table` (defs/dbmi.h), `db_Cstring_to_lowercase`.
  Full db_* list: `corpus/api/c/`.

## lib/datetime — date/time arithmetic

- Owns: `typedef struct DateTime` (grass/datetime.h:17–26) with mode/type
  (absolute/relative, year..second precision); basis of map timestamps and
  TGRASS.
- Entry: `datetime_format` (grass/defs/datetime.h:23), `datetime_increment`
  (:26), `datetime_difference` (:14), `datetime_days_in_month` (:42),
  `datetime_get_local_timezone` (:38).

## lib/temporal — TGRASS C glue + SQL schema

- Owns: SQL DDL templates in `lib/temporal/SQL/` (`stds_tables_template.sql`,
  `map_tables_template.sql`, per-type `*_metadata_table.sql`, `*_views.sql`,
  triggers/indexes, `upgrade_db_2_to_3.sql`) and small C helpers in
  `lib/temporal/lib/` (`connect.c`, `default_name.c`, `map_list.c`). The
  framework logic itself is Python (`python/grass/temporal/`).
- Entry: C names TODO verify (`corpus/api/c/`); Python entry points in
  [temporal-framework](temporal-framework.md).

## lib/rowio — pull/push cache for compressed raster rows

- Owns: in-memory row cache over a file whose reader/writer you supply
  (raster maps use it via the compressed row format). Types: `ROWIO`.
- Entry: `Rowio_setup` (grass/defs/rowio.h:10), `Rowio_get` (:6),
  `Rowio_put` (:8), `Rowio_flush` (:7), `Rowio_release` (:8).

## lib/segment — on-disk segmented 2D array

- Owns: random-access growable arrays backed by a temp file with an LRU tile
  cache (`segment.c` etc.) — the standard backing for neighbourhood
  algorithms and `r.mapcalc` random access. Type: `SEGMENT`.
- Entry: `Segment_format` (grass/defs/segment.h:7) /
  `Segment_format_nofill` (:8), `Segment_open` (:4), `Segment_init` (:11),
  `Segment_get`/`Segment_put` (:9/:12), `Segment_get_row`/`Segment_put_row`
  (:10/:13), `Segment_close` (:5).

## Data structures: btree, btree2, rbtree, rtree, linkm, bitmap

- `lib/btree` — generic balanced B-tree (`BTREE`): `btree_create`,
  `btree_find`, `btree_next`, `btree_free` (grass/defs/btree.h:4–8).
- `lib/btree2` — second-generation B-trees used by diglib internals; public
  header not found in `$GISBASE/include/grass/` — TODO verify exposure (likely
  `grass/btree2.h` consumed only inside the source tree).
- red-black tree (`RB_TREE`, grass/defs/rbtree.h): `rbtree_create` (:2),
  `rbtree_insert` (:9), `rbtree_clear/destroy` (:4–6); used widely for unique
  value sets.
- R-tree variants for boxes: base in `lib/vector/rtree` (grass/rtree.h) plus
  quadtree (`grass/qtree.h`) and kd-tree (`grass/kdtree.h`) variants for lidar
  and viz. Entry names: TODO verify per header.
- `lib/linkm` — pooled linked-list allocator (`VOID_T`, `link_head`):
  `link_set_chunk_size`, `link_dispose`, `link_destroy`, `link_exit_on_error`
  (grass/defs/linkm.h:4–9).
- `lib/bitmap` — dense 2D bit matrix (`struct BM`): `BM_create` (grass/defs/bitmap.h:2),
  `BM_set_mode` (:4), `BM_set` (:4... `defs/bitmap.h`), `BM_destroy` (:3).

## Math & statistics: gmath, gpde, stats, arraystats, cdhc, cluster, la

- `lib/gmath` — allocations and solvers: `G_alloc_vector`/`G_alloc_matrix`
  (grass/defs/gmath.h:2–5), plus LU/QR/SVD solvers and eigen tools (TODO verify
  names in defs/gmath.h).
- `lib/gpde` — numerical PDE toolbox used by `r.gwflow`, `r3.gwflow`,
  `r.solute.transport`: grass/N_pde.h + generated API headers `grass/N_gwflow.h`,
  `grass/N_heatflow.h`, `grass/N_solute_transport.h` (verified present).
- `lib/stats` — cell-statistics reducer table (`stat_func` typedefs,
  `sort_cell`, grass/defs/stats.h) used by `r.series`, `r.quantile`,
  `r.univar`-style accumulators.
- `lib/arraystats` — simple array stats (grass/arraystats.h).
- `lib/cdhc` — "Categorical Data and Hypothesis ..."? (composite
  distribution/Goodness-of-fit tests used by `i.*`?): `Cdhc_normp`,
  `Cdhc_xinormal`, `Cdhc_dmax` (grass/defs/cdhc.h:2–8). TODO verify purpose
  wording.
- `lib/cluster` — unsupervised clustering (`struct Cluster`) behind
  `i.cluster`: `I_cluster_begin`, `I_cluster_assign`, `I_cluster_distinct`
  (grass/defs/cluster.h:2–8).
- `la` — `grass/la.h` C++ template linear algebra (Blaze-based); no `lib/la`
  directory — implementations are header/inlined or live in GPDE: TODO verify.

## Imagery & math support: imagery

- `lib/imagery` — imagery groups/subgroups, signatures, transformation targets
  for `i.*` modules (grass/imagery.h, `ortholib.h`): memory helpers
  `I_malloc`/`I_realloc`/`I_free`/`I_alloc_double2` (grass/defs/imagery.h:2–8),
  group/signature management functions — TODO verify exact names in
  defs/imagery.h.

## Display stack: display, driver, fonts, symbol + 4 framebuffer drivers

- `lib/display` — the `D_*` drawing API used by every `d.*` module (file set:
  `window.c`, `raster.c`, `raster2.c`, `r_raster.c`, `draw2.c`, `clip.c`,
  `icon.c`, `symbol.c`, `tran_colr.c`, `setup.c`, `cnversions.c`):
  `D_update_conversions`, `D_fit_d_to_u`, `D_fit_u_to_d`, `D_show_conversions`
  (grass/defs/display.h:2–8). Coordinate transforms and clipping are here.
- `lib/driver` — indirection layer between `D_*` and a framebuffer
  driver; the `Graph_*` primitive set implemented by each backend
  (TODO verify exact signature list).
- Drivers selected with `GRASS_RENDER_IMMEDIATE` (lib/init/variables.md):
  `lib/cairodriver` (default when built), `lib/pngdriver`, `lib/psdriver`,
  `lib/htmldriver`; each renders to `GRASS_RENDER_FILE` at
  `GRASS_RENDER_WIDTH x GRASS_RENDER_HEIGHT`. Per-driver variables documented
  in `variables.md` (displaydrivers page family).
- `lib/fonts` — font data/managers for text (fontcap in grass/fontcap.h);
  `lib/symbol` — vector symbol rendering: `S_read`, `S_stroke`
  (grass/defs/symbol.h:2–3).

## 3D & visualization: ogsf, nviz, dspf

- `lib/ogsf` — OpenGL scene/state library (`GS_*` family, grass/ogsf.h) behind
  `nviz`/`m.nviz.image`/`d.nviz`: surfaces, volumes, isosurfaces, lighting.
  Key names: TODO verify (several hundred `GS_*` prototypes in defs/ogsf.h).
- `lib/nviz` — the visualization state machine on top of ogsf (grass/nviz.h,
  `Nviz_*` view/site/surface handling) driving wxGUI's 3D view and
  `grass.jupyter.Map3D`. TODO verify names.
- `lib/dspf` — display-file (voxel isosurface/volume) support for NVIZ; no
  installed header found. TODO verify.

## Terrain & lidar: rst, lidar, iostream

- `lib/rst` — regularized spline with tension interpolation (Mitasova):
  `interp_float/` (float version used by `v.surf.rst`, `r.resamp.rst`) +
  `qtree/` spatial index; headers grass/interpf.h, grass/dataquad.h,
  grass/qtree.h. TODO verify entry names in interpf.h.
- `lib/lidar` — bivariate/quadric spline and zone analysis for `v.lidar.*`
  (files `InterpSpline.c`, `zones.c`, `raster.c`, grass/lidar.h + `lrs.h`).
  TODO verify entries.
- `lib/iostream` — external-memory (AMI) streams + memory manager + timer
  (`ami_stream.cpp`, `mm.cpp`, `mm_utils.cpp`, `rtimer.cpp`, headers under
  include/grass/iostream/); used by `r.terraflow`-style sweep algorithms and
  lidar code.

## Projection: lib/proj (gprojects)

- Owns: GRASS's PROJ wrapper layer: `grass/gprojects.h` (`struct pj_info`,
  datum/ellipse tables `desc.table`, `parms.table`, `units.table`),
  code in `do_proj.c`, `convert.c`, `datum.c`, `ellipse.c`, `get_proj.c`.
- Entry: `GPJ_init_transform` / `GPJ_transform` / `GPJ_free_transform` and
  `pj_get_kv`-style setup helpers (grass/gprojects.h) — TODO verify exact
  spellings against `corpus/api/c/c/gprojects.md`.

## Management, startup, external code

- `lib/manage` — element-generic copy/rename/list/remove backend for
  `g.copy`, `g.rename`, `g.remove`, `g.list`, aware of each element's
  sidecar files: `M_do_copy`, `M_do_remove`, `M_do_list`, `M__add_element`
  (grass/defs/manage.h:2–8).
- `lib/init` — not linked: the `grass` startup itself (`grass.py` —
  `--exec`, `--tmp-project`, ...; `lock.c` for `GIS_LOCK`; `clean_temp.c`),
  plus `variables.md`, the canonical environment reference (see
  [runtime-env](runtime-env.md)).
- `lib/external` — vendored third-party: `shapelib` (installed as
  grass/shapefil.h — DBase/SHAPE IO), `parson` (JSON C library backing
  grass/gjson.h and the parser's `--json`), `ccmath` (grass/ccmath_grass.h).
  **No minizip in this tree** (compression is zlib/lz4/zstd/bzip2/rle in
  lib/gis) — TODO verify where minizip was expected (maybe old GRASS 6
  `lib/external/`).
