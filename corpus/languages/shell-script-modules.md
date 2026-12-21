# Shell (and legacy) script modules

Script modules — POSIX `sh`, Python, and historically Perl — get their GRASS
interface from `g.parser` (`~/dev/grass/general/g.parser/`, a C program since
GRASS 7: `main.c`, `parse.c`, `rules.c`, `standard_option.c`, `translate.c`,
`revoke.c`), which reads directive comments from the script header and
re-executes the script with `GIS_OPT_*`/`GIS_FLAG_*` set. This page is the
authoritative directive syntax. Same directives work for Python modules via
`gs.parser()` — see
[python-scripting.md](python-scripting.md#g-parser-driven-scripts).

## Directive syntax

Both `# %` and legacy `#%` prefixes are accepted (`#%Module` old style); in
Python use `# %` for PEP 8 (g.parser.md is explicit about this). Parsed by
`general/g.parser/parse.c`:

```sh
#!/usr/bin/env sh
#%Module
#% description: Watershed delineation wrapper
#% keywords: hydrology,watershed
#%end
#%option G_OPT_R_ELEV            # standardized option (one-liner, no key: ...)
#%end
#%option
#% key: threshold
#% type: integer
#% required: yes
#% options: 1-100000
#% key_desc: cells
#% answer: 1000
#% description: Minimum basin size
#% guisection: Settings
#%end
#%flag
#% key: c
#% label: Use covariates
#% description: Adds covariate columns to the output table
#% suppress_required: yes
#%end
```

Block fields (parse.c command words): `key`, `type` (`integer|double|string`),
`required`, `multiple`, `options`, `answer`, `label`, `description`,
`guisection`, `gisprompt`, `key_desc`, `rules`, `suppress_required`, `overwrite`
(module-level), `end`. `keyword`/`keywords` accepted (plural deprecated). The
one-line `#%option G_OPT_R_MAP` form expands a standardized option
(`STD_OPT_STRINGS[]` in `general/g.parser/standard_option.c` must stay in sync
with the `STD_OPT` enum in `grass/gis.h`); standard flags come from `STD_FLG`
(`G_FLG_V_TABLE`, `G_FLG_V_TOPO`).

`gisprompt` is three comma-separated fields `age,element,desc`
(`G__split_gisprompt`, lib/gis/parser.c:1835): `age` in
`old|new|any` (does the element already exist), `element` a GRASS element name
(`cell`, `grid3`, `vector`, `window`, `group`, ...) or `element` for a generic
element picker, `desc` the GUI prompt type (`raster`, `vector`, ...). This is
what makes the GUI file-pickers element-correct and independent of the
`$GISDBASE` layout — never prompt strings yourself.

## How g.parser drives the script

```sh
eval "$@"            # nothing to do: g.parser re-invokes us with env set
for opt in $GIS_OPT_INPUT ; do ... done     # multiple -> comma list (use IFS=,)
[ "$GIS_FLAG_C" ] && ...
```

- Usage: `g.parser script.sh [args...]` or embedded via `eval "$@"` style
  re-invocation; values arrive as environment variables `GIS_OPT_<KEY>` /
  `GIS_FLAG_<KEY>` (example literally in `g.parser.md:146`). With a leading
  `-` (script on stdin) it prints `opt_<name>=<value>` lines instead, for
  `eval`-based embedding in another shell (g.parser.md:45–50).
- `--description`/null-separated value output modes exist for GUI/driver use
  (g.parser.md:19–30); `--handle` etc. exact list: run `g.parser --help`.
  TODO verify full flag inventory.
- Standard interface flags are handled entirely by g.parser/G_parser:
  visible `--overwrite --help --verbose --quiet --ui --qtui` (verified in
  `r.univar --help` on 8.6.0dev), plus the machine outputs
  `--interface-description` (XML against `$GISBASE/gui/xml/grass-interface.dtd`),
  `--html-description`, `--rst-description`, `--md-description`,
  `--wps-process-description`, `--json`, `--script` (shell boilerplate
  generator, parser.c:482–545). Never parse or shadow these; the docs'
  `--md`/`--wikipage`/`--json-description` spellings do **not** exist — such
  tokens fall through to the usage text with exit 1.

## Environment contracts (respect these)

- `--o` in the caller becomes `GRASS_OVERWRITE=1`, `--q`/`--v` become
  `GRASS_VERBOSE=0|3`, and g.parser exports them to child modules
  (g.parser.md: *Rather than checking whether --o, --q or --v were used, you
  should be checking GRASS_OVERWRITE and/or GRASS_VERBOSE*). Scripts that call
  other modules inherit them for free — do not re-parse `"$@"` for them.
- `GRASS_REGION` / `WIND_OVERRIDE` (lib/init/variables.md) may be set by the
  caller (e.g. the GUI); `export` nothing that clobbers them.
- `--ui`/`--qtui` are answered by the GUI auto-generated dialog
  (derived from these directives + `gisprompt`/`guisection`).

## Running from the shell outside/inside sessions

```bash
grass --tmp-project XY --exec ./my_script.sh a=1        # stateless run
grass ~/grassdata/myproject/PERMANENT --exec ./my_script.sh ...
```

- Inside a session scripts are ordinary PATH modules; `--exec` (lib/init/grass.py)
  is the batch entry (see [runtime-env](../architecture/runtime-env.md)).
- Exit code contract: 0 success, non-zero = failure; use
  `g.message -e "..."` (fatal) which exits 1, or `exit 1`. `set -e` alone is
  unsafe with module pipelines — check statuses explicitly.
- Prompting in scripts must use standardized options (`G_OPT_*`) or
  `gisprompt` elements so paths work whatever the dbase layout is; raw
  `$GISDBASE` string surgery breaks in `--tmp-project` runs.

## Legacy languages

- Perl addons from GRASS 5/6 used the same directives translated through
  `g.parser` (the source still ships `test.pl` alongside `test.sh`/`test.py`);
  a Perl addon must invoke `exec g.parser "$0" "$@"`-style handoff on modern
  GRASS. New addons: shell or Python only. TODO verify Perl support status in
  8.x g.parser.
- Windows: `lib/init/grass.bat.in` + `winlocale.c`; scripts run under
  `sh.exe` from the OSGeo4W stack — keep POSIX `sh`, avoid bashisms.
