# Batch and automation: --exec, --tmp-project/--tmp-mapset, cron, nprocs

Unattended GRASS runs that fail loudly, scale across cores, and never corrupt a
work mapset. Covers the `grass --exec` family (verified from `grass --help` on
8.6.0dev), the legacy `GRASS_BATCH_JOB`, cron integration, and where `nprocs=`
actually pays off.

## The one-liner form: grass --exec

```bash
# In an existing project/mapset (project == classic "location"):
grass --exec r.info -s map=elevation

# Scratch project, no CRS (pure plane): computations and tests, auto-deleted
grass --tmp-project XY --exec r.mapcalc "x = col()"

# From a geodata file: create the project to match a dataset's CRS, then run
grass --tmp-project /data/dem.tif --exec r.import input=/data/dem.tif output=dem

# Temporary mapset inside a REAL project: full data access, disposable outputs
grass --tmp-mapset /grassdata/copernicus_utm32n/ --exec \
      r.univar map=ndvi@s2_2026 zones=basins@PERMANENT format=json output=stats.json

# EPSG shorthand for a throwaway projected project
grass --tmp-project EPSG:4326 --exec g.proj -p
```

`--tmp-project` (alias of deprecated `--tmp-location`) creates and deletes a
project; `--tmp-mapset` a mapset within an existing project (GISDBASE/PROJECT/
trailing slash form). `--timeout SECONDS` makes a session *wait* for a mapset lock
instead of erroring — the right behaviour under schedulers.

Scripts exit non-zero when a module fails → set `set -euo pipefail` in wrappers and
let CI catch it.

## Batch form and the legacy switch

```bash
# Supported one-shot form (from grass --help):
grass /grassdata/myproj/working --exec python3 pipeline.py --args config.yml

# LEGACY: GRASS_BATCH_JOB=job.sh grass --text <mapset>
# Runs job.sh inside the session; deprecated in favour of --exec, environment
# variable handling is subtler (it survives into child processes). Keep only for
# old cron lines you inherit; use --exec for anything new.
```

Headless GUI-free operation is the default with `--exec` and `--text`; no X11 needed
for `d.mon`-less pipelines.

## Cron: patterns that don't burn you

```cron
# Daily 01:30 composite + stats; LC_ALL fixed; lock-aware; logs on failure
30 1 * * *  LC_ALL=C.UTF-8 GRASS_BATCH_JOB=  /usr/local/bin/grass --timeout 600 \
            --tmp-mapset /grassdata/copernicus_utm32n/ --exec \
            /home/yann/bin/daily_ndvi.sh >> /var/log/grass/ndvi.log 2>&1
```

Checklist inside `daily_ndvi.sh`: `set -euo pipefail`; absolute paths for data;
explicit `g.region` at the top; `--overwrite` on purpose-recomputed maps only;
credentials via files with `chmod 600` (e.g. `i.sentinel.download settings=`).
Cron has no dbus/keyring — anything needing interactive auth must use token files.

## Where nprocs= helps (verified in --help of these builds)

```bash
r.slope.aspect  elevation=dem slope=slope pcurvature=pc nprocs=8
r.resamp.stats  input=fine output=coarse method=average nprocs=8
r.resamp.filter input=dem output=dem_s filter=gauss radius=2 nprocs=8
r.patch         input=a,b,c output=abc nprocs=4
r.series        file=long_list.txt output=med method=median nprocs=8
r.univar        map=ndvi zones=basins format=csv nprocs=8
t.rast.univar   input=ndvi_2026 output=stats.csv nprocs=8
r.mapcalc       expression="ndvi = float(nir-red)/(nir+red)" nprocs=8
r.param.scale   input=dem output=feature method=feature nprocs=8
r.geomorphon    elevation=dem search=30 nprocs=8
r.sun           -m elevation=dem beam_rad=b diff_rad=d day=172 nprocs=8 npartitions=4
```

Temporal layer parallelism is separate and process-based:
`t.rast.mapcalc nprocs=`, `t.rast.series nprocs=`, `t.rast.extract nprocs=`,
`t.rast.algebra nprocs=` (number of *r.mapcalc children*, capped by your mapset
concurrency like any other processes). Older module families using `memory=`
(`r.in.*`, `i.segment`) are single-threaded — parallelize at the tile level with
`r.mapcalc.tiled` (verified present here) or multiple `--exec` workers.

Local extras worth automating: `r.watershed.opencl` (GPU watershed),
`t.rast.univar.openmp` (in `~/dev`), the `i.sentinel` download chain.

## Pitfalls

- **Mapset locking**: two cron lines targeting the same mapset (even different
  users' mapsets? no — same mapset) serialize or fail with "GIS_LOCK" errors;
  use `--timeout` or stampede-protect with `flock /var/lock/grass_ndvi.lock ...`.
- **`--tmp-mapset` cleanup deletes everything written there**, including that
  "temporary" 40 GB intermediate you intended to reuse. Persist with `r.out.gdal`
  or `g.copy` into a real mapset before the process exits.
- **Environment inheritance**: `GRASS_REGION`/`WIND_OVERRIDE` exported in `.bashrc`
  poison cron runs of other pipelines. Set regions in scripts, not profiles.
- **`--exec` swallows nothing**: output goes to stdout/stderr as usual; the wrapper's
  job is to capture both and non-zero-exit-propagate. GRASS_BATCH_JOB, by contrast,
  leaves less trace in exit codes.
- **Parallel writes into one mapset from several `--tmp-mapset` processes in the
  same project** are fine because each has its own mapset; parallel `--exec` calls
  sharing one named mapset are not. This distinction is the whole game.
- **Quantized schedules + i.sentinel.download**: CDSE archive/LTA re-fetching can
  take hours and change availability between `-l` and the download call; make the
  job idempotent (`-s` skips already-downloaded scenes) and retry on the next cron
  slot rather than blocking.

## Sources

- https://grasswiki.osgeo.org/wiki/GRASS_Python_Scripting_Library (session/env handling)
- https://grass.osgeo.org/learn/tutorials/content/tutorials/parallelization/SIMWE_parallelization.html
- https://grasswiki.osgeo.org/wiki/GRASS_GIS_Performance
- https://grass.osgeo.org/learn/tutorials/content/tutorials/external/spatial_ecology_geocomp.html (HPC course patterns)
- /usr/local/grass86/docs/html/grass.html (grass(1) usage incl. --exec/--tmp-*),
  /usr/local/grass86/docs/html/variables.html (GIS_LOCK, GRASS_REGION, WIND_OVERRIDE)
- Local: `r.mapcalc.tiled`, `r.watershed.opencl` verified present in this install.
