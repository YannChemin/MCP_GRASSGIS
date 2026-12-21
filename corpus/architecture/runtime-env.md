# How a GRASS module actually runs

A GRASS module is a plain executable; it becomes a *GRASS* module by reading its
session from the environment (`GISBASE`, `GISRC`) and its interface from
`G_parser`/`g.parser`. This page covers startup (`lib/init/grass.py`), the
session/environment contracts, the region-override and verbosity knobs, exit
codes, and the traps that break parallel batch automation. Canonical var
reference: `lib/init/variables.md` (installed as `$GISBASE/...` docs).

## Startup binary: `grass` (`lib/init/grass.py`)

Verified CLI surface (8.6.0dev; `grass.py:237–347`):

```
grass [FLAG]... GISDBASE/PROJECT/MAPSET [--exec EXECUTABLE [EPARAM]...]
grass --tmp-project [geofile | EPSG | XY] --exec EXECUTABLE ...
grass --tmp-mapset GISDBASE/PROJECT/ --exec EXECUTABLE ...
Flags: --text | --gtext | --gui   --config param   -e (exit after creation) -f
       --tmp-location  (deprecated alias of --tmp-project)
```

- `--exec` runs any command inside a session and exits with the command's code —
  the headless unit of automation (used everywhere in the corpus).
  `--tmp-project`/`--tmp-mapset` create **and clean up** throwaway projects/
  mapsets around one `--exec` call (they are mutually exclusive; grass.py:2029).
- Inside `--exec` a full session is live: modules, `g.parser`, `python3 -c
  "import grass.script as gs"` all work (setup via `grass.script.setup.init`).
- Without `--exec`, startup drops into the chosen UI (`--text` shell with
  `g.parser`-compatible prompts, `--gtext` curses, `--gui` wxGUI).

## Session variables

- `GISBASE` — install root (`/usr/local/grass86` here); modules, `etc/`,
  `include/grass/`, `docs/`, `gui/`, `driver/` all resolve from it. Binaries
  must match the libgis ABI; `GRASS_COMPATIBILITY_TEST=0` is the escape hatch
  when `GIS_H_VERSION` mismatches (variables.md).
- `GISRC` — path to the *runtime* session file (temp copy of `$HOME/.grass8/rc`)
  carrying `GISDBASE`/`LOCATION_NAME`/`MAPSET` lines like `GISDBASE='/path';`.
  This file is the session; everything else derives from it:
  `gs.gisenv()` runs `g.gisenv` (which reads lib/gis env state), C uses the
  gislib's copy of the same values. Two sessions in one process = two env dicts
  differing in `GISRC` — never mutate `os.environ` to switch.
- Region overrides: `GRASS_REGION` (inline Cell_head text, `;`-separated —
  same syntax as the WIND file) and `WIND_OVERRIDE` (name of a saved region in
  `windows/`) replace the mapset WIND **for this process only**; this is how
  the GUI and parallel workers avoid WIND write races (variables.md:480–500).
- Overwrite/verbosity: `GRASS_OVERWRITE=0|1` and `GRASS_VERBOSE=-1..3`
  (`-1` silence incl. errors, `0` errors+warnings, `1` progress, `2` normal,
  `3` verbose). `g.parser` propagates `--o/--q/--v` into these; child modules
  inherit them — test the variables, not argv.
- `GRASS_MASK` — use a differently named raster as the r.mask MASK.
- Render vars (display stack, see [gui-architecture](gui-architecture.md)):
  `GRASS_RENDER_IMMEDIATE=cairo|png|ps|html|default` picks the framebuffer
  driver; `GRASS_RENDER_WIDTH/HEIGHT` (640x480 default), `GRASS_RENDER_FILE`,
  `GRASS_RENDER_FRAME`, `GRASS_RENDER_LINE_WIDTH`, `GRASS_RENDER_TEXT_SIZE`,
  `GRASS_RENDER_COMMAND` (external renderer script, Python only).
- Addons: `GRASS_ADDON_PATH` (extra module dirs), `GRASS_ADDON_BASE` (addon
  GISBASE, default `~/.grass8/addons` on Linux), `GRASS_ADDON_ETC`.
- gisenv-side knobs via `g.gisenv set=`: `DEBUG`, `WX_DEBUG`, `MEMORYMB`
  (raster row cache, default 300 MB), `GIS_LOCK`, `OVERWRITE`, `MONITOR`
  (managed by [d.mon](gui-architecture.md)).

## Exit codes and error flow

- `G_fatal_error` -> `exit(EXIT_FAILURE)` = **1** (lib/gis/error.c:153–185),
  unless a custom handler is installed (`G_set_error_routine`).
- `G_parser` failure: modules do `if (G_parser(argc, argv))
  exit(EXIT_FAILURE);` — same code 1. Success is 0; no other codes are part of
  the contract, so shell wrappers only branch on `0 != $?`.
- Python: `CalledModuleError` (non-zero rc of a child module), `gs.fatal()`
  exits 1 or raises `ScriptError` with `gs.set_raise_on_error(True)`.
  `--overwrite`/missing-mapset and friends fail as fatal errors too.

## Batch automation gotchas

- **One writer per mapset**. WIND/temp-file locking is per mapset
  (`GIS_LOCK` names the owning PID — `lib/init/lock.c`); parallel workers must
  use separate mapsets (`--tmp-mapset`, or N mapsets in one project) and merge
  results afterwards. Reading one mapset from many workers is fine.
- **Region races**: never run `g.region` globally in parallel pipelines; pass
  `GRASS_REGION`/`WIND_OVERRIDE` per call or `gs.region_env(...)` env prefixes.
- **Session identity**: `os.environ["GISRC"]` is process-wide. For many
  sessions in one interpreter use `gs.create_environment(gisdbase, loc, ms)`
  + explicit `env=` per call; `gs.sanitize_mapset_environment()` fixes envs
  captured from elsewhere.
- **Temp mapset lifecycle**: `--tmp-project`/`--tmp-mapset` delete on exit;
  crash leftovers go to the system tmp area and are cleaned by
  `lib/init/clean_temp.c` (`clean_local_account` style helpers on next
  startup) — still, unique names (`gs.tempname`, `append_node_pid`) prevent
  cross-job clashes inside one mapset.
- **Missing GISBASE**: error `GISBASE not set` comes from *importing*
  `grass.script` outside any session (its `check()` probes
  `$GISBASE/...`); init first (`grass --exec` or `grass.script.setup.init`).
- **Two installations coexist** here (`/usr/local/grass86` 8.6.0dev,
  `/usr/lib/grass84` 8.4.1): pin `PATH`/`MODULE_TOPDIR` explicitly in scripts;
  `--exec` resolves binaries from the startup binary's own GISBASE.
- **stdout portability**: `-g`/`--format=csv/json` output of the driving module
  is the reliable interface (`r.univar -g` and `-t` are flagged *deprecated* in
  8.6, `format=json` is the replacement — verified in `r.univar --help`).
