# MCP_GRASSGIS

**GRASS GIS knowledge and toolbox for LLM agents**: modules, local addons,
manuals, Python/C APIs, architecture, recipes and cartographic style standards,
served from this machine and read-only - a Model Context Protocol (MCP) server
that lets OpenCode, Mistral Vibe and Claude Code (and any other MCP client) know
the whole GRASS GIS (8.x) stack:

- **modules and addons**: 1 264 registered module interfaces and 765 addon
  pages harvested from this machine, including **local, unpublished addons**
  under `~/dev` (their provenance, flags, options and source map);
- **manuals**: the complete GRASS manual, converted to Markdown (1 600+ pages);
- **programming APIs**: `grass.script`, `grass.pygrass`, `grass.temporal`,
  `grass.jupyter` and friends with signatures and docstrings, plus 4 500 C
  prototypes (gis/raster/vector/imagery/temporal...) with header and
  `file:line` in the local source tree;
- **languages**: how to write modules in Python, C and shell, and how to build
  them (Makefile and CMake);
- **low-level architecture**: project/mapset/region model, raster and vector
  storage engines, runtime environment, module system, TGRASS internals,
  addon distribution, wxGUI;
- **recipes**: runnable workflows (import, satellite imagery, map algebra,
  hydrology, temporal, batching, performance...) and a curated index of online
  recipe sources;
- **cartography**: the machine-readable core of official map-making standards
  (IGN PLAN.IGN and 1:25 000, ATKIS-SK25, NTS 1:50 000, USGS Topo, Corine Land
  Cover, PPR hazard...) - 11 compiled palettes as `r.colors` rules and `d.vect`
  render scripts, a 149-class entity vocabulary, 79 point-sign glyphs drawn as
  GRASS symbol files (one per palette variant, 948 files) and an index of 307
  surveyed standards with their sources.

Everything is local and read-only: the server serves files and registries that
`scripts/` generators produced from the installed GRASS (`/usr/local/grass86`)
and the source and addon trees in `~/dev`. Nothing is run or downloaded at
query time.

## Install and register

```sh
./install.sh            # uv venv .venv; uv pip install -e .; grassgis register
```

`grassgis register` adds the server to every LLM client it finds on the
machine - **OpenCode** (`~/.config/opencode/opencode.json`), **Mistral Vibe**
(`~/.vibe/config.toml`), **Claude Code** (`claude mcp add`, user scope) and
several others - editing comments-and-JSON configs safely with a backup. Use
`--dry-run` to preview, `--unregister`-style `register --uninstall` to remove,
`register --only opencode vibe` to limit which clients.

Manual registration (any MCP client, stdio transport):

```json
{ "mcpServers": { "grassgis": { "command": "/home/yann/dev/MCP_GRASSGIS/.venv/bin/grassgis-mcp", "args": [] } } }
```

## Tools

| tool | purpose |
|---|---|
| `grass_search(query, section?, limit?)` | full-text over manuals, addons, API pages, recipes and notes |
| `grass_manual(module, mode?)` | one module: `card` (default), `usage`, `examples`, `fields`, `full` |
| `grass_modules(query?, family?, keyword?, kind?, limit?)` | find modules by purpose/family/keyword |
| `grass_addons(query?, local_only?, limit?)` | addon projects harvested from `~/dev` |
| `grass_addon(name)` | one addon: provenance, interface, source map, local docs |
| `grass_api(symbol)` | Python or C API symbol with signature/doc and source location |
| `grass_topics(section?)` / `grass_topic(name)` | curated pages: languages, architecture, recipes |
| `grass_env()` | what is installed where, corpus provenance |

Prompts: `solve_task_in_grass(task)`, `write_addon(language)`.

## CLI (same corpus, no MCP)

```sh
.venv/bin/grassgis manual r.univar --mode examples
.venv/bin/grassgis modules watershed --family raster
.venv/bin/grassgis addons --local-only
.venv/bin/grassgis api Rast_open_old
.venv/bin/grassgis topic python-scripting
.venv/bin/grassgis search "zonal statistics" --section manuals
```

## Corpus layout and rebuild

See `corpus/INDEX.md`. Pages are either hand-written (languages, architecture,
recipes) or generated (`scripts/`): the generators can be re-run at any time,
for example after a GRASS upgrade or when new addons land in `~/dev`:

```sh
.venv/bin/grassgis build all       # or: manuals | modules | api | addons
```

| generator | source | output |
|---|---|---|
| `scripts/build_manuals.sh` | `$GISBASE/docs/html/*.html` (pandoc) | `corpus/manuals/` |
| `scripts/build_modules.py` | `--interface-description` of every executable | `data/modules.json`, `corpus/modules/overview.md` |
| `scripts/dump_python_api.py` | `import grass.*` in a GRASS session | `data/api_python.json`, `corpus/api/python/` |
| `scripts/index_c_api.py` | `$GISBASE/include/grass/*.h`, `~/dev/grass` | `data/api_c.json`, `corpus/api/c/` |
| `scripts/harvest_addons.py` | `~/dev`, `~/dev/grass-addons*`, addon install dirs | `data/addons.json`, `corpus/addons/` |
| `scripts/build_cartography.py` | the map-styles/standards report (`$GRASSGIS_MAP_STYLES`) | `data/cartography.json`, `corpus/cartography/` |

`build all` runs the first five; `build_cartography.py` is run by hand until
`corpus/cartography/` is wired into the tools (it needs the report folder and
degrades quietly when that folder is absent).

## Development

`.venv/bin/pytest tests/` (or `python3 tests/grassgis_test.py`). Agent
conventions and the design history are in `AGENTS.md` and `README_for_LLM.md`.

Licence: Unlicense. Manual pages and dumped docstrings remain under the GRASS
GPL; they are distributed with GRASS itself and reproduced here for reference.
