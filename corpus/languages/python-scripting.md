# Python scripting: grass.script (gs)

`grass.script` is the subprocess-based scripting API: every GRASS module is
called as a child process and its output parsed. It lives in
`~/dev/grass/python/grass/script/` and re-exports everything from
`core.py`, `utils.py`, `raster.py`, `raster3d.py`, `vector.py`, `db.py`,
`imagery.py` via `python/grass/script/__init__.py`. This is the API to use for
orchestration; the data-plane alternatives are pygrass and the C API. All
functions accept `env=` — a plain dict of environment variables identifying the
session (GISRC etc.), which is the supported way to drive several sessions at
once (see *Environments* below).

## Module runners (`grass.script.core`)

```python
import grass.script as gs

gs.run_command("g.region", raster="elev")            # wait, check rc
out = gs.read_command("r.univar", map="elev", flags="ge")   # -> stdout str
kv  = gs.parse_command("r.info", map="elev", flags="g")     # -> dict
gs.write_command("v.in.ascii", input="-", output="pts", stdin=csv_text)
```

- `run_command` (core.py:566) raises `grass.exceptions.CalledModuleError` when
  the module exits non-zero (doc at :602). `read_command` (:662) returns stdout,
  `write_command` (:750) feeds `stdin=`, `parse_command` (:691) =
  `read_command` + `parse_key_val`.
- `start_command` (:505) returns a `grass.script.core.Popen` (subclass of
  `subprocess.Popen`, core.py:51) — use it with `pipes=gs.PIPE` for streaming
  chains. `pipe_command` (:622, stdout=PIPE) and `feed_command` (:648,
  stdin=PIPE) are the composable halves:

  ```python
  p1 = gs.pipe_command("r.out.xyz", input="elev", separator=" ")
  p2 = gs.feed_command("r.in.xyz", input="-", output="copy", stdin=p1.stdout)
  p2.wait()
  ```
- `exec_command` (:794) spawns without any error handling; `make_command`
  (:289) only builds the argv list (dry runs, logging).
- `make_command` kwargs: `flags="ge"` (string of flag letters, leading dash
  optional), `overwrite=`, `quiet=`, `superquiet=`, `verbose=` (emit
  `--o/--q/--qq/--v`), `errors=` (error handling policy for `handle_errors`
  :367). Keyword collision rule: an option kwarg whose name **ends with `_`**
  has that trailing underscore stripped before being passed as `opt=val`
  (core.py :348–351), i.e. map Python-reserved names like `lambda`/`import` to
  `lambda_=`/`import_=`. The old leading-`_` form (`_lambda=`) still works but
  emits a deprecation warning from the library itself.
- There is **no `gs.call_module`**: `call_module` lives in
  `grass.gunittest.gmodules` (gmodules.py:58, a thin `read_command` wrapper
  used by tests, plus `SimpleModule`). TODO verify older docs that claim
  `grass.script.call_module`.

## g.parser-driven scripts

A Python GRASS module carries the same directives as shell (see
[shell-script-modules.md](shell-script-modules.md)); `gs.parser()` (core.py:1059)
parses them and returns `(options_dict, flags_dict)`:

```python
#!/usr/bin/env python3
# %module
# % description: Demo module
# % keywords: demo
# %end
# %option G_OPT_R_MAP          <-- standardized option (general/g.parser/standard_option.c)
# %end
# %option
# % key: method
# % type: string
# % answer: mean
# % options: mean,median
# %end
# %flag
# % key: e
# % description: Extended stats
# %end

import grass.script as gs

def main():
    opts, flgs = gs.parser()
    gs.run_command("r.univar", map=opts["map"], flags=gs.handle_flags(flgs))

if __name__ == "__main__":
    main()
```

- Directive syntax understood by `general/g.parser/parse.c`: `module`, `flag`,
  `option` (optionally `option G_OPT_*`), `key`, `label`, `description`,
  `keyword`/`keywords`, `guisection`, `gisprompt`, `key_desc`, `rules`,
  `suppress_required`, `overwrite`, `multiple`, `type` (`integer|double|string`
  and friends), `end`. Use `# %` in Python (PEP 8); `#%` is the legacy form
  still accepted (`general/g.parser/g.parser.md`).
- `handle_flags` builds the flag string for child calls; the parser exports
  `GIS_OPT_*`/`GIS_FLAG_*` (and `GRASS_OVERWRITE`, `GRASS_VERBOSE` — see
  g.parser.md: do not test for `--o/--q/--v`, test those variables).
- The standard flags `--interface-description`, `--html-description`,
  `--rst-description`, `--md-description`, `--wps-process-description`,
  `--script`, `--help-text` and `--json` are answered by `G_parser` itself
  (lib/gis/parser.c:482–545) — never intercept `sys.argv` before `gs.parser()`.

## Region handling

- `gs.region(env=None)` -> dict of the current region (runs `g.region -gu`);
  `gs.region_env(...)` (core.py:1441) returns an env dict with `GRASS_REGION`
  set — per-call region override without touching WIND.
- `gs.use_temp_region()` / `gs.del_temp_region()` (core.py:1541/1554) snapshot
  the region for a scope of work; `del_temp_region` swallows
  `KeyError`/`CalledModuleError` when cleaning up.
- Context managers `MaskManager`, `RegionManager`, `RegionManagerEnv`
  (grass/script/raster.py:297/458/604) wrap `r.mask`/`g.region save=` with
  unique temp names (`append_uuid(append_node_pid("region"))`, raster.py:537).
- The `Region` **class** (attrs `.north`, `.rows`, resampling methods) is
  `grass.pygrass.gis.region.Region` (pygrass/gis/region.py:20), a ctypes view
  of `struct Cell_head` (include/grass/gis.h:445). There is **no
  `grass.script.Region`** in 8.6.0dev. TODO verify third-party docs referring
  to `gs.Region()`.
- `gs.core._check_lon_lat` does **not exist** in this tree (confirmed against
  the 568-symbol Python API index too); the real lat/long guard is
  `gs.locn_is_latlong()` (core.py:1379: `g.region -pu`, projection code `3`),
  plus internal `_compare_projection`/`_compare_units` (core.py:1166/1186).
  TODO verify the name in other branches.

## Messaging and errors

```python
gs.message("progress note")          # g.message
gs.debug("detail", debug=2)          # only when DEBUG>=2 gisenv var
gs.verbose(...); gs.info(...); gs.percent(i, n, s=3)
gs.warning(...); gs.error(...)
gs.fatal("unrecoverable")            # g.message -e then abort
```

- `gs.fatal` (core.py:937) calls `g.message -e`, then raises `ScriptError` if
  `gs.set_raise_on_error(True)` is active, else `sys.exit()`. That switch is
  what library code (and jupyter) uses to stay alive in persistent processes.
- `CalledModuleError` is `grass.exceptions.CalledModuleError`
  (core.py:38) with `.module`, `.code`, `.kwargs`, `.returncode`, `.errors` —
  e.g. `except gs.CalledModuleError as e: print(e.returncode)`.
  `gs.set_capture_stderr(True)` makes the raised error carry the module's
  stderr.

## Names and temporaries (`grass.script.utils`, core)

- `gs.tempname(length, lowercase=False)` (core.py:1139) — random legal GRASS
  name (leading letter); `gs.tempfile()`, `gs.tempdir()`.
- `gs.append_node_pid(name)` (utils.py:688) makes names collision-free across
  HPC nodes/processes; pair with `append_uuid` (as `MaskManager` does).
- `gs.parse_key_val(text, sep="=", vsep="\n", ...)`: utils.py:339 (overloaded
  with `type=`/`val_type=`). Learned footgun: `r.*` modules emit `key=value`
  with shell quoting only in newer output formats; prefer `format=json` where
  the module offers it (`r.univar format=json` verified in 8.6).

## Vector attribute access (`grass.script.vector`)

- `gs.vector_db(map)` -> {layer: {name, table, key, database, driver}};
  `gs.vector_layer_db(map, layer)` -> one layer's db info (vector.py:80).
- `gs.vector_columns(map, layer=None, getDict=True)` -> column types;
  `gs.vector_db_select(map, layer=1, where=..., ...)` -> `{"columns": [...],
  "values": [[...], ...]}` (vector.py:236). `gs.vector_info` / `vector_info_topo`
  / `vector_what` for geometry/topology/point query. A symbol named
  `gs.vector_vector`/`select` was not found — use `vector_db_select`. TODO
  verify.

## Colors

There is no `gs.write_colors` in 8.6.0dev. Real options:
- pipe rules through `r.colors`:
  `gs.write_command("r.colors", map="m", rules="-", stdin="0 white\n100 green")`;
- C/pycapsule-free C API: `Rast_write_colors`, `Rast__write_colors`,
  `Rast3d_write_colors`, `Vect_write_colors`
  (defs/raster.h:257/258, defs/raster3d.h:75, defs/vector.h:637);
- `gs.parse_color()` (core.py:1806) parses `"255:0:0"` style strings,
  `r.colors color=` accepts named colors from lib/gis (`named_colr.c`).
  TODO verify `gs.write_colors` in other branches.

## mapcalc

```python
gs.mapcalc("slope = abs(@elev@) ...")     # positional arg is `exp`
gs.mapcalc("$out = $a * $b", out="prod", a="band1", b="band2")  # string.Template
p = gs.mapcalc_start(...)                  # Popen: run several in parallel
gs.mapcalc3d(...)                          # grass.script.raster3d, -> r3.mapcalc
```

`gs.mapcalc` (raster.py:111) substitutes `$name` kwargs via `string.Template`
and feeds the expression with `write_command("r.mapcalc", file="-", stdin=e,
seed=seed, nprocs=nprocs)`; `seed` sets `rand()` seeding ("auto" -> None,
auto-seed). `nprocs=0` uses all cores; default stays 1 for API stability.
On `CalledModuleError` it funnels into `gs.fatal`.

## Environments, GISRC, session lookup

- A session is identified by the `GISRC` environment variable pointing at the
  runtime file (copy of `$HOME/.grass8/rc`; `lib/init/variables.md`) holding
  `GISDBASE`, `LOCATION_NAME`, `MAPSET`. `gs.gisenv()` =
  `read_command("g.gisenv", flags="n")` + `parse_key_val` (core.py:1357) —
  this is how any Python code finds the project; C does the same via lib/gis
  (`G_gisenv` semantics).
- Build extra sessions with `gs.create_environment(gisdbase, location, mapset)`
  (core.py:2383, returns a fresh env dict) and sanitize foreign ones with
  `gs.sanitize_mapset_environment(env)` (core.py:2370).
- Pass `env=` to **every** call when not using `os.environ`; never mutate
  `os.environ` to switch sessions inside one process.

## Parallel use

- Threads/procs are safe as long as each uses its own env dict. Two hard
  limits: one writer per mapset (WIND locking; `GIS_LOCK` gisenv var names the
  lock owner — `lib/init/lock.c`), and `gs.gisenv()`-dependent code must not
  race session switches.
- Pattern: one temp mapset per worker (`grass --tmp-mapset` or
  `gs.create_environment` + `gs.create_mapset`), worker-local temp names via
  `gs.tempname`/`append_node_pid`, merge with `g.copy`/`r.series`/`t.merge`.
- `r.mapcalc_start` + `nprocs=` on modern modules (e.g. `r.univar nprocs=`) is
  the cheaper parallelism.

## TGRASS from scripts

For simple registration/aggregation just run `t.register`, `t.rast.series` etc.
through this API. For programmatic STDS control (open/register/unregister,
temporal algebra) use `grass.temporal` — see
[python-temporal.md](python-temporal.md). Rule: call `tgis.init()` exactly once
per process before any `t.*` logic.
