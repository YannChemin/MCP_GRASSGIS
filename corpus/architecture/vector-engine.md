# Vector topology engine

GRASS vectors are topology-first: coordinates live in `coor`, derived topology
(nodes, areas, isles) in `topo`, both accessed through `struct Map_info`
(grass/vect/dig_structs.h:1231). Categories link geometry to SQL attribute
tables per layer. Virtually all cost in a vector workflow is `Vect_build`
(topology rebuild) and snapping passes — this page makes the on-disk model,
the level-1/2 API split, the area/centroid rules and the cleaning toolkit
explicit. Files per map are named in `grass/vect/dig_defines.h:8–32`.

## On-disk map = `vector/<name>/` directory

| element | const (dig_defines.h) | content |
|---|---|---|
| `head` | `GV_HEAD_ELEMENT` | file header: version, byte order, with-z flag, bounding box, organization/line (`Map_info` header fields) |
| `coor` | `GV_COOR_ELEMENT` | all geometry as type-tagged, offset-addressed records (points, lines, centroids, boundaries, faces, kernels) |
| `topo` | `GV_TOPO_ELEMENT` | plus/topology file: nodes, edges->lines, areas, isles, area bounding boxes (the old GRASS 5 `dig_plus`) |
| `cidx` | `GV_CIDX_ELEMENT` | category index per layer (cat -> line ids) |
| `sidx` | `GV_SIDX_ELEMENT` | spatial index (rtree serialization) |
| `fidx` | `GV_FIDX_ELEMENT` | feature index (TODO verify exact contents) |
| `frmt` | `GV_FRMT_ELEMENT` | format/expansion table metadata (offsets growth) |
| `dbln` | `GV_DBLN_ELEMENT` | DB links (layer, table, key, database, driver) |
| `hist` | `GV_HIST_ELEMENT` | command history |
| `colr` | `GV_COLR_ELEMENT` | colors |
| `timestamp` | `GV_TIMESTAMP_ELEMENT` | time stamp (TGRASS mirrors it) |

ASCII import historically distinguished `dig`/`dig_ascii`; binary names above
are what modern code uses. TODO verify `dig`/`dig_plus` remnants in importers.

## struct Map_info and open levels

- `Map_info` (dig_structs.h:1231) bundles name/mapset/format (`dig_head`
  with the `head` contents), the `coor` file handle/offset bookkeeping, the
  plus structures (lines/nodes/areas/isles + bounding boxes
  `struct bound_box` dig_structs.h:62) and dblinks.
- **Level 1** (geometry only): `Vect_open_old` (grass/defs/vector.h:233) with
  no `topo` loaded — fine for dump/transform pipelines.
  **Level 2** (topology) is required by `Vect_read_line` — the header says
  *Level 2 only* (defs/vector.h:273–276) — and anything touching areas,
  adjacency or spatial relations. `Vect_open_old_head` (:236) reads only
  metadata/box cheaply.
- New maps: `Vect_open_new(Map_info*, name, is_temp)` (:239), write through
  `Vect_write_line(Map_info*, type, line_pnts*, line_cats*)` (:265, returns
  offset; `off_t`), then **`Vect_build(Map_info*)`** (:247) or
  `Vect_build_partial(Map_info*, build_level)` (:250), `Vect_close` (:257).
  Writing without building leaves a level-1 map that tools will reject.

## The topological model

- Primitive = one `coor` record: `GV_POINT` (dead sites), `GV_LINE` (edge),
  `GV_BOUNDARY` (area border), `GV_CENTROID` (area point), `GV_FACE`/`GV_KERNEL`
  (3D). `struct line_pnts` (array of vertices x,y,z) + `struct line_cats`
  (list of `layer:cat`).
- Nodes: line ends/intersections (`Vect_get_line_nodes`, defs/vector.h:282).
  Areas: closed boundary rings; **isles** are inner rings not touching the
  boundary. A *valid* area carries exactly one live centroid (`GV_CENTROID`
  with cat) whose point-in-polygon placement binds the area to its
  `layer:cat` => attribute row. Area/isle membership lives in the plus file
  with bounding boxes (`Vect_get_line_areas`, :283) — `plus_t` ids and the
  `Plus_head` structure in dig_structs.h (`Nodes`/`Lines`/`Areas`/`Isles`
  arrays plus box arrays; the legacy notes call the node block "B_N" — TODO
  verify that name against `lib/vector/diglib/`).
- Alive/dead bookkeeping is a first-class concept: `Vect_line_alive`,
  `Vect_node_alive`, `Vect_area_alive`, `Vect_isle_alive` (defs/vector.h:278–281)
  — `v.clean`/edit tools mark dead and compaction rewrites `coor`.

## Categories and attribute binding

- Category = integer in a **layer** (formerly "field"): one line can carry
  `layer:cat` pairs for many layers (`Vect_cat_set` on `line_cats`); the
  `cidx` element maps per layer cat -> line list for O(1) `Vect_cidx_*`
  scans.
- Binding: `dbln` entries created by `Vect_add_dblink(&Map, field, table, key,
  database, driver)` (defs/vector.h:92); resolution `Vect_get_field` (:105) ->
  `struct field_info` -> `db_*` SQL API (grass/dbmi.h). Geometry-less rows and
  cat-less geometries both happen in practice — `v.build`'s `cat` reporting /
  `v.category` are the repair tools.
- Topology-free attribute work (`v.db.select`, joins like the `db.join` addon)
  never needs level 2; spatial/area ops do.

## Cleaning toolkit: v.clean

Verified tool set (`vector/v.clean/main.c:73–75`):
`break,snap,rmdangle,chdangle,rmbridge,chbridge,rmdupl,rmdac,bpol,prune,rmarea,rmline,rmsa`

- geometry repair: `break` (split at intersections), `snap` (snap to
  threshold — the classic self-intersection fix), `bpol` (break polygons),
  `rmdac` (remove duplicate areas? — TODO verify abbreviations' glosses
  against `corpus/manuals/v.clean.md`), `rmdupl`, `rmsa` (remove small areas),
  `rmarea`, `rmline`, `prune` (simplify), `rmdangle`/`chdangle`
  (dangle lines), `rmbridge`/`chbridge`.
- Thresholds matter: `snap` is O(n log n) in line vertices but `break`+`snap`
  passes usually trigger a full rebuild each — run once with tuned thresholds,
  not per iteration, and consider `v.in.clean`-style import pipelines (TODO
  verify module name) instead of repeated `v.clean`.

## Cost model (why vector ops are "slow")

- Every `Vect_write_line` beyond a threshold, and every edit batch, can force a
  plus-file rebuild: nodes + area closure + isles + boxes + `cidx` + `sidx`.
  `Vect_build_partial` lets streaming importers defer to one final
  `Vect_build` — always prefer that shape for in-house importers.
- `coor` rewrites (dead compaction, snapping output) are linear in file size;
  `topo` recomputation is the expensive part. `sidx` (rtree via
  `lib/vector/rtree`, grass/rtree.h) is cheap to rebuild relative to topology —
  `v.build`'s individual flags let you refresh only it.
- Reading costs: level-2 open parses plus; per-line `Vect_read_line` seeks in
  `coor` by offset — batch sequential ids to keep it linear. Spatial queries
  without `sidx` degrade to full scans (implicit `Vect_build_partial`).
- Cross-map topology is N+1: modules like `v.overlay` rebuild both inputs;
  pre-clean + pre-index before such tools.
