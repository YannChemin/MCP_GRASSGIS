# r.hydro.hbv.forcing

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.hydro.hbv.forcing`
> **Language**: make, python. Entry point: `r.hydro.hbv.forcing.py`.
> **Status**: local source; not necessarily published online.

Reduces a climate STRDS (ERA5/ERA5-Land, MODIS, or any other daily raster time series) to a per-basin daily long-format (station_id,date,value) DB table for r.hydro.hbv's *_table= options.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| strds |  |  |  |  | Daily raster time series (precipitation, temperature, ...) |
| basins |  |  |  |  | Delineated basins raster (r.hydro.hbv.basins' basins= output) |
| basins_vector |  |  |  |  | Delineated basins vector, for the basin_id attribute (r.hydro.hbv.basins' basins_vector= output) |
| basin_id_column |  |  |  | basin_id | Column in basins_vector holding the basin identifier |
| name | string | yes |  |  | Name for the output long-format (station_id,date,value) DB table |
| nprocs | integer | no |  |  | Number of parallel workers/threads for the zonal-stats pass (default: all available CPU cores) -- see engine= for which module actually uses this |
| engine | string | no |  | auto | Which module computes the zonal stats. 'auto' uses t.rast.univar.openmp (one process, nprocs OpenMP threads per map -- much faster for STRDS with many maps over a large raster, since it avoids spawning a fresh r.univar subprocess per map) when installed, else falls back to t.rast.univar (a multiprocessing.Pool of nprocs r.univar subprocesses) |

## Source map

- `r.hydro.hbv.forcing.py`: `cleanup@77`, `basin_id_map@82`, `pick_engine@96`, `main@110`

## Documentation found in the project

<!-- source: r.hydro.hbv.forcing.html -->

## DESCRIPTION

*r.hydro.hbv.forcing* turns a daily raster time series (a space-time raster dataset, STRDS -- e.g. an ERA5-Land precipitation or temperature series already imported with *t.rast.import*, or any other daily raster series registered into a STRDS) into the long-format (`station_id`, `date`, `value`) DB table that [r.hydro.hbv](r.hydro.hbv.html)'s `precipitation_table=`/`temperature_table=`/etc. options expect, via one *t.rast.univar* zonal-mean call against a [r.hydro.hbv.basins](r.hydro.hbv.basins.html)-delineated basins raster.

**basins** is the delineated basins raster (*r.hydro.hbv.basins*' `basins=` output); **basins_vector** is its vectorized counterpart (`basins_vector=` output), used only to look up each basin's **basin_id_column** value (default `basin_id`) so the output table's `station_id` matches what *r.hydro.hbv* (or *r.hydro.hbv.basins* itself) already uses.

**engine** selects which module actually computes the zonal stats. `auto` (the default) uses [t.rast.univar.openmp](t.rast.univar.openmp.html) when it is installed and falls back to the standard *t.rast.univar* otherwise; either can also be forced explicitly. The two differ in where their parallelism goes: *t.rast.univar* runs a `multiprocessing.Pool` of **nprocs** worker processes, each spawning a fresh *r.univar* subprocess per map, so its overhead is dominated by per-map process startup on a long STRDS; *t.rast.univar.openmp* runs one process for the whole STRDS and splits each map's rows across **nprocs** OpenMP threads instead, which wins clearly once the STRDS has many maps over a large raster (the common case here: a full ERA5(-Land) daily series over a whole river basin) -- confirmed in practice on this project's 730-day, 47-zone whole-Jamuna-corridor extraction.

## EXAMPLE

<div class="code">

    # basins already delineated by r.hydro.hbv.basins as basins/basins_v
    t.create output=era5_precip type=strds temporaltype=absolute \
      title="ERA5-Land precipitation" description="..."
    t.register input=era5_precip maps=`g.list type=raster pattern="era5_precip_*" separator=,` \
      start="2001-01-01" increment="1 days"

    r.hydro.hbv.forcing strds=era5_precip basins=basins basins_vector=basins_v \
      output_table=era5_precip_table

    r.hydro.hbv dataset=custom precipitation_table=era5_precip_table \
      temperature=temp.csv evapotranspiration=evap.csv eta_observed=etobs.csv \
      discharge_observed=dischargeobs.csv basins_vector=basins_v \
      n_calib_steps=1000 n_years=3 warmup=100 n_realizations=1000 \
      output=/tmp/hbv_era5

</div>

## SEE ALSO

*[r.hydro.hbv](r.hydro.hbv.html), [r.hydro.hbv.basins](r.hydro.hbv.basins.html), [t.rast.univar](t.rast.univar.html), [t.rast.univar.openmp](t.rast.univar.openmp.html), [t.rast.import](t.rast.import.html), [t.create](t.create.html), [t.register](t.register.html)*

## AUTHOR

Yann Chemin

<!-- source: r.hydro.hbv.forcing.md -->

# r.hydro.hbv.forcing

## NAME

**r.hydro.hbv.forcing** - Reduces a gridded climate space-time raster
dataset (ERA5/ERA5-Land, MODIS, or any other daily raster time series)
to a per-basin daily long-format DB table for
*[r.hydro.hbv](r.hydro.hbv.md)*'s `*_table=` options.

## SYNOPSIS

**r.hydro.hbv.forcing**\
**r.hydro.hbv.forcing --help**\
**r.hydro.hbv.forcing** **strds**=*name* **basins**=*name*
**basins_vector**=*name* [**basin_id_column**=*name*]
**output_table**=*name*

## DESCRIPTION

*r.hydro.hbv.forcing* turns a daily raster time series (a space-time
raster dataset, STRDS -- e.g. an ERA5-Land precipitation or temperature
series already imported with *t.rast.import*, or any other daily
raster series registered into a STRDS) into the long-format
(`station_id`, `date`, `value`) DB table that
*[r.hydro.hbv](r.hydro.hbv.md)*'s `precipitation_table=`/
`temperature_table=`/etc. options expect, via one *t.rast.univar*
zonal-mean call against a *[r.hydro.hbv.basins](r.hydro.hbv.basins.md)*-
delineated basins raster.

**basins** is the delineated basins raster (`r.hydro.hbv.basins`'
`basins=` output); **basins_vector** is its vectorized counterpart
(`basins_vector=` output), used only to look up each basin's
**basin_id_column** value (default `basin_id`) so the output table's
`station_id` matches what `r.hydro.hbv` (or `r.hydro.hbv.basins`
itself) already uses.

**engine** selects which module actually computes the zonal stats.
`auto` (the default) uses
*[t.rast.univar.openmp](t.rast.univar.openmp.md)* when it is installed
and falls back to the standard *t.rast.univar* otherwise; either can
also be forced explicitly. The two differ in where their parallelism
goes: *t.rast.univar* runs a `multiprocessing.Pool` of **nprocs**
worker processes, each spawning a fresh *r.univar* subprocess per map,
so its overhead is dominated by per-map process startup on a long
STRDS; *t.rast.univar.openmp* runs one process for the whole STRDS and
splits each map's rows across **nprocs** OpenMP threads instead, which
wins clearly once the STRDS has many maps over a large raster (the
common case here: a full ERA5(-Land) daily series over a whole river
basin) -- confirmed in practice on this project's 730-day, 47-zone
whole-Jamuna-corridor extraction.

## EXAMPLE

```sh
# basins already delineated by r.hydro.hbv.basins as basins/basins_v
t.create output=era5_precip type=strds temporaltype=absolute \
  title="ERA5-Land precipitation" description="..."
t.register input=era5_precip maps=`g.list type=raster pattern="era5_precip_*" separator=,` \
  start="2001-01-01" increment="1 days"

r.hydro.hbv.forcing strds=era5_precip basins=basins basins_vector=basins_v \
  output_table=era5_precip_table

r.hydro.hbv dataset=custom precipitation_table=era5_precip_table \
  temperature=temp.csv evapotranspiration=evap.csv eta_observed=etobs.csv \
  discharge_observed=dischargeobs.csv basins_vector=basins_v \
  n_calib_steps=1000 n_years=3 warmup=100 n_realizations=1000 \
  output=/tmp/hbv_era5
```

## SEE ALSO

*[r.hydro.hbv](r.hydro.hbv.md)*, *[r.hydro.hbv.basins](r.hydro.hbv.basins.md)*,
*[t.rast.univar](t.rast.univar.md)*,
*[t.rast.univar.openmp](t.rast.univar.openmp.md)*,
*[t.rast.import](t.rast.import.md)*,
*[t.create](t.create.md)*, *[t.register](t.register.md)*

## AUTHOR

Yann Chemin

