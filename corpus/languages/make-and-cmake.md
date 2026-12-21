# Building modules: GNU Make and CMake

GRASS has two build systems driving the same module tree: the classic GNU Make
infrastructure (`include/Make/*.make`) and, since 8.5, CMake
(`CMakeLists.txt` at every level, docs in
`~/dev/grass/doc/development/building_with_cmake.md`). Addons
(`~/dev/grass-addons` mirror: `src/<family>/<module>`) build against an
*installed* GRASS with either system, driven by `g.extension`. Local note: the
user's standalone addon repos keep **both** a `Makefile` and a `CMakeLists.txt`.

## Make: how a module gets built

- Every module dir has a `Makefile` with `MODULE_TOPDIR` (relative `../..` in
  core, or an absolute path to a GRASS source or installed distribution) and
  `PGM = <module.name>`, then
  `include $(MODULE_TOPDIR)/include/Make/Module.make`.
- `include/Make/Module.make` (verified content) pulls `Vars.make`,
  `Rules.make`, `Html.make`, `Compile.make`, sets `PACKAGE = "grassmods"`,
  `HTMLSRC = $(BIN)/$(PGM)$(EXE)`, and defines the `cmd` target:
  `$(BIN)/$(PGM)$(EXE): $(ARCH_OBJS) $(DEPENDENCIES)` linked via
  `$(call linker)`, `ETCFILES` installed into `$(ETC)/$(PGM)/`, and an
  `install:` target copying bin + `docs/html` + `docs/mkdocs/source` + man page.
  Default target for most modules: `default: cmd html` (or `default: docs` for
  documentation-only dirs).
- Full fragment inventory in `include/Make/`: `Compile.make DB.make Dir.make
  Docs.make Doxygen.make Etc.make Grass.make GuiScript.make Html.make
  HtmlRules.make Install.make Lib.make Module.make Multi.make NoHtml.make
  Vars.make Rules.make` — `Lib.make` for `lib/` trees (also ships
  `lib/CMakeLists.txt` in the same dirs).
- Multi-file modules: `OBJS = a.o b.o`; several modules in one dir use
  `Multi.make`; `subpackage.make`? TODO verify naming of sub-make helpers for
  nested dirs.
- Core build: `./configure && make` at the top of `~/dev/grass` produces
  `dist.$ARCH/` (`dist.x86_64-pc-linux-gnu/` exists in the tree); a lone module
  compiles with `cd raster/r.slope.aspect && make` after a core build.

## Building against an installed GRASS

```bash
cd ~/dev/myaddon/r.foo/
make MODULE_TOPDIR=/usr/local/grass86
```

This works because installation deploys the build system next to the headers:
`/usr/local/grass86/include/Make/` (verified: same fragment list) plus
`include/grass/**.h` and `lib/` linkage info. `ARCH_OBJS`/`$(BIN)` then resolve
under the distribution dir; `g.extension` invokes exactly this (or CMake) under
the hood. On this machine: `/usr/local/grass86` (8.6.0dev) and
`/usr/lib/grass84` (8.4.1) are both usable `MODULE_TOPDIR`s.

## CMake (core and addons)

From `doc/development/building_with_cmake.md` (verified):

```bash
cmake -B build                        # out-of-source; settings are sticky
cmake -B build -DWITH_MYSQL=ON -DWITH_FFTW=OFF -DCMAKE_BUILD_TYPE=Debug
cmake --build build -j$(nproc)        # -G Ninja available and faster
cmake --install build -DCMAKE_INSTALL_PREFIX=$HOME/grass-install  # prefix set at configure!
```

- `WITH_*` options mirror `./configure` flags; *default-on* dependencies
  (PDAL, GEOS, FFTW...) are treated as required — disable explicitly on small
  systems. `-DUSE_CCACHE=ON` instead of `CC="ccache gcc"`.
- Run uninstalled from `build/output/bin/grass`; per-module target:
  `cmake --build build --target r.slope.aspect`; `clean` target per module or
  `rm -rf build` for full reset (comparison table at the doc's end).
- **Addons + CMake = install required**: `g.extension` selects the build system
  automatically, but with a CMake-built GRASS the addon is compiled with CMake
  per its own `CMakeLists.txt`, and `g.extension` must run from an *installed*
  GRASS (the `build/output` tree lacks the addon machinery) — verified quote in
  building_with_cmake.md:157–170. Put the install prefix in `~`, no root
  needed.

## g.extension (the actual installer)

Verified `g.extension --help` (8.6.0dev):

```
Flags: -l list official repo   -c list with descriptions   -g list shell-style
       -a list installed       -s install system-wide      -d download only
       -i compile only, no install    -f force removal (operation=remove)
       -t operate on toolboxes (experimental)   -o url is a fork of the official repo
Parameters: extension=name  operation=add|remove  url=URL|directory  prefix=path
            proxy=...  branch=<git branch>
```

- Correction to common lore: **`-g` lists the official addons directory in
  shell-script style; it does not enable GitHub.** GitHub fetching from
  `OSGeo/grass-addons` is the default; `url=` accepts any git/svn checkout URL
  or a plain local directory ("supported only on Linux and Mac"), `branch=` for
  git branches. TODO verify svn support remaining.
- `prefix` defaults to `$GRASS_ADDON_BASE` (`~/.grass8/addons` on Linux,
  `lib/init/variables.md`); `-s` writes into the distribution (needs root).
  Addon plumbing lands in `$(prefix)/bin`, `etc`, `docs`, `scripts` — real
  example on this box: `/usr/lib/grass/addons/` with `bin/ etc/ docs/ scripts/`
  (plus `g.extension.github`-style extras, see
  [addon-distribution](../architecture/addon-distribution.md)).
- Typical flows:

  ```bash
  grass --tmp-project XY --exec g.extension extension=r.example operation=add
  grass --tmp-project XY --exec g.extension extension=r.example url=$HOME/dev/r.example -d
  grass --tmp-project XY --exec g.extension operation=remove extension=r.example
  ```

## grass-addons CI (brief)

Upstream OSGeo/grass-addons runs GitHub Actions
(`.github/workflows/`) that build addons on Linux/macOS/Windows against
released GRASS on every PR. TODO verify exact workflow file names — mirror
`~/dev/grass-addons/.github/workflows/` before citing specifics. Local-only
addons (most `i.hyper.*`, `r.hydro.*`, `t.crop.*` repos under `~/dev`) are not
covered by it: build them per the flows above.
