<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.climatologies*** - Calculates climatologies from a space time raster dataset of absolute temporal type

## KEYWORDS

[temporal](temporal.html), [raster](topic_raster.html), [aggregation](keywords.html#aggregation), [series](keywords.html#series), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rast.climatologies**  

</div>

**t.rast.climatologies --help**  

<div id="synopsis">

**t.rast.climatologies** \[-**s**\] **input**=*name* \[**output**=*name*\] **basename**=*string* **method**=*string*\[,*string*,...\] \[**quantile**=*float*\[,*float*,...\]\] **granularity**=*string* \[**where**=*sql_query*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Do not create a space time raster dataset as output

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

**input**=*name* **\[required\]**  
Name of the input space time raster dataset

**output**=*name*  
Name of the output space time raster dataset

**basename**=*string* **\[required\]**  
Basename of the newly generated output maps

Either a numerical suffix or the start time (s-flag) separated by an underscore will be attached to create a unique identifier

**method**=*string\[,*string*,...\]* **\[required\]**  
Aggregate operation to be performed on the raster maps

Options: *average, count, median, mode, minimum, min_raster, maximum, max_raster, stddev, range, sum, variance, diversity, slope, offset, detcoeff, quart1, quart3, perc90, quantile, skewness, kurtosis*

Default: *average*

**quantile**=*float\[,*float*,...\]*  
Quantile to calculate for method=quantile

Options: *0.0-1.0*

**granularity**=*string* **\[required\]**  
Aggregate by day or month

Options: *day, 15 days, month*

Default: *day*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**nprocs**=*integer*  
Number of processes to run in parallel

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#daily-climatologies" class="toc">Daily climatologies</a>
  - <a href="#15-days-climatologies" class="toc">15 days climatologies</a>
  - <a href="#monthly-climatologies" class="toc">Monthly climatologies</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**t.rast.climatologies** is a module to calculate climatologies, i.e., long term stats, for single days or months in a time series. If the *s* flag is used, the module outputs a new space time raster dataset of relative temporal type with the aggregated maps.

## <span id="example">EXAMPLE</span>

### <span id="daily-climatologies">Daily climatologies</span>

Starting from a space time raster dataset of daily granularity (or granularity lower than one day), the module will create a new space time raster dataset of relative temporal type containing the long term average for each day along years.

<div class="code">

            t.rast.climatologies input=myinput output=dailyoutput
        

</div>

### <span id="15-days-climatologies">15 days climatologies</span>

Starting from a space time raster dataset of daily granularity (or granularity lower than one day), the module will create a new space time raster dataset of relative temporal type containing the long term average every 15 days starting from 1st January.

<div class="code">

            t.rast.climatologies input=myinput output=dailyoutput granularity="15 days"
        

</div>

### <span id="monthly-climatologies">Monthly climatologies</span>

Starting from a space time raster dataset of monthly granularity (or lower than one month), the module will create two new space time raster datasets containing the long term minimum and maximum for each month along years.

<div class="code">

            t.rast.climatologies input=myinput granularity=month method=min,max output=monthlyoutputmin,monthlyoutputmax
        

</div>

## <span id="see-also">SEE ALSO</span>

[r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html), [t.rast.series](https://grass.osgeo.org/grass-stable/manuals/t.rast.series.html)

## <span id="author">AUTHOR</span>

Luca Delucchi, *Fondazione Edmund Mach*

## SOURCE CODE

Available at: [t.rast.climatologies source code](https://github.com/OSGeo/grass-addons/tree/src/temporal/t.rast.climatologies) ([history](https://github.com/OSGeo/grass-addons/commits/src/temporal/t.rast.climatologies))

Latest change: Monday Jul 20 07:38:42 2026 in commit: 2475d996c2209936498f3c2ab58fe5a37d5ff67f

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
