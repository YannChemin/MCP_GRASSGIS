# Database, project (location) and mapset

GRASS's spatial database is a plain directory tree: a *database directory*
(GISDBASE) holds *projects* (historically *locations*), each defining one
coordinate reference system, and each project holds *mapsets* with the actual
map elements plus the region bookkeeping (`WIND`, `DEFAULT_WIND`). Attribute
data lives in SQL databases rooted inside the mapset (sqlite by default). The
classic identity `project = GISDBASE + proj/zone + name` still holds; only the
naming changed in 8.0. Ground truth: `lib/gis/{gisdbase.c,location.c,mapset.c,
gisenv.c/env.c}`, `lib/init/variables.md`, `doc/grass_database.md`,
`doc/grass_projects.md`.

## Directory anatomy

```
$GISDBASE/                              # e.g. ~/grassdata  (g.gisenv GISDBASE)
  myproject/                            # project; was "location" (< 8.0)
    PERMANENT/
      DEFAULT_WIND                      # template region for new mapsets
      WIND                              # current computational region
      sqlite/sqlite.db                  # default attribute DB of the mapset
      cellhd/  cell/  fcell/  cats/  colr/  colr2/  hist/  cell_misc/
      grid3/                            # 3D rasters (r3.*)      TODO verify name
      vector/
        mypoints/                       # one dir per vector map
          coor  head  dbln  hist  topo  sidx  cidx  fidx  frmt  colr  timestamp
      windows/                          # named regions (g.region save=)
      var/                              # module scratch (var/tmp)
    other_mapset/
      WIND ...
```

- `g.gisenv` reports `GISDBASE`, `LOCATION_NAME` (project name; key kept for
  compatibility - `doc/grass_projects.md`), `LOCATION` (full project path),
  `MAPSET`, `GUI` (verified output on 8.6.0dev). C code reads these through
  lib/gis; Python through `gs.gisenv()`.
- Write access semantics: only the **current mapset** is writable; PERMANENT and
  siblings read-only (search path via `g.mapsets`, `gs.mapsets()`). This is the
  central multi-user mechanism, not per-file permissions.

## WIND: the region is a file

- `WIND` holds the current computational region serialized as a
  `struct Cell_head` (grass/gis.h:445): `proj`, `zone`, `north/south/east/west`,
  `top/bottom`, `rows/cols`, `ns_res/ew_res/tb_res`, plus format revisions.
  Read/written by `lib/gis/{get_window.c,put_window.c,rd_cellhd.c}`.
- `DEFAULT_WIND` in PERMANENT is the template copied into a new mapset's WIND.
- Every module opens a private copy at startup — that is why `g.region` between
  two module calls works without locking, and why long-running parallel modules
  need `GRASS_REGION`/`WIND_OVERRIDE` instead of WIND rewrites
  (see [runtime-env](runtime-env.md)).
- Named regions (`g.region save=name`) live as files with the region struct in
  `windows/` (`winds`? TODO verify directory spelling) and are referenced by
  `WIND_OVERRIDE=<name>`; `gs.use_temp_region()` uses the same mechanism with
  generated names.

## Element database

Element = a map component type; lib/gis + lib/manage know each element's
directory and sidecar files (`G_fopen_new("colr", name)`,
`M__add_element`...). Raster map `elev` in mapset root:

| element | content |
|---|---|
| `cellhd` | header: `struct Cell_head` + data format/compression codes |
| `cell` | compressed `CELL` rows (or a reclass pointer) |
| `fcell` | compressed `FCELL`/`DCELL` rows |
| `cell_misc/<map>/` | `null` bitmap, `quant` rules, format/timestamp metadata |
| `cats` | category labels (`Rast_read_cats`) |
| `colr` / `colr2` | color rules (`Rast_read_colors`) |
| `hist` | command history / title |
| `grid3` | 3D raster data + header (r3.*) — TODO verify element spelling |

Vector map `mypoints` = `vector/mypoints/` with elements per
`grass/vect/dig_defines.h:8–32`: `frmt`, `coor`, `head`, `dbln`, `hist`,
`topo` (topology; called `dig_plus` in GRASS 5 docs), `sidx`, `cidx`, `fidx`,
`colr`, `timestamp`. See [vector-engine](vector-engine.md).

Meta-elements at mapset level: `windows` (named regions), `var` (scratch),
`sqlite/`, `PERMANENT`-only `.tmp`? (TODO verify hidden bookkeeping like
`.tmp/`, cleaned by `g.temp.c`? — `lib/init/clean_temp.c` manages session
tempfiles).

## Attribute storage (SQL)

- Default driver `sqlite`, database file `$GISDBASE/$LOCATION_NAME/$MAPSET/sqlite/sqlite.db`
  (verbatim `lib/db/dbmi_base/default_name.c:132`); the same file can hold
  every map's table of that mapset. Per-map databases are supported
  (`$MAPSET/vector/<map>/sqlite.db`, comment default_name.c:120).
- Each vector map has link records (`dbln` element, one `Link` per layer):
  `layer | table | key | database | driver` (`Vect_add_dblink`,
  defs/vector.h:92). Layer resolution: `Vect_get_field(Map, field)` -> `struct
  field_info` (defs/vector.h:105) -> `db_*` calls (grass/dbmi.h).
- `g.db.connect` shows/changes the mapset defaults; drivers shipped: sqlite,
  pgsql, mysql (optional `WITH_MYSQL`), odbc. TODO verify driver inventory in 8.6.
- TGRASS metadata is *additional* SQL (same sqlite by default, `t.connect`
  switchable) — tables `stds`/`*_metadata` family in the mapset database, see
  [temporal-framework](temporal-framework.md).

## Project identity: database + proj + location

A project encodes the full CRS: PROJ parameters (via lib/proj,
`grass/gprojects.h`), datum/ellipse tables (`lib/gis/datum.table`,
`ellipse.table`), `proj` code + `zone` inside every WIND. Consequences worth
knowing:

- `g.proj`/`gs` code should compare projections structurally
  (`gs._compare_projection`, `core.py:1166`) — two projects can share an EPSG
  yet differ in datum handling.
- Copying maps **across projects** is forbidden (`g.copy` only works within a
  mapset space); data must be reprojected (`r.proj`/`v.proj`) — the classic
  "project composes dbase+proj+location" invariant.
- `--tmp-project XY` builds a throwaway XY (unreferenced) project; `EPSG:4326`
  etc. via `grass --tmp-project EPSG:4326`. `grass.jupyter.InteractiveMap`
  exploits that by generating a temporary WGS84 project for web tiles
  (`jupyter/utils.py:setup_location`).
