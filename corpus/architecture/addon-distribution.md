# Addon distribution: grass-addons, g.extension and this machine

GRASS addons are per-module source directories compiled into a second "GISBASE"
(`$GRASS_ADDON_BASE`) and put on PATH at startup. The canonical repository is
OSGeo/grass-addons; on this machine there is additionally a large body of
**local-only** addon projects under `~/dev` (`i.hyper.*`, `r.hydro.*`, `r.in.*`,
`t.*`, ...), which this corpus harvests into `corpus/addons/`. Mechanics below
are verified against `scripts/g.extension/g.extension.py` (8.6.0dev) and the
`g.extension --help` output.

## grass-addons repository layout

Verified against the local mirror `~/dev/grass-addons/`:

```
grass-addons/
  src/            # one tree per module *family*, mirroring core layout
    db/  display/  general/  gui/  hadoop/  imagery/  misc/  raster/
    raster3d/  temporal/  tools/  vector/
    toolboxes.xml          # toolbox definitions over addon modules
  Makefile  doc/  Fuzz/  ...
  src/<family>/<module>/   # e.g. src/imagery/i.hyper.indices/
    Makefile  [CMakeLists.txt]  <module>.py|.c  <module>.html/.md ...
```

Multi-file addons keep extra sources beside the entry script; Python package
style addons (e.g. the `i_hyper_lib` family on this machine:
`~/dev/i.hyper.lib_ecosis`, `i.hyper.lib_gsti`, `i.hyper.lib_ossl`,
`i.hyper.lib_relab`, `i.hyper.lib_server`, `i.hyper.lib_usgs`,
`i.hyper.lib_zenodo`) ship a reusable package consumed via `ETCFILES`/`etc/`.
`hadoop/` and `models/` are repo-only families (Hadoop/`hd.*` and model
examples).

## g.extension mechanics

Source: `scripts/g.extension/g.extension.py` (plus `g.extension.all`).
Key internals: `GIT_URL = "https://github.com/OSGeo/grass-addons/"`
(g.extension.py:182) is the default fetch source; the Git helper can build "a
minimal working copy of a git repository without content" (:269, sparse
checkout) and fetch single addon trees (:308/:325). Verified interface
(`g.extension --help`):

```
flags:  -l list official repo   -c list with descriptions
        -g list in shell-script style         <- NOT "use GitHub"
        -a list installed        -s install system-wide
        -d download source only  -i compile only (no install)
        -f force removal         -t operate on toolboxes (experimental)
        -o url is a fork of the official repo
params: extension=name  operation=add|remove  url=URL|directory
        prefix=path (default $GRASS_ADDON_BASE)  proxy=...  branch=<branch>
```

- Fetch paths: default = official GitHub repo (sparse git); `url=` accepts any
  git URL, an svn URL (legacy — TODO verify remaining support) or a **local
  directory** (Linux/macOS only per help text); `branch=` pins the git branch;
  `-o` relaxes the fork is-a-grass-addons-layout assumption.
- Build path: compile with the addon machinery of the *installed* GRASS —
  `make MODULE_TOPDIR=$GISBASE`-style or CMake when GRASS was CMake-built
  (`doc/development/building_with_cmake.md:157–170`: g.extension "compiles the
  addon using CMake automatically"; requires `cmake --install`ed GRASS, not
  `build/output`). See [make-and-cmake](../languages/make-and-cmake.md).
- `g.extension.all` batch-installs everything behind a prefix;
  the local addon `g.extension.github` (page in `corpus/addons/`) is a GitHub
  helper variant.

## Where addons land on this machine

- Per-user default is `$GRASS_ADDON_BASE` = `~/.grass8/addons` (GNU/Linux,
  `lib/init/variables.md`); `-s` installs system-wide (needs root), `prefix=`
  anywhere else. Startup injects `$(prefix)/bin` onto PATH (plus
  `GRASS_ADDON_PATH` extras) and `etc/` via `GRASS_ADDON_ETC`.
- System-wide here: `/usr/lib/grass/addons/` with the standard shape
  `bin/ etc/ docs/ scripts/` (e.g. `bin/p.albedo`, `p.cam2map`, `p.crater`,
  `p.automos` — a large planetary/`p.*` family) plus bundled data
  (`missions/`, `bodies/`, `landing.qt`, `g.gui.landing/`) and loose Python
  libraries (`p_lib.py`, `p_meta.py`, `p_spice.py`). Installed addons
  coexist per-GRASS: `/usr/local/grass86` (8.6.0dev) vs `/usr/lib/grass84`
  (8.4.1) each see `$GISBASE`-relative addon dirs, `GRASS_ADDON_BASE` decides
  the user one.

## Local-only addon projects (~/dev)

- `~/dev` holds hundreds of standalone module-named repos
  (`r.hydro.anuga`, `r.hydro.hbv*`, `r.hydro.rri`, `r.in.emit`, `r.in.landsat`,
  `t.crop.yield`, `t.drought`, `i.hyper.*`, `v.in.*`...), many never pushed to
  grass-addons. Two grass-addons mirrors sit beside them:
  `~/dev/grass-addons` and `~/dev/grass-addons-emit-radiance`.
- A folder qualifies as an addon project when it contains "a script carrying
  g.parser directives (`# %module` / legacy `#%Module`) or a C source calling
  `G_define_module`" — the exact rule used by this corpus's harvester.
- Install such a project without publishing:
  `g.extension extension=i.hyper.indices url=$HOME/dev/i.hyper.indices`
  (build from the directory directly; `-d`/`-i` for inspection).

## This repo's harvesting pipeline

`scripts/harvest_addons.py` (docstring is the spec) scans, in order:
1. `~/dev` top-level module-named folders (the user's own, mostly
   **local-only**), 2. `~/dev/grass-addons/src`, 3.
   `~/dev/grass-addons-*` siblings (e.g. `-emit-radiance`), 4. installed addon
   trees (`/usr/lib/grass/addons`, `$GISBASE/addons`). For each module it parses
  the g.parser directives or the C `struct Option`/`G_define_module`
  assignments for description/keywords/flags/options, includes converted
  manpage/README, and maps every source file with `file:line` references to
  its `def`/top-level functions. Outputs:

  - `corpus/addons/<module>.md` — one page per addon module (docs +
    provenance + source map);
  - `corpus/addons/_overview.md` — grouped by family, online vs local-only;
  - `src/grassgis/data/addons.json` — the machine-readable registry
    (584 addon modules registered, 86 local-only as of the 2026-12-20 run).

## Keywords, discoverability, CI

- Addon interfaces carry the same `<keywords>` as core modules
  (`G_add_keyword`/`# %keywords`), so g.parser-based addons land in the wxGUI
  keyword trees and the docs tag pages automatically (see
  [module-system](module-system.md)). Shell tab-completion for installed addons:
  TODO verify — completion scripts consume `--help`/usage text, there is no
  core-completion shipping with GRASS; `g.modeler`/GUI autocompletion uses
  `--interface-description`.
- Upstream CI: OSGeo/grass-addons runs GitHub Actions under
  `.github/workflows/` (multi-platform addon compile checks on PRs); local-only
  repos get none of that — the corpus harvester + `g.extension url=...`
  compile checks are the practical QA for them. TODO verify workflow names in
  `~/dev/grass-addons/.github/`.
