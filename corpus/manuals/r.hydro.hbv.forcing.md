<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.hydro.hbv.forcing*** - Reduces a climate STRDS (ERA5/ERA5-Land, MODIS, or any other daily raster time series) to a per-basin daily long-format (station_id,date,value) DB table for r.hydro.hbv's \*\_table= options.

## KEYWORDS

[temporal](temporal.html), [hydrology](topic_hydrology.html), [HBV](keywords.html#HBV)

## SYNOPSIS

<div id="name">

**r.hydro.hbv.forcing**  

</div>

**r.hydro.hbv.forcing --help**  

<div id="synopsis">

**r.hydro.hbv.forcing** **strds**=*name* **basins**=*name* **basins_vector**=*name* \[**basin_id_column**=*name*\] **output_table**=*name* \[**nprocs**=*integer*\] \[**engine**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**strds**=*name* **\[required\]**  
Daily raster time series (precipitation, temperature, ...)

**basins**=*name* **\[required\]**  
Delineated basins raster (r.hydro.hbv.basins' basins= output)

**basins_vector**=*name* **\[required\]**  
Name of input vector map

Delineated basins vector, for the basin_id attribute (r.hydro.hbv.basins' basins_vector= output)

**basin_id_column**=*name*  
Column in basins_vector holding the basin identifier

Default: *basin_id*

**output_table**=*name* **\[required\]**  
Name for the output long-format (station_id,date,value) DB table

**nprocs**=*integer*  
Number of parallel workers/threads for the zonal-stats pass (default: all available CPU cores) -- see engine= for which module actually uses this

**engine**=*string*  
Which module computes the zonal stats. 'auto' uses t.rast.univar.openmp (one process, nprocs OpenMP threads per map -- much faster for STRDS with many maps over a large raster, since it avoids spawning a fresh r.univar subprocess per map) when installed, else falls back to t.rast.univar (a multiprocessing.Pool of nprocs r.univar subprocesses)

Options: *auto, t.rast.univar, t.rast.univar.openmp*

Default: *auto*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.hydro.hbv.forcing* turns a daily raster time series (a space-time raster dataset, STRDS -- e.g. an ERA5-Land precipitation or temperature series already imported with *t.rast.import*, or any other daily raster series registered into a STRDS) into the long-format (`station_id`, `date`, `value`) DB table that [r.hydro.hbv](r.hydro.hbv.html)'s `precipitation_table=`/`temperature_table=`/etc. options expect, via one *t.rast.univar* zonal-mean call against a [r.hydro.hbv.basins](r.hydro.hbv.basins.html)-delineated basins raster.

**basins** is the delineated basins raster (*r.hydro.hbv.basins*' `basins=` output); **basins_vector** is its vectorized counterpart (`basins_vector=` output), used only to look up each basin's **basin_id_column** value (default `basin_id`) so the output table's `station_id` matches what *r.hydro.hbv* (or *r.hydro.hbv.basins* itself) already uses.

**engine** selects which module actually computes the zonal stats. `auto` (the default) uses [t.rast.univar.openmp](t.rast.univar.openmp.html) when it is installed and falls back to the standard *t.rast.univar* otherwise; either can also be forced explicitly. The two differ in where their parallelism goes: *t.rast.univar* runs a `multiprocessing.Pool` of **nprocs** worker processes, each spawning a fresh *r.univar* subprocess per map, so its overhead is dominated by per-map process startup on a long STRDS; *t.rast.univar.openmp* runs one process for the whole STRDS and splits each map's rows across **nprocs** OpenMP threads instead, which wins clearly once the STRDS has many maps over a large raster (the common case here: a full ERA5(-Land) daily series over a whole river basin) -- confirmed in practice on this project's 730-day, 47-zone whole-Jamuna-corridor extraction.

## <span id="example">EXAMPLE</span>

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

## <span id="see-also">SEE ALSO</span>

*[r.hydro.hbv](r.hydro.hbv.html), [r.hydro.hbv.basins](r.hydro.hbv.basins.html), [t.rast.univar](t.rast.univar.html), [t.rast.univar.openmp](t.rast.univar.openmp.html), [t.rast.import](t.rast.import.html), [t.create](t.create.html), [t.register](t.register.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [r.hydro.hbv.forcing source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.hydro.hbv.forcing) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.hydro.hbv.forcing))

Latest change: Sunday Aug 23 10:14:06 2026 in commit: 0621a090b43ccd353e6addfa83788f8df94fffb7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
