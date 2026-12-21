<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.resamp.interp*** - Resamples raster map to a finer grid using interpolation.

## KEYWORDS

[raster](raster.html), [resample](topic_resample.html), [interpolation](keywords.html#interpolation), [nearest neighbor](keywords.html#nearest%20neighbor), [bilinear](keywords.html#bilinear), [bicubic](keywords.html#bicubic), [lanczos](keywords.html#lanczos), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**r.resamp.interp**  

</div>

**r.resamp.interp --help**  

<div id="synopsis">

**r.resamp.interp** **input**=*name* **output**=*name* \[**method**=*string*\] \[**nprocs**=*integer*\] \[**memory**=*memory in MB*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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
Sampling interpolation method

Options: *nearest, bilinear, bicubic, lanczos*

Default: *bilinear*

**nearest**: Nearest-neighbor interpolation

**bilinear**: Bilinear interpolation

**bicubic**: Bicubic interpolation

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

*r.resamp.interp* resamples an input raster map by interpolating between the neighboring cells via a selectable resampling algorithm. All cells present in the neighborhood of the input raster cell must be non-null to generate a non-null cell in the output raster map. A choice of four interpolation methods is available; each uses the weighted values of a different number of adjacent cells in the input map to determine the value of each cell in the output map as follows:

- nearest neighbour (1 cell)
- bilinear (4 cells)
- bicubic (16 cells)
- lanczos (25 cells)

This module is intended for reinterpolation of continuous data to a different resolution rather than for interpolation from scattered data (use the *v.surf.\** modules for that purpose).

## <span id="notes">NOTES</span>

Resampling modules (*r.resample, r.resamp.stats, r.resamp.interp, r.resamp.rst*) resample the map to match the current region settings.

Note that for bilinear, bicubic and lanczos interpolation, cells of the output raster that cannot be bounded by the appropriate number of input cell centers are set to NULL (NULL propagation). This could occur due to the input cells being outside the current region, being NULL or masked.

For longitude-latitude coordinate reference systems, the interpolation algorithm is based on degree fractions, not on the absolute distances between cell centers. Any attempt to implement the latter would violate the integrity of the interpolation method.

### <span id="performance">PERFORMANCE</span>

By specifying the number of parallel processes with **nprocs** option, *r.resamp.interp* can run significantly faster, see benchmarks below.

<div align="center" style="margin: 10px">

<img src="r_resamp_interp_benchmark_size.png" data-border="0" alt="benchmark for number of cells" />  
*Figure: Benchmark shows execution time for different number of cells. See benchmark scripts in source code.*

</div>

To reduce the memory requirements to minimum, set option **memory** to zero. To take advantage of the parallelization, GRASS needs to compiled with OpenMP enabled.

## <span id="example">EXAMPLE</span>

Resample elevation raster map to a higher resolution (from 500m to 250m; North Carolina sample dataset):

<div class="code">

    g.region raster=elev_state_500m -p
    g.region res=250 -ap
    r.resamp.interp input=elev_state_500m output=elev_state_250m \
                    method=bilinear

</div>

![Original 500m resolution elevation map](r_resamp_interp_orig_500m.png)  
Original 500m resolution elevation map

![Resampled 250m resolution elevation map](r_resamp_interp_new_250m.png)  
Resampled (bilinear) 250m resolution elevation map

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.resample](r.resample.html), [r.resamp.filter](r.resamp.filter.html), [r.resamp.rst](r.resamp.rst.html), [r.resamp.stats](r.resamp.stats.html)*

Overview: [Interpolation and Resampling](https://grasswiki.osgeo.org/wiki/Interpolation) in GRASS

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.resamp.interp source code](https://github.com/OSGeo/grass/tree/main/raster/r.resamp.interp) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.resamp.interp))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
