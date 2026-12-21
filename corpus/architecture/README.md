# architecture/ — GRASS GIS internals

Low-level ground truth for GRASS 8.x (source tree `~/dev/grass`, installations
`/usr/local/grass86` = 8.6.0dev and `/usr/lib/grass84` = 8.4.1): which library
owns what, how data lands on disk, how a module finds its session, and how the
module system, TGRASS, addon distribution and the wxGUI actually fit together.
Claims are grounded in the cited files; `TODO verify` marks the ones I could not
confirm locally.

| page | what it covers |
|---|---|
| [libraries-map.md](libraries-map.md) | the real `lib/` tree: per-library headers, datatypes, entry functions |
| [project-location-mapset.md](project-location-mapset.md) | GISDBASE / project (LOCATION) / mapset, WIND & DEFAULT_WIND, element database, sqlite attribute storage |
| [runtime-env.md](runtime-env.md) | startup (`lib/init/grass.py`), GISBASE/GISRC, `GRASS_REGION`/`GRASS_OVERWRITE`/render vars, `--exec/--tmp-*`, exit codes, parallel automation traps |
| [raster-engine.md](raster-engine.md) | cellhd/fcell/null internals, row compression, `Rast_*` windowing, r.mapcalc + lib/calc, r3 tiles, rowio/segment |
| [vector-engine.md](vector-engine.md) | coor/topo/cidx files, `Vector Map_info`, levels 1/2, categories, DB links, area/isle model, v.clean, rebuild cost |
| [temporal-framework.md](temporal-framework.md) | TGRASS SQL schema, dataset class hierarchy, registration files, semantic types/labels, algebra |
| [module-system.md](module-system.md) | `G_parser`, interface DTD/XML/JSON, standardized options, gisprompt, GUI dialogs, exit-code convention |
| [addon-distribution.md](addon-distribution.md) | grass-addons layout, `g.extension` mechanics, install locations, the local `~/dev` addon repos, corpus harvesting |
| [gui-architecture.md](gui-architecture.md) | wxGUI packages, toolboxes XML, map windows + display drivers, `d.mon` monitors, modeler/animation/timeline |

Companion generated material: `corpus/api/c/` (per-header prototype indexes with
`file:line` in `~/dev/grass`), `corpus/manuals/` (all man pages as Markdown),
`corpus/modules/overview.md`. For how-to code rather than internals, use
`corpus/languages/` and `corpus/recipes/`.
