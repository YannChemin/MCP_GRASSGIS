# Time series (TGRASS): t.create → t.register → t.rast.* and gap handling

Space-time raster datasets (STRDS) end to end: registration (absolute vs relative
time), aggregation/algebra, extraction, per-map statistics, gap filling — plus the
rename landmine (`t.animate` does not exist; it is `g.gui.animation`). Signatures
verified on GRASS 8.6.0dev, including `t.rast.gapfill` which is present here.

## Create and register

```bash
t.create output=ndvi_2026 type=strds temporaltype=absolute semantictype=mean \
         title="NDVI 2026 Córdoba" description="16-day NDVI, S2-based"

# Option A: register_output file from i.sentinel.import (map|start|end)
t.register input=ndvi_2026 file=s2_timeseries.txt separator=pipe

# Option B: explicit map list + start + increment -> point instances
t.register input=ndvi_2026 maps=ndvi.001,ndvi.002,ndvi.003 \
           start="2026-01-01" increment="16 days"

# Option C: intervals (-i) from a start and a per-map increment
t.register -i input=lc_series maps="$(g.list type=raster pattern='lc_*' separator=comma)" \
           start="2015-01-01" increment="1 year"
```

`t.create` in 8.x **requires** `semantictype=`, `title=`, `description=` (verified:
no defaults) — encode what the series means (min/max/sum/mean) there; downstream
aggregation semantics trust it.

Absolute vs relative time: `absolute` = calendar timestamps (typical EO);
`relative` = integer time with `unit=years|months|days|hours|minutes|seconds` and
semantically "time since reference" — pick `relative` for e.g. growth experiments
with non-calendar time; never mix types inside one STRDS.

## Inspect and select

```bash
t.info input=ndvi_2026
t.info input=ndvi_2026 -h                          # history in shell style
t.list type=strds where="start_time > '2026-01-01'" order=start_time
t.rast.list input=ndvi_2026 columns=id,start_time,end_time,mean separator=comma \
            where="month(start_time) IN (6,7,8)" output=summer_maps.csv

# Subset by time into a new STRDS (expression= applies per-map mapcalc)
t.rast.extract input=ndvi_2026 output=ndvi_summer basename=ndvi_sum \
               where="start_time >= '2026-06-01' AND end_time <= '2026-09-01'" \
               expression="if(ndvi_summer > 0.2, ndvi_summer, null())"
```

`t.vect.extract` is the vector analogue (subset of an STVDS with optional per-map
`v.extract`-style options).

## Aggregation and algebra

```bash
# full-series aggregates -> one map per method (r.series under the hood)
t.rast.series input=ndvi_2026 output=ndvi_max,ndvi_mean method=maximum,average

# per-granularity aggregates (monthly composites from 16-day inputs)
t.rast.aggregate input=ndvi_2026 output=ndvi_monthly basename=ndvi_mo \
                 granularity="1 month" method=maximum

# per-map mapcalc across several STRDS (temporal sampling via method=)
t.rast.mapcalc inputs=ndvi_2026,evi_2026 expression="ratio = ndvi / (evi + 0.001)" \
               output=ndvi_evi_ratio basename=ratio method=equal nprocs=4

# full temporal algebra: anomalies against a climatology, dry-run first
t.rast.algebra -d expression="R = ndvi_2026 {+,equal} ndvi_clim - ndvi_clim_mean" \
               basename=anom suffix=gran
t.rast.algebra   expression="anom = ndvi_2026 - ndvi_clim_mean" basename=anom suffix=gran
```

`method=` in `t.rast.mapcalc` (`start,during,overlap,contain,equal,follows,precedes`)
is the temporal topology join — `equal` only touches maps with identical extents,
which silently skips everything when granularities differ; use `during`/`overlap`
deliberately for composites.

## Per-map statistics and querying

```bash
t.rast.univar input=ndvi_2026 output=ndvi_stats.csv separator=comma format=csv \
              percentile=5,95 -e nprocs=4
t.rast.univar input=ndvi_2026 zones=basins output=ndvi_zone_stats.csv separator=comma
t.vect.univar input=fire_stvds column=area_ha output=fire_stats.csv
```

## Gap filling

There is no hope of "one true module"; pick by gap size. `t.rast.gapfill` exists in
this install (verified) and interpolates missing maps in the registration:

```bash
# short gaps (one or two missing composites): linear interpolation between neighbours
t.rast.gapfill input=ndvi_2026 basename=ndvi_gap suffix=gran

# long cloud gaps: aggregate/patch approach — fill from a coarser temporal composite
t.rast.series input=ndvi_2026 where="start_time >= '2026-06-01' AND start_time < '2026-09-01'" \
              output=ndvi_jja_med method=median
r.patch input=ndvi.2026_0615,ndvi_jja_med output=ndvi.2026_0615_filled
# curve smoothing alternatives: r.hants / r.series.lwr addons; see the official
# "Time series gap filling" tutorial for the method taxonomy.
```

Also note `t.rast.list -u`/univar `-r` semantics when maps have *different regions*
inside one STRDS (allowed!) — most failure reports trace back to that.

## Pitfalls

- **`t.animate` does not exist** (verified: module not found). GUI animation is
  `g.gui.animation strds=...`; time-series plotting is `g.gui.tplot`.
- **Registered maps must live in an accessible mapset and not be renamed/deleted**
  behind the STRDS's back — `g.remove` does not update the temporal database;
  use `t.remove -d`. Renamed maps = NULL-valued ghost rows in `t.rast.univar`.
- **Instant vs interval semantics**: maps registered with only `start=` are
  instants; `{during}`/`{contains}` topology then behaves unexpectedly.
  `t.register -i` builds intervals when your analysis language needs them.
- **Granularity compute**: `t.rast.aggregate granularity="1 month"` on a series with
  observational holes aligns to calendar months but only aggregates what exists —
  month means from 1 of 3 observations are labelled `mean` anyway. Check counts
  (`method=count`) alongside means.
- **Temporal algebra syntax** (`{+,equal}`, `#` map references, `l`/`r` topology
  modifiers) is its own language: always `t.rast.algebra -d` dry-run first and read
  the generated `r.mapcalc` calls before spending an hour of CPU.
- **Output naming**: `basename=` + `suffix=gran|time|num` control map naming;
  `suffix=num` defaulting to `%05` renumbers — two runs with the same basename
  overlap names (`--overwrite` then destroys the earlier result silently).

## Sources

- https://grasswiki.osgeo.org/wiki/Category:Temporal
- https://grasswiki.osgeo.org/wiki/Temporal_data_processing
- https://grass.osgeo.org/learn/tutorials/content/tutorials/time_series/time_series_management_and_visualization.html
- https://grass.osgeo.org/learn/tutorials/content/tutorials/time_series/time_series_gap_filling.html
- https://grass.osgeo.org/learn/tutorials/content/tutorials/time_series/time_series_algebra.html
- https://grass.osgeo.org/learn/tutorials/content/tutorials/time_series/time_series_aggregations.html
- https://grass.osgeo.org/learn/tutorials/content/tutorials/time_series/time_series_accumulations.html
- /usr/local/grass86/docs/html/t.create.html, t.register.html, t.rast.series.html, t.rast.mapcalc.html, t.rast.algebra.html, t.rast.gapfill.html, t.vect.extract.html, g.gui.animation.html
