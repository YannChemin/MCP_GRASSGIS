<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.resamp.filter*** - Resamples raster map layers using an analytic kernel.

## KEYWORDS

[raster](raster.html), [resample](topic_resample.html), [kernel filter](keywords.html#kernel%20filter), [filter](keywords.html#filter), [convolution](keywords.html#convolution), [FIR](keywords.html#FIR), [bartlett](keywords.html#bartlett), [blackman](keywords.html#blackman), [box](keywords.html#box), [gauss](keywords.html#gauss), [hamming](keywords.html#hamming), [hann](keywords.html#hann), [hermite](keywords.html#hermite), [lanczos](keywords.html#lanczos), [sinc](keywords.html#sinc), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**r.resamp.filter**  

</div>

**r.resamp.filter --help**  

<div id="synopsis">

**r.resamp.filter** \[-**n**\] **input**=*name* **output**=*name* **filter**=*string*\[,*string*,...\] \[**radius**=*float*\[,*float*,...\]\] \[**x_radius**=*float*\[,*float*,...\]\] \[**y_radius**=*float*\[,*float*,...\]\] \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**filter**=*string\[,*string*,...\]* **\[required\]**  
Filter kernel(s)

Options: *box, bartlett, gauss, normal, hermite, sinc, lanczos1, lanczos2, lanczos3, hann, hamming, blackman*

**radius**=*float\[,*float*,...\]*  
Filter radius

**x_radius**=*float\[,*float*,...\]*  
Filter radius (horizontal)

**y_radius**=*float\[,*float*,...\]*  
Filter radius (vertical)

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#usage-hints" class="toc">Usage hints</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#performance" class="toc">PERFORMANCE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.resamp.filter* resamples an input raster, filtering the input with an analytic kernel. Each output cell is typically calculated based upon a small subset of the input cells, not the entire input. *r.resamp.filter* performs convolution (i.e. a weighted sum is calculated for every raster cell).

The radii must be given in map units. In order to consider more than one input cell, at least one finite radius must be larger than half the resolution of the input map, otherwise the selected kernels will have no effect.

The module maps the input range to the width of the window function, so wider windows will be "sharper" (have a higher cut-off frequency), e.g. lanczos3 will be sharper than lanczos2.

*r.resamp.filter* implements FIR (finite impulse response) filtering. All of the functions are low-pass filters, as they are symmetric. See [Wikipedia: Window function](https://en.wikipedia.org/wiki/Window_function) for examples of common window functions and their frequency responses.

A piecewise-continuous function defined by sampled data can be considered a mixture (sum) of the underlying signal and quantisation noise. The intent of a low pass filter is to discard the quantisation noise while retaining the signal. The cut-off frequency is normally chosen according to the sampling frequency, as the quantisation noise is dominated by the sampling frequency and its harmonics. In general, the cut-off frequency is inversely proportional to the width of the central "lobe" of the window function.

When using *r.resamp.filter* with a specific radius, a specific cut-off frequency regardless of the method is chosen. So while lanczos3 uses 3 times as large a window as lanczos1, the cut-off frequency remains the same. Effectively, the radius is "normalised".

All of the kernels specified by the **filter** parameter are multiplied together. Typical usage will use either a single finitie window or an infinite kernel along with a finite window.

### <span id="usage-hints">Usage hints</span>

To smooth a map, keeping its resolution, a good starting point is to use the filters **gauss,box** with the radii *0.5 \* input resolution*, *2 \* input resolution*. See also [r.neighbors](r.neighbors.html)

When resampling a map to a higher resolution (alternative to interpolation, e.g. [r.resamp.interp](r.resamp.interp.html)), a good starting point is to use the filters **gauss,box** with the radii *1.5 \* input resolution*, *3 \* input resolution*.

When resampling a map to a lower resolution (alternative to aggregation, e.g. [r.resamp.stats](r.resamp.stats.html)), a good starting point is to use the filters **gauss,box** with the radii *0.25 \* output resolution*, *1 \* output resolution*.

These are recommendations for initial settings. The selection of filters and radii might need adjustment according to the actual purpose.

## <span id="notes">NOTES</span>

Resampling modules (*r.resample, r.resamp.stats, r.resamp.interp, r.resamp.rst, r.resamp.filter*) resample the map to match the current region settings.

When using a kernel which can have negative values (sinc, Lanczos), the *-n* flag should be used. Otherwise, extreme values can arise due to the total weight being close (or even equal) to zero.

Kernels with infinite extent (Gauss, normal, sinc, Hann, Hamming, Blackman) must be used in conjunction with a finite windowing function (box, Bartlett, Hermite, Lanczos).

The way that Lanczos filters are defined, the number of samples is supposed to be proportional to the order ("a" parameter), so lanczos3 should use 3 times as many samples (at the same sampling frequency, i.e. cover 3 times as large a time interval) as lanczos1 in order to get a similar frequency response (higher-order filters will fall off faster, but the frequency at which the fall-off starts should be the same). See [Wikipedia: Lanczos-kernel.svg](https://en.wikipedia.org/wiki/File:Lanczos-kernel.svg) for an illustration. If both graphs were drawn on the same axes, they would have roughly the same shape, but the a=3 window would have a longer tail. By scaling the axes to the same width, the a=3 window has a narrower central lobe.

For longitude-latitude coordinate reference systems, the interpolation algorithm is based on degree fractions, not on the absolute distances between cell centers. Any attempt to implement the latter would violate the integrity of the interpolation method.

### <span id="performance">PERFORMANCE</span>

By specifying the number of parallel processes with **nprocs** option, *r.resamp.filter* can run faster, see benchmarks below.

<div align="center" style="margin: 10px">

<img src="r_resamp_filter_benchmark_size.png" data-border="0" alt="benchmark for number of cells" />  
*Figure: Benchmark shows execution time for different number of cells. See benchmark script in the source code.*

</div>

To reduce the memory requirements to minimum, set option **memory** to zero. To take advantage of the parallelization, GRASS needs to compiled with OpenMP enabled.

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.mfilter](r.mfilter.html), [r.resample](r.resample.html), [r.resamp.interp](r.resamp.interp.html), [r.resamp.rst](r.resamp.rst.html), [r.resamp.stats](r.resamp.stats.html)*

Overview: [Interpolation and Resampling](https://grasswiki.osgeo.org/wiki/Interpolation) in GRASS

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.resamp.filter source code](https://github.com/OSGeo/grass/tree/main/raster/r.resamp.filter) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.resamp.filter))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
