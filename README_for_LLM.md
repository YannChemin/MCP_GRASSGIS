# README for LLM agents: grassgis-mcp

This file is for a language model (or a new developer) taking over work on
this repository. It records the goal, the design rules, the code and corpus
map, how to run and test, the development history and the open work. The user
README (`README.md`) covers installation and the tool surface; read it too.

State as of 20 December 2026. Licence: Unlicense (no copyright line).

---

## 1. Goal

grassgis is a **Model Context Protocol (MCP) server that makes an LLM fluent
in GRASS GIS (8.x)**, on this machine and from this machine's own material:

- every **module** (1 264 registered, core + installed addons) with its exact
  interface and manual page (1 600+ converted pages);
- every **addon project in `~/dev`** (765 modules, 126 of them **local-only**,
  not mirrored anywhere online) with provenance, parsed interface, source map
  and bundled docs;
- the **programming APIs**: Python (grass.script/pygrass/temporal/jupyter,
  564 symbols with docstrings) and C (4 497 prototypes with header, brief and
  `file:line` in `~/dev/grass`);
- **languages** (how to write a module in Python, C, shell; how to build it)
  and **low-level architecture** (library map, raster/vector engines, runtime
  environment, module system, TGRASS, g.extension);
- **recipes**: runnable workflows plus a curated index of online recipe
  sources (`corpus/recipes/ONLINE_SOURCES.md`).

It answered to three clients out of the box: **OpenCode**, **Mistral Vibe**
and **Claude Code**, via `grassgis register` (see `clients.py`).

## 2. Non-negotiable design rules

1. **Read-only at query time.** The server reads files and registries only; it
   never runs GRASS, never touches the network, never writes outside
   `~/.cache/grassgis/` (the FTS index).
2. **Everything is regenerable.** Generated pages come from `scripts/`
   generators over local sources (installed GRASS headers/manuals, `~/dev/grass`,
   `~/dev` addon repos). Hand-edits belong only in `corpus/languages`,
   `corpus/architecture`, `corpus/recipes`, `corpus/INDEX.md`.
3. **Provenance over prose.** Registry records carry the exact path (and
   `file:line` where parsed) so the agent can go read the source: `~/dev/...`
   or `$GISBASE/...` locations are the ground truth.
4. **Local addons are first-class.** Many `~/dev` addons are unpublished; the
   harvester marks `local-only` vs `in grass-addons` and the corpus page is
   often the only documentation that exists.
5. **Token-efficient answers.** Tools return compact cards (tables, bullets,
   `truncate()` bounds); `mode="full"` is the opt-in for whole pages.

User-level rules from `~/.claude/CLAUDE.md` also apply:

- **Git**: never commit or push. The user commits, and their commit message is
  always the single word `update`.
- **Credits**: no tool attribution in published work.
- **Style**: Python formatted with `ruff format` (line length 130, configured
  in `pyproject.toml`), Sphinx-style docstrings, Unlicense (`SPDX`) headers.
- **Source lookup**: read `~/dev` sources first; XERJ indexes them
  (`xerj def "Rast_open_old" --prefix dev-grass`).

## 3. Repository map

```
MCP_GRASSGIS/
├── install.sh              uv venv, editable install, then `grassgis register`
├── pyproject.toml          package grassgis-mcp 0.1.0; scripts grassgis, grassgis-mcp
├── README.md               user documentation (tools, CLI, rebuild)
├── README_for_LLM.md       this file
├── AGENTS.md               working rules for agents in this repo
├── scripts/                corpus generators (run offline, at build time)
│   ├── build_manuals.sh      $GISBASE/docs/html -> corpus/manuals (pandoc, parallel)
│   ├── build_modules.py      --interface-description of every executable -> data/modules.json
│   ├── build_cartography.py  the map-style report -> corpus/cartography + data/cartography.json
│   ├── check_render_runtime.sh  runs every render script and reads each class colour back
│   ├── render_specimen.py    the specimen maps and the colour check of that script
│   ├── symbol_overlay.sh     private GRASS etc folder with the mapstyle_* signs, for GRASS_ETCDIR
│   ├── ink_statistics.py     prints the tables of cartography/colour-tables.md
│   ├── dump_python_api.py    grass.* introspection -> data/api_python.json
│   ├── index_c_api.py        include/grass/*.h + ~/dev/grass -> data/api_c.json
│   └── harvest_addons.py     ~/dev (top-level + nested PGM folders, GRASSGIS_ADDON_ROOTS) + grass-addons* -> data/addons.json
├── src/grassgis/
│   ├── config.py           corpus/data/cache paths, installation discovery
│   ├── corpus.py           FTS5 index over corpus/ (cached in ~/.cache/grassgis)
│   ├── registry.py         lazy loaders for data/*.json
│   ├── api.py              all operations (shared by MCP server and CLI)
│   ├── mcp_server.py       MCPServer tools + prompts (stdio)
│   ├── cli.py              `grassgis` subcommands incl. build and register
│   ├── clients.py          register the server in LLM clients (JSONC/TOML-aware)
│   └── data/               modules.json, addons.json, api_python.json, api_c.json
├── corpus/                 the knowledge itself (see corpus/INDEX.md)
└── tests/grassgis_test.py  structural smoke tests over registries + corpus
```

## 4. How the pieces work

- `api.py` is the only place with answer formatting; `mcp_server.py` and
  `cli.py` are thin wrappers. Keep it that way so every new capability gets a
  CLI flag for free.
- `corpus.py` builds one SQLite FTS5 database (`~/.cache/grassgis/corpus.db`)
  over all `corpus/**/*.md` (about 2 300 pages) keyed by a fingerprint of
  path+length; rebuild is automatic when the tree changes.
- `registry.py` loads the five `data/*.json` once and caches them
  (`registry.reload()` after a rebuild).
- `modules.json` came from `--interface-description` XML (task.dtd): the
  parser tolerates modules that only carry `<description>` (no `<label>`);
  standard flags (`help`, `ui`, `overwrite`, `verbose`, `quiet`) are stored but
  hidden from cards.
- `harvest_addons.py` detects modules by g.parser directives (`# %module`,
  legacy `#%Module`) in scripts and `G_define_module()` in C, parses their
  flags/options from the same blocks, converts bundled manpages with pandoc
  and maps `def`/top-level functions per source file.
- `clients.py` is carried over from `~/dev/MCP_geovision` (same author's
  convention): it edits JSON-with-comments configs as text (span parser) so
  comments survive, backs up before writing, and supports OpenCode style,
  Codex/Vibe TOML, and `claude mcp add` for Claude Code.

## 5. Run and test

```sh
./install.sh                       # venv + install + register
.venv/bin/grassgis env             # what is installed, corpus provenance
.venv/bin/pytest tests/            # or: python3 tests/grassgis_test.py
.venv/bin/grassgis build all       # regenerate corpus after a GRASS upgrade
bash scripts/check_render_runtime.sh   # about @MIN@ min, starts its own GRASS sessions
.venv/bin/grassgis-mcp             # run the MCP server on stdio (debug)
```

`tests/` never needs a GRASS session; `scripts/check_render_runtime.sh` does, and is the only
check that looks at a rendered sheet (a static option check cannot see a class that did not
draw).

## 6. Development history

### 20 December 2026

- Scaffolded like the sibling `MCP_geovision` / `MCP_Debian_tools`
  repositories (same `mcp>=2,<3` `MCPServer` surface).
- Built the corpus in one pass: 1 602 manual pages (pandoc), 1 264 module
  interfaces (after fixing `<label>`-less XML tasks), 564 Python API symbols,
  4 497 C prototypes in 130 headers, 584 addon modules harvested from `~/dev`.
- Fixed while building: (a) `--json-description` is not usable in this build,
  `--interface-description` is the structured source of truth; (b) many tasks
  only emit `<description>`, so label falls back to its first sentence;
  (c) module executables can fail transiently under load - one retry.
- `mistral-vibe` configures MCP servers in `~/.vibe/config.toml` with
  `mcp_servers = [{ name = ..., transport = "stdio", command = ... }]` - the
  `toml-vibe` editor in `clients.py` writes exactly that.
- Hand-written corpus completed the same day: `corpus/languages/` (8 pages:
  grass.script, pygrass, jupyter, TGRASS, C modules, shell modules,
  Makefile/CMake), `corpus/architecture/` (10 pages: library map,
  project/mapset/region, runtime env, raster and vector engines, module system,
  temporal framework, addon distribution, wxGUI), `corpus/recipes/` (16
  workflows + index + `ONLINE_SOURCES.md` with 40 online recipe sources, every
  flag verified with `--help` against this build). Claims the authors could not
  confirm locally are marked `TODO verify` (56 across the curated pages) -
  these are the natural first fixes when someone can check them.
- Registered on 20 December 2026 in OpenCode, Mistral Vibe and Claude Code
  (`grassgis register --only claude opencode vibe`; configs backed up next to
  themselves as `*.bak-grassgis-<date>`).

### 21 December 2026

- Added `corpus/cartography/`: the machine-readable core of official
  map-making standards, ingested from the report
  `~/Documents/LaTex/Report/20261220_PERSO_Map_Styles_Standards_Display` by the
  new `scripts/build_cartography.py` - 11 compiled palettes as `r.colors` rules
  (+ hypsometric ramps and per-class ink/width/casing tables), generated
  `d.vect` render scripts, 948 GRASS symbol files, the 149-class entity scheme,
  `registry/*.csv` (class matrix, substitutions) and an index of 307 surveyed
  standards with URLs and provenance. Nothing but the GRASS-usable part was
  taken: no figures, no 900 MB of raw agency data.
- Fixed `harvest_addons.py`, which had two defects that mattered: it walked
  bundled virtualenvs (one local addon ships `.venv-anuga/`, so three 1.1 MB
  pages of ANUGA and Cython internals passed for addon docs), and it named each
  page after the source file stem, so every C addon whose source is `main.c`
  collapsed into a single page named `main` that carried the wrong provenance.
  It now prunes vendored/build/venv trees (`site-packages`, `.venv*`,
  `node_modules`, `build`, `dist`, caches), takes the module name from the
  folder's Makefile `PGM` (or the folder itself) when the stem is generic, and
  deletes pages a harvest no longer produces. Addon modules 584 -> 765,
  local-only 86 -> 126, and no addon page above 90 kB.
- Served the cartography: `cartography` is now an indexed section (reachable from
  `grass_search`, `grass_topics`, `grass_topic`), `api.mapstyle` plus the
  `grass_mapstyle` MCP tool and the `grassgis mapstyle` CLI answer palette /
  class / standard queries, `config.SECTIONS` and `registry.cartography()` carry
  the registry, and `grassgis build all` runs `scripts/build_cartography.py`
  (quietly skipping a machine without the report folder).
- Made the shipped assets actually run here, and verified it: all 11 render
  scripts (1 740 `d.*` calls) now complete in a scratch session with no error,
  after the ingest ports them onto this build - legacy option names,
  `type=boundary+centroid`->`type=area`, paper units wrapped in `px_pt()`/`px_cm()`
  with `DPI` at the top, themed `layer=<name>` -> numeric `$L_<name>`, `alpha=` and
  `icon_area=0`/`icon_line=0` dropped, glyph dirs linked into
  `$GISBASE/etc/symbol` (the only place `icon=` resolves), 948 glyph files
  rewritten onto the grammar `lib/symbol/read.c` parses (`COLOR r g b`, and a
  `RING` holds `LINE` elements - as generated they did not load at all), and one
  9-field `.legend` file per style passed to `d.legend.vect input=`. All 18
  `.rules` files load in `r.colors`. Each script's header counts its own rewrites.
- Wrote the six practice pages (`cartography/{grass-styling,colour-tables,
  type-labels,legends-layout,output-composition,psmap-print}.md`) plus a
  `cartography/README.md` index, all measured on this build: the `r.colors` rule
  grammar (and the three-number
  line that is accepted but wrong), pinned bands vs measured interpolation, `d.vect`
  label pixels vs `d.text` percentages, the label halo that does exist, and the
  `d.legend.vect` legend file - including that a comment, a blank line or a short
  row segfaults it (`draw.c` indexes `tokens[7]` with no count check).
- Verified the output and font side the same way, which is what the fifth page is
  built from: the cairo driver takes its format from the `GRASS_RENDER_FILE`
  extension (`.pdf`/`.ps`/`.svg` are vector surfaces; page size in points equals
  `GRASS_RENDER_WIDTH`/`_HEIGHT`, measured `1190x842 pts (A3)`); on those surfaces
  geometry stays vector (144 SVG `<path>`s) but **every glyph becomes a ~72 ppi
  bitmap** (one 11-glyph label = 11 bitmaps + 11 soft masks, 33 with `-b`;
  `pdftotext` empty).
- **The layer-stacking rule, which no page said and every script needs**: both raster
  drivers read the previous content back only when `GRASS_RENDER_FILE_READ` is exactly
  `TRUE` (`do_read = p && strcmp(p, "TRUE") == 0`, `lib/cairodriver/graph.c:180-181`,
  `lib/pngdriver/graph_set.c:118-119`), and a vector surface forces `do_read = 0`
  (`graph.c:184-187`), so a plate is a raster surface, always. Measured with
  `render_ign_classique.sh` and reproduced by `scripts/check_render_runtime.sh`: 18 810 ink
  px without the variable, 624 427 with it, and 24 410 ink px (a legend-only page) straight
  to `.pdf` - all three with rc 0 and no stderr. `d.mon` works headless
  because `d.mon start` writes `GRASS_RENDER_FILE_READ=TRUE` into the monitor's `env`
  file (`display/d.mon/start.c:188-242`) and `render_cmd.py:read_env_file()` loads it
  over the caller's environment (a shell `GRASS_RENDER_FILE_READ=FALSE` is ignored);
  `d.mon -u --overwrite` is the only way to keep drawing onto an existing file, since
  plain `--overwrite` erases it to white at start (measured: 196 -> 188 colours with
  `-u`, 196 -> 1 without); `d.mon start=html output=X` puts a 72-byte HTML image map in
  `X`, not an image; `d.out.file` writes nothing at all (it only appends
  its own command line, without a newline, to the monitor's `cmd` queue);
  `d.frame`'s geometry is stored for the wxGUI and **never applied headless** - the
  working mechanism in both modes is `GRASS_RENDER_FRAME=t,b,l,r` (rows/columns from
  the top-left of the image, measured clipping and letterboxing).
- Default font is the `romans` stroke font and an unresolvable `font=` falls back to it
  **silently** (identical ink box to `font=romans`, rc 0; `font=` is a fontcap name, not
  a fontconfig family); `r.blend -c` is broken **by the local `~/dev/r.composite`
  addon** installed over core `r.composite` (its new default writes `out.r/.g/.b`, never the
  single `out` map that `r.blend.py:112-134` then stamps); `d.shade brighten=` is measurable (mean luminance
  31.9/38.0/47.3 at 0/20/50). The preamble `build_cartography.py` writes into every
  render script now states all of this, and so does `corpus/cartography/palettes.md`.
- Added the legibility section to `colour-tables.md`: the surveyed per-style contrast
  counts, plus per-theme ink statistics measured over the 11 compiled styles (water
  median hue 180 and 59 % of its inks under 3:1 against paper, vegetation palest at
  89 %, lettering the only theme where nothing falls under 3:1), the near-duplicate
  ink counts that show what the grey IGN styles separate by 5 levels, and what each
  convention costs in this GRASS (halo, casing pass, oblique face, one call per
  size band, lightened ink instead of alpha).
- Proved the assets at runtime, not just against the module interfaces:
  `scripts/check_render_runtime.sh` builds two specimens (625 areas and 500 points, both
  carrying all 149 class codes, plus the `name` column the four labelling styles read), runs
  every sheet against the environment its own header prescribes, and measures the plate
  (bytes, non-white pixels, distinct colours). All 11 pass on areas, the three icon-heavy ones
  pass on points too (91-101 kB, 1 423-1 800 colours - glyph anti-aliasing is what makes the
  count jump; the areas numbers are lower because there is no text to anti-alias), and the
  `GRASS_RENDER_FILE_READ` pair is measured in the same run: 32 295 B / 18 810 ink px /
  259 colours against 46 426 B / 624 427 / 556 for the same sheet and specimen. `SECTIONS=`
  subsets it, `ONLY=` one sheet. Exit status is the number of failing sheets, so it is a gate,
  not a report.
- Three traps found while writing that checker, all now in the corpus: an areas-only
  specimen makes every `icon=` call draw nothing **without an error** (a point specimen is
  needed, and `v.db.addtable` must come before `v.db.addcolumn` because `v.random` writes no
  table); a missing `name` column is a hard `d.vect` error, not a skipped label
  (`Unable to open select cursor: 'select name from <spec> where cat = N'`); and
  `v.db.update` takes `map/layer/column/value/query_column/where/sqliteextra` and nothing
  else - `query=`/`values=` is refused and `value=` stores its argument verbatim, so quoting
  it stores the quote characters. Each shipped script's header now also names the attribute
  columns it reads (`needed_columns()` in `scripts/build_cartography.py`).

### 31 December 2026

- The map-style report now has 34 styles, and its GRASS scripts have a new form: helpers
  (`ms_area`, `ms_line`, `ms_point`, `ms_label`), one vector map per class, derived maps for
  dashes, hatches and patterns, and `g.pnmcomp` for opacity. The notes of 21 December above
  describe the first form. The ports made then (`px_pt`, `$L_<name>`, dropped `alpha=`, links
  in `$GISBASE/etc/symbol`) are still in `build_cartography.py` but find nothing to change.
- `build_cartography.py` reads the helper calls for the legends and checks each of them.
- `check_render_runtime.sh` was rewritten: a cell for every map, and the colour of each class
  compared with the call that drew it. It replaces the area and point specimens.
- Testing the recipe of `grass-styling.md` showed that the highlight of `d.labels` is in whole
  map units, so label halos came apart at large scales and vanished at small ones. Fixed in
  the report's script generator.
- `harvest_addons.py` does not follow links onto network mounts, which hung when one was off.

## 7. Open work

1. C API pages are header-ordered; group them by lib/ purpose in cards when
   the list is long (`api_lookup` currently flattens).
2. `harvest_addons.py` parses g.parser and C options but not wxGUI
   `toolboxes.xml` toolchains (core GUI addons in `grass-addons/src/gui`).
3. Recipe coverage of radar (InSAR) is thin though several local
   `i.sar.*` / `insar_*` repos in `~/dev` deserve harvested workflow pages.
4. Consider serving corpus pages as MCP **resources** in addition to tools.
5. The `grass84` distro install (`/usr/lib/grass84`) is listed but its manuals
   are not merged into the corpus (they belong to the older 8.4 series).
