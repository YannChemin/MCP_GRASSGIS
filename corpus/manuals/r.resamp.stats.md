<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.resamp.stats*** - Resamples raster map layers to a coarser grid using aggregation.

## KEYWORDS

[raster](raster.html), [resample](topic_resample.html), [univariate statistics](keywords.html#univariate%20statistics), [aggregation](keywords.html#aggregation), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**r.resamp.stats**  

</div>

**r.resamp.stats --help**  

<div id="synopsis">

**r.resamp.stats** \[-**nw**\] **input**=*name* **output**=*name* \[**method**=*string*\] \[**quantile**=*float*\] \[**nprocs**=*integer*\] \[**memory**=*memory in MB*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Propagate NULLs

**-w**  
Weight according to area (slower)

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**method**=*string*  
Aggregation method

Options: *average, median, mode, minimum, maximum, range, quart1, quart3, perc90, sum, variance, stddev, quantile, count, diversity*

Default: *average*

**quantile**=*float*  
Quantile to calculate for method=quantile

Options: *0.0-1.0*

Default: *0.5*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#performance" class="toc">PERFORMANCE</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.resamp.stats* fills a grid cell (raster) matrix with aggregated values generated from a set of input layer data points.

Without the *-w* switch, the aggregate is computed over all of the input cells whose centers lie within the output cell.

With the *-w* switch, the aggregate uses the values from all input cells which intersect the output cell, weighted according to the proportion of the source cell which lies inside the output cell. This is slower, but produces a more accurate result.

## <span id="notes">NOTES</span>

Resampling modules (*r.resample, r.resamp.stats, r.resamp.interp, r.resamp.rst*) resample the map to match the current region settings.

The notion of weighting doesn't make any sense for the min and max aggregates. However, the *-w* flag still has significance in that, when multiple destination cells overlap a source cell, the source cell is included in the calculation of all of the destination cells.

### <span id="performance">PERFORMANCE</span>

By specifying the number of parallel processes with **nprocs** option, *r.resamp.stats* can run faster. See the benchmark script in the source code.

To reduce the memory requirements to minimum, set option **memory** to zero. To take advantage of the parallelization, GRASS needs to be compiled with OpenMP enabled.

## <span id="example">EXAMPLE</span>

Resample elevation raster map to a lower resolution (from 6m to 20m; North Carolina sample dataset):

<div class="code">

    g.region raster=el_D782_6m -p
    g.region res=20 -ap
    # from 6m to 20m: weighted resampling -w
    r.resamp.stats -w input=el_D782_6m output=el_D782_20m

</div>

<img src="r_resamp_stats_6m_20m.png" data-border="0" alt="GRASS r.resamp.stats result (subset)" />  
*Resampling of 6m DEM (left) to 20m DEM (right) with weighted resampling (subset)*

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.resample](r.resample.html), [r.resamp.rst](r.resamp.rst.html), [r.resamp.filter](r.resamp.filter.html), [r.resamp.interp](r.resamp.interp.html), [r.neighbors](r.neighbors.html)*

Overview: [Interpolation and Resampling](https://grasswiki.osgeo.org/wiki/Interpolation) in GRASS

Examples how statistical functions are applied can be found in the [r.neighbors](r.neighbors.html) module documentation.

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.resamp.stats source code](https://github.com/OSGeo/grass/tree/main/raster/r.resamp.stats) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.resamp.stats))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
