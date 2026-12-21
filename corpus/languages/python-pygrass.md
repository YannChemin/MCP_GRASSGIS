# pygrass: ctypes object API for GRASS

pygrass (`~/dev/grass/python/grass/pygrass/`) wraps libgis/libraster/libvector
directly through ctypes instead of spawning modules, and adds a typed module
launcher. Packages: `pygrass/modules` (Module + ParallelModuleQueue +
shortcuts), `pygrass/raster`, `pygrass/vector`, `pygrass/gis` (Region),
`pygrass/messages`, `pygrass/errors`, `pygrass/shell`, `pygrass/rpc`. Use
pygrass when you need row/cell-level I/O or structured vector editing; use
`grass.script` when a module already does the job (usually faster to write and
to run).

## Module: typed launcher (`grass.pygrass.modules`)

```python
from grass.pygrass.modules import Module, MultiModule, ParallelModuleQueue

r = Module("v.surf.rst", input="pts", elevation="dem", slope="slp",
           flags="c", run_=False)      # don't run yet
r()                                    # callable => run
r.run()                                # explicit
print(r.get_dict())                    # {name, params, flags} snapshot
```

- `class Module` (pygrass/modules/interface/module.py:333) introspects the tool
  by spawning `cmd --interface-description` (module.py:572) and parsing the
  XML through `interface/read.py`; parameter/flag names become attributes
  (`from .typedict import TypeDict`), so it is also a type-checking, documented
  call-by-name API over every module.
- Dict-style/keyword assignment maps to `key=value` options; `flags="cg"`
  char string; `run_=False` defers; `superquiet_`/`quiet_`/`verbose_` control
  the standard flags; offending/unknown kwargs fail at construction time, not
  at the module's own parser.
- Parallelism: `ParallelModuleQueue(nprocs=N, sync=True, set_temp_region=False)`
  + `MultiModule(module_list)` (module.py:995/1072/1091); note
  `set_temp_region=True` isolates `g.region` mutation per queued module.
- Typed shortcuts in `pygrass/modules/shortcuts.py` (e.g.
  `MetaModule("r3")` -> `raster3d`): `from grass.pygrass.modules.shortcuts import raster`
  gives attribute-discovered `r.mapcalc`-style access.

## Raster row model (`grass.pygrass.raster`)

- `RasterRow` (raster/__init__.py:35) — row-sequential access on top of
  `Rast_get_row`/`Rast_put_row`. `open()`/`close()` or `with`; iteration yields
  `Buffer(np.ndarray)` rows (`RasterAbstractBase.__iter__`, abstract.py:414);
  indexed reads `rst[row][col]` (read-only); writing is strictly sequential via
  `put_row(row)`; `get_row(row, row_buffer=None)` reuses buffers
  (abstract.py `@must_be_open` decorators from `grass.pygrass.errors`).
- `RasterRowIO` (:217) — row cache (lib/rowio underneath) for repeated random
  row reads on one map.
- `RasterSegment` (:283) — random read/write via lib/segment
  (`Segment_format/init/put/get`, segment.h): the right tool for grid
  algorithms that revisit neighbourhoods. `pygrass/raster/segment.py` exposes
  the raw `Segment` as well.
- Row objects: `Buffer` (raster/buffer.py:14, `np.ndarray` subclass dtype-matched
  to `CELL/FCELL/DCELL`); `Category` (category.py:19), `History`
  (history.py:14) for `cats`/`hist` files (`read()`/`write()` pairs).
- helpers: `raster2numpy`, `raster2numpy_img`, `numpy2raster`,
  `random_map(_only_columns)` (raster/__init__.py:575–700).
- **No 3D row class exists** — `Raster3dRow` is not in the tree and not in the
  568-symbol Python API index; 3D rasters go through the C `Rast3d_*` API or
  `r3.*` modules (`gs.mapcalc3d`). Similarly `GrassRasterArray` does not
  exist; for ndarray views use `grass.script.array.array`/`array3d`
  (`np.memmap` subclasses, script/array.py:130/273). TODO verify both names.

## Vector model (`grass.pygrass.vector`)

- `Vector` (vector/__init__.py:51, `Info` base: vector/abstract.py:31) — open
  metadata/history without loading topology; `VectorTopo` (:260) — full
  topological map (libvector level 2): `.write(geometry, cat=(layer, cat))`,
  `.read(line)`, iterators over `Points`/`Line`/`Area`/... in `geometry.py`,
  spatial queries in `find.py`, then `.build()`.
- Geometry classes (`geometry.py`): `Point`, `Line`, `Boundary`, `Centroid`,
  `Area`, `Isle`, `Points` collections; typing lives in `vector_type.py`
  (`POINT`, `LINE`, ... constants mapping to `GV_*`).
- Attribute bindings (`vector/table.py`): `Table` (:1066) with
  `Filters` (:78), `Columns` (:177), `Link` (:614), `DBlinks` (:918) —
  `Table.create()`, `insert()`, `execute()`, `select()` around the dbmi C API.
  Import: `from grass.pygrass.vector import VectorTopo` and
  `from grass.pygrass.vector.table import Table`. `DbConnection` is the session
  handle pattern in docs. TODO verify exact class-name spelling in older
  tutorials (`VectorTable`) — the class here is `Table`.
- Constraints enforced by decorators in `pygrass/errors.py`:
  `must_be_open`, `mapinfo_must_be_set`, `must_be_in_current_mapset` (values
  come from `Info`/`Region` introspection; exceptions otherwise surface from
  `grass.exceptions` (`ScriptError`, `CalledModuleError`) and
  `grass.pygrass.messages.Fatalf` — the ctypes layer shells out to
  `g.message`/`g.gisenv` for messaging).

## Region (`grass.pygrass.gis.region`)

```python
from grass.pygrass.gis.region import Region
region = Region()            # reads current region
region.north, region.rows, region.nsres ...
region.set_region(n=..., s=..., res=...)   # -> G_set_window semantics
with Region() as r:          # restore previous region on exit
    ...
```

`Region` (gis/region.py:20) wraps `struct Cell_head` (include/grass/gis.h:445)
through ctypes — `north/south/east/west/top/bottom`, `rows/cols`,
`nsres/ewres/tbres`, `zone`, `get_window()`/`set_window()`, `read()`/`write()`.
The equivalent metadata reads for maps use `RasterAbstractBase.read()` which
populates `.info` and `.range` from `Rast_get_cellhd`/`Rast_read_range`/`Rast_read_fp_range`
(raster/abstract.py:80–92).

## Shell interoperability (`grass.pygrass.shell`)

`grass.pygrass.shell.show.*` prints pygrass objects the way `*.report` modules
do; `shell.conversion.py` converts between pygrass objects and numpy/bytes.
Useful in notebooks to display `Region`, `Table`, `Vector` state without
running `v.info`.

## read()/write() iteration vs grass.script

- pygrass: in-process, FD + current-window state machine. Reads always apply
  the current region (resampling on the fly, exactly like `Rast_get_row`);
  writes must target the current mapset (`must_be_in_current_mapset`,
  raster maps must match current region on `Rast_open_new`).
- `grass.script`: one process per call, no FD bookkeeping, trivially parallel,
  inherits MASK/region transparently per module invocation.
- Mixing: creating the map with `gs.run_command("r.mapcalc")`-style calls and
  patching rows with pygrass is fine *inside one session*; do not hold a
  `RasterRow` in write mode while another process writes the same map.

## When to use which

- pygrass: per-row/per-feature loops, in-memory neighbourhood ops on
  `RasterSegment`, typed vector editing with attributes,
  `ParallelModuleQueue` for many independent modules.
- grass.script: anything a module already computes; automation; parallel HPC
  (env dicts); keeping memory flat.
- Never reimplement map algebra in pygrass row loops — `r.mapcalc`/`r3.mapcalc`
  (lib/calc evaluator) is faster than the Python loop, as the `RasterRow`
  docstring itself warns (raster/__init__.py:44–47).
