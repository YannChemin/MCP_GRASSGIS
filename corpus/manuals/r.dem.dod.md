<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.dem.dod*** - Computes a DEM of Difference (DoD)

## KEYWORDS

[raster](raster.html), [DEM](topic_DEM.html), [change detection](keywords.html#change%20detection), [geomorphology](keywords.html#geomorphology), [elevation](keywords.html#elevation)

## SYNOPSIS

<div id="name">

**r.dem.dod**  

</div>

**r.dem.dod --help**  

<div id="synopsis">

**r.dem.dod** **dem**=*name* **reference**=*name* **output**=*name* \[**interp**=*string*\] \[**range**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**dem**=*name* **\[required\]**  
Later DEM

**reference**=*name* **\[required\]**  
Earlier reference DEM

**output**=*name* **\[required\]**  
DEM of Difference

**interp**=*string*  
Interpolation for inputs not aligned with the computational region

Options: *bilinear, bicubic*

Default: *bilinear*

**range**=*float*  
Absolute difference at which the color palette saturates

Default is the 98th percentile of \|DoD\|, rounded up to one significant digit

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.dem.dod* computes a DEM of Difference (DoD), `output = dem - reference`, on the current computational region. Negative values are surface lowering (erosion) and positive values are surface raising (deposition). The output is the DoD that *r.dem.bias*, *r.dem.lod*, *r.dem.change*, *r.dem.errprop*, and *r.dem.screen* take through their **dod** option.

Inputs that are not aligned with the computational region, either because their resolution differs or because their cell edges are offset from the region grid, are resampled onto the region with *r.resamp.interp* before differencing. The **interp** option selects `bilinear` (default) or `bicubic` interpolation. A warning reports the resolution and origin offset of every resampled input. Inputs already on the region grid, such as the output of *r.dem.nk*, are differenced directly.

The output carries the r.dem DoD color palette: erosion runs yellow to orange to red to magenta as it deepens, near-zero differences are pale green, and deposition runs cyan to teal to blue to navy. The palette breaks sit at 0.1, 0.3, 0.6, and 1.0 times a saturation value R on either side of zero. **range** sets R. Without it, R is the 98th percentile of `|DoD|` rounded up to one significant digit. Differences beyond R keep the end colors.

The output metadata records the command, both source maps, the interpolation method, and R. Units are copied from **dem**. When both inputs have timestamps, the output receives the interval from the start of the **reference** timestamp to the end of the **dem** timestamp, so it can be registered in a space-time raster dataset with *t.register*.

## <span id="notes">NOTES</span>

Differencing respects the computational region and the raster mask. Cells that are null in either input are null in the output.

When an input is finer than the computational region, interpolation samples it without aggregating the cells in between. Aggregate it first with a method like *r.resamp.stats* `method=average` if that matters for the analysis.

To compare multiple DoDs, for example before and after co-registration, pass the same **range** so the maps share one color scale.

## <span id="examples">EXAMPLES</span>

Difference a co-registered post-event DEM against the reference lidar DEM:

<div class="code">

    g.region raster=elev_lid792_1m
    r.dem.dod dem=dsm_post_nk reference=elev_lid792_1m output=dod

</div>

Two DoDs on a shared color scale, before and after co-registration:

<div class="code">

    r.dem.dod dem=dsm_post reference=elev_lid792_1m output=dod_raw range=1
    r.dem.dod dem=dsm_post_nk reference=elev_lid792_1m output=dod_nk range=1

</div>

## <span id="see-also">SEE ALSO</span>

*[r.dem](r.dem.html), [r.dem.bias](r.dem.bias.html), [r.dem.change](r.dem.change.html), [r.dem.lod](r.dem.lod.html), [r.dem.nk](r.dem.nk.html), [r.resamp.interp](r.resamp.interp.html), [r.resamp.stats](r.resamp.stats.html), [t.register](t.register.html)*

## <span id="authors">AUTHORS</span>

Corey T. White, Center for Geospatial Analytics, NC State University

## SOURCE CODE

Available at: [r.dem.dod source code](https://github.com/OSGeo/grass-addons/tree/raster/r.dem/r.dem.dod) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.dem/r.dem.dod))

Latest change: Wednesday Oct 28 15:04:20 2026 in commit: 5aa5bee1001ce2bddbdbfab141a2a34e706205fd

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
