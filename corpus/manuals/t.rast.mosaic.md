<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.mosaic*** - Removes clouds, try to fill raster gaps using r.series and r.series.lwr and aggregates temporally the maps of a space time raster dataset by a user defined granularity using t.rast.aggregate.

## KEYWORDS

[temporal](temporal.html), [aggregation](topic_aggregation.html), [series](keywords.html#series), [filtering](keywords.html#filtering), [raster](keywords.html#raster), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rast.mosaic**  

</div>

**t.rast.mosaic --help**  

<div id="synopsis">

**t.rast.mosaic** \[-**q**\] **input**=*string* **output**=*name* \[**clouds**=*string*\] \[**cloudbuffer**=*float*\] \[**shadows**=*string*\] \[**shadowbuffer**=*float*\] **method**=*string* **granularity**=*string* \[**max**=*integer*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-q**  
Use the first quartile additional to the median by patching

**--overwrite**  
Allow output files to overwrite existing files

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

**input**=*string* **\[required\]**  
Name of the input space time raster dataset with e.g. Sentinel-2 scenes of one band

**output**=*name* **\[required\]**  
Name of the output space time raster dataset

**clouds**=*string*  
Name of the input space time raster dataset with clouds

**cloudbuffer**=*float*  
Radius of cloud buffer in raster cells (it is every time negativ)

Default: *1.01*

**shadows**=*string*  
Name of the input space time raster dataset with shadows

**shadowbuffer**=*float*  
Radius of shadow buffer in raster cells (it is every time negativ)

Default: *1.01*

**method**=*string* **\[required\]**  
Aggregate operation to be performed on the raster maps

Options: *average, count, median, mode, minimum, min_raster, maximum, max_raster, stddev, range, sum, variance, diversity, slope, offset, detcoeff, quart1, quart3, perc90, quantile, skewness, kurtosis*

Default: *median*

**granularity**=*string* **\[required\]**  
Aggregation granularity, format absolute time "x years, x months, x weeks, x days, x hours, x minutes, x seconds" or an integer value for relative time

Default: *1 months*

**max**=*integer*  
Number of the maximum value for raster maps

Default: *10000*

**nprocs**=*integer*  
Number of parallel processes to run

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.rast.mosaic* is a GRASS GIS addon Python script to remove clouds and aims at filling raster gaps using *r.series* and *r.series.lwr* (local weighted regression) and aggregates temporally the maps of a space time raster dataset by a user defined granularity using *t.rast.aggregate*.

Various steps of *t.rast.mosaic* can be run in parallel with the **nprocs** option. With this option set to `> 1`, different time steps and scenes are executed in parallel where possible.

## <span id="example">EXAMPLE</span>

<div class="code">

    t.rast.mosaic input=s2_B02_10m output=B02_mosaic clouds=s2clouds cloudbuffer=10 \
      granularity='1 months' method=median nprocs=4

</div>

## <span id="see-also">SEE ALSO</span>

This module needs several [requirements](https://github.com/mundialis/t.rast.mosaic/blob/main/requirements.sh) to be installed.

*[r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html), [r.series.lwr](r.series.lwr.html) (addon), [r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html), [t.rast.aggregate](https://grass.osgeo.org/grass-stable/manuals/t.rast.aggregate.html), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## <span id="authors">AUTHORS</span>

Anika Weinmann and Markus Metz, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [t.rast.mosaic source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/t.rast.mosaic) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/t.rast.mosaic))

Latest change: Monday Sep 14 14:37:18 2026 in commit: e957f969b797b2f2f788858d8a87a0b0c70fee1d

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
