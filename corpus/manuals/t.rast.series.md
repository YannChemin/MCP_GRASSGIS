<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.series*** - Performs different aggregation algorithms from r.series on all or a subset of raster maps in a space time raster dataset.

## KEYWORDS

[temporal](temporal.html), [aggregation](topic_aggregation.html), [series](keywords.html#series), [raster](keywords.html#raster), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rast.series**  

</div>

**t.rast.series --help**  

<div id="synopsis">

**t.rast.series** \[-**tn**\] **input**=*name* **method**=*string*\[,*string*,...\] \[**quantile**=*float*\[,*float*,...\]\] \[**order**=*string*\[,*string*,...\]\] \[**nprocs**=*integer*\] \[**memory**=*memory in MB*\] \[**where**=*sql_query*\] **output**=*name*\[,*name*,...\] \[**file_limit**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Do not assign the space time raster dataset start and end time to the output map

**-n**  
Propagate NULLs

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

**method**=*string\[,*string*,...\]* **\[required\]**  
Aggregate operation to be performed on the raster maps

Options: *average, count, median, mode, minimum, min_raster, maximum, max_raster, stddev, range, sum, variance, diversity, slope, offset, detcoeff, quart1, quart3, perc90, quantile, skewness, kurtosis*

Default: *average*

**quantile**=*float\[,*float*,...\]*  
Quantile to calculate for method=quantile

Options: *0.0-1.0*

**order**=*string\[,*string*,...\]*  
Sort the maps by category

Options: *id, name, creator, mapset, creation_time, modification_time, start_time, end_time, north, south, west, east, min, max*

Default: *start_time*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**output**=*name\[,*name*,...\]* **\[required\]**  
Name for output raster map(s)

**file_limit**=*integer*  
The maximum number of open files allowed for each r.series process

Default: *1000*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#performance" class="toc">Performance</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#estimate-the-average-temperature-for-the-whole-time-series" class="toc">Estimate the average temperature for the whole time series</a>
  - <a href="#estimate-the-average-temperature-for-a-subset-of-the-time-series" class="toc">Estimate the average temperature for a subset of the time series</a>
  - <a href="#climatology:-single-month-in-a-multi-annual-time-series" class="toc">Climatology: single month in a multi-annual time series</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The input of this module is a single space time raster dataset, the output is a single raster map layer. A subset of the input space time raster dataset can be selected using the **where** option. The sorting of the raster map layer can be set using the **order** option. Be aware that the order of the maps can significantly influence the result of the aggregation (e.g.: slope). By default the maps are ordered by **start_time**.

*t.rast.series* is a simple wrapper for the raster module **r.series**. It supports a subset of the aggregation methods of **r.series**.

## <span id="notes">NOTES</span>

To avoid problems with too many open files, by default, the maximum number of open files is set to 1000. If the number of input raster files exceeds this number, the **-z** flag will be invoked. Because this will slow down processing, the user can set a higher limit with the **file_limit** parameter. Note that **file_limit** limit should not exceed the user-specific limit on open files set by your operating system. See the [Wiki](https://grasswiki.osgeo.org/wiki/Large_raster_data_processing#Number_of_open_files_limitation) for more information.

## <span id="performance">Performance</span>

To enable parallel processing, the user can specify the number of threads to be used with the **nprocs** parameter (default 1). The **memory** parameter (default 300 MB) can also be provided to determine the size of the buffer in MB for computation. Both parameters are passed to [r.series](r.series.html). To take advantage of the parallelization, GRASS needs to be compiled with OpenMP enabled.

## <span id="examples">EXAMPLES</span>

### <span id="estimate-the-average-temperature-for-the-whole-time-series">Estimate the average temperature for the whole time series</span>

Here the entire stack of input maps is considered:

<div class="code">

    t.rast.series input=tempmean_monthly output=tempmean_average method=average

</div>

### <span id="estimate-the-average-temperature-for-a-subset-of-the-time-series">Estimate the average temperature for a subset of the time series</span>

Here the stack of input maps is limited to a certain period of time:

<div class="code">

    t.rast.series input=tempmean_daily output=tempmean_season method=average \
      where="start_time >= '2012-06' and start_time <= '2012-08'"

</div>

### <span id="climatology:-single-month-in-a-multi-annual-time-series">Climatology: single month in a multi-annual time series</span>

By considering only a single month in a multi-annual time series the so-called climatology can be computed. Estimate average temperature for all January maps in the time series:

<div class="code">

    t.rast.series input=tempmean_monthly \
        method=average output=tempmean_january \
        where="strftime('%m', start_time)='01'"

    # equivalently, we can use
    t.rast.series input=tempmean_monthly \
        output=tempmean_january method=average \
        where="start_time = datetime(start_time, 'start of year', '0 month')"

    # if we want also February and March averages

    t.rast.series input=tempmean_monthly \
        output=tempmean_february method=average \
        where="start_time = datetime(start_time, 'start of year', '1 month')"

    t.rast.series input=tempmean_monthly \
        output=tempmean_march method=average \
        where="start_time = datetime(start_time, 'start of year', '2 month')"

</div>

Generalizing a bit, we can estimate monthly climatologies for all months by means of different methods

<div class="code">

    for i in `seq -w 1 12` ; do
      for m in average stddev minimum maximum ; do
        t.rast.series input=tempmean_monthly method=${m} output=tempmean_${m}_${i} \
        where="strftime('%m', start_time)='${i}'"
      done
    done

</div>

## <span id="see-also">SEE ALSO</span>

*[r.series](r.series.html), [t.create](t.create.html), [t.info](t.info.html)*

[Temporal data processing Wiki](https://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.rast.series source code](https://github.com/OSGeo/grass/tree/main/temporal/t.rast.series) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.rast.series))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
