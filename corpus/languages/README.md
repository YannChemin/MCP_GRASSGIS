# languages/ — writing GRASS GIS code

How to write GRASS modules, scripts and automation in each supported language
against GRASS 8.x (local installs: `/usr/local/grass86` = 8.6.0dev, source tree
`~/dev/grass`; `/usr/lib/grass84` = 8.4.1). Everything here is grounded in the
real sources; path citations refer to `~/dev/grass/...` (source) and
`$GISBASE/include/grass/...` (installed headers). For exact per-symbol
prototypes and docstrings see `corpus/api/`, for module semantics
`corpus/manuals/`, for runnable flows `corpus/recipes/`.

| page | what it covers |
|---|---|
| [python-scripting.md](python-scripting.md) | `grass.script` (`gs`): run/read/write/parse_command, g.parser integration, regions, env handling, parallel use |
| [python-pygrass.md](python-pygrass.md) | pygrass: `Module`, `RasterRow`/`RasterSegment`, `VectorTopo`, `Table`, `Region`; ctypes row model vs shelling out |
| [python-jupyter.md](python-jupyter.md) | `grass.jupyter`: `Map`, `Map3D`, `SeriesMap`, `TimeSeriesMap`, `InteractiveMap`, `init()`, headless rendering |
| [python-temporal.md](python-temporal.md) | TGRASS Python API: `grass.temporal`, STDS classes, register/open/unregister, absolute vs relative time |
| [c-modules.md](c-modules.md) | module `main()` anatomy, `struct Option/Flag/GModule`, raster/vector I/O from C, single-file Makefile |
| [shell-script-modules.md](shell-script-modules.md) | `g.parser` directive syntax (`# %option` / legacy `#%`), `GIS_OPT_*`, `--exec`, exit codes |
| [make-and-cmake.md](make-and-cmake.md) | `include/Make/Module.make`, building against an installed GRASS, CMake core + addon builds, `g.extension` |

Conventions: `TODO verify` marks a claim I could not confirm in the local
sources — do not present such claims as certain. Function names come from
`$GISBASE/include/grass/defs/*.h`; Python symbols from `python/grass/...` in
`~/dev/grass`. Standard reading order: pick the language page, then check exact
signatures in `corpus/api/python/` or `corpus/api/c/`.
