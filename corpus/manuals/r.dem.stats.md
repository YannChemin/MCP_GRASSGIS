<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.dem.stats*** - Compute terrain surface metrics used as DoD predictors

## KEYWORDS

[raster](raster.html), [DEM](topic_DEM.html), [terrain](keywords.html#terrain), [statistics](keywords.html#statistics), [geomorphology](keywords.html#geomorphology)

## SYNOPSIS

<div id="name">

**r.dem.stats**  

</div>

**r.dem.stats --help**  

<div id="synopsis">

**r.dem.stats** \[-**e**\] **input**=*name* **output**=*name* **metric**=*string* \[**window**=*integer*\] \[**log_base**=*string*\] \[**slope_format**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Also compute Shannon evenness (metric=diversity_shannon)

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
Input DEM (or DoD raster for metric=error_sigma_local)

**output**=*name* **\[required\]**  
Output surface-metric raster

**metric**=*string* **\[required\]**  
Surface metric to compute

Options: *slope, roughness_std, diversity_geomorphon, diversity_shannon, error_sigma_local*

**window**=*integer*  
Moving window size in cells (odd integer \>= 3)

Default: *7*

**log_base**=*string*  
Logarithm base for Shannon diversity

Options: *e, 2, 10*

Default: *e*

**slope_format**=*string*  
Output format for slope

Options: *degrees, radians*

Default: *degrees*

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

*r.dem.stats* computes terrain surface metrics from a DEM (or a DEM of Difference). The outputs are the predictor rasters used to model terrain-correlated DoD uncertainty and systematic bias, for example as inputs to *r.dem.bias* or as an uncertainty source for *r.dem.errprop*.

A single metric is selected per run through the **metric** option:

- **slope**: surface slope from *r.slope.aspect*, in degrees or radians as selected with **slope_format** (default degrees).
- **roughness_std**: local roughness as the Gaussian-weighted focal standard deviation of elevation (*r.neighbors*).
- **diversity_geomorphon**: landform category richness in a moving window, computed from *r.geomorphon* forms.
- **diversity_shannon**: local Shannon diversity `H' = -sum(p * log(p))` over category proportions in a window, computed from a categorical input such as a geomorphon forms map. The logarithm base is selected with **log_base** (`e`, `2`, or `10`; default `e`). With the **-e** flag the matching Shannon evenness `J = H' / log(S)` is also written as `<output>_evenness`.
- **error_sigma_local**: a robust local standard deviation via the median absolute deviation, `sigma = 1.4826 * median(|x - median(x)|)` in a moving window. Use a DoD raster as **input** to obtain a spatially varying DoD uncertainty surface.

## <span id="notes">NOTES</span>

The **window** must be an odd integer of at least 3 cells. Focal metrics use a Gaussian weighting whose falloff is derived from the window radius, matching the focal behavior used throughout the DoD workflow.

For **diversity_shannon** the input is expected to be categorical (integer classes). A natural pairing is to first compute a geomorphon forms map and then run *r.dem.stats* with `metric=diversity_shannon` on that map.

Intermediate rasters are removed on exit. The tool honours the current computational region and the `--overwrite` flag.

## <span id="examples">EXAMPLES</span>

The commands below use the example scene built in the *[r.dem](r.dem.html)* toolset manual, which is derived from the North Carolina sample dataset. Build it there first.

Derive the terrain predictors used by *r.dem.bias* **method=regression** and as diagnostic surfaces:

<div class="code">

    g.region raster=elev_lid792_1m

    r.dem.stats input=elev_lid792_1m output=slope metric=slope
    r.dem.stats input=elev_lid792_1m output=roughness \
        metric=roughness_std window=13
    r.dem.stats input=elev_lid792_1m output=landforms \
        metric=diversity_geomorphon window=13

</div>

The **slope** metric is *r.slope.aspect* under the tool's own naming, so the two agree cell for cell.

**metric=diversity_shannon** needs a categorical map rather than an elevation surface, so derive the geomorphon forms first and run the metric on those. The **-e** flag adds the matching evenness raster:

<div class="code">

    r.geomorphon elevation=elev_lid792_1m forms=landform_classes \
        search=7 flat=4

    r.dem.stats -e input=landform_classes output=landform_diversity \
        metric=diversity_shannon window=13

</div>

<div align="center" style="margin: 10px">

[<img src="r_dem_stats_metrics.png" data-border="0" width="600" alt="r.dem.stats example" />](r_dem_stats_metrics.png)  
*Figure: Slope, roughness, and geomorphon diversity on the lidar reference.*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.dem](r.dem.html)*, *[r.dem.bias](r.dem.bias.html)*, *[r.dem.errprop](r.dem.errprop.html)*, *[r.geomorphon](r.geomorphon.html)*, *[r.neighbors](r.neighbors.html)*, *[r.slope.aspect](r.slope.aspect.html)*

## <span id="authors">AUTHORS</span>

Corey T. White, Center for Geospatial Analytics, NC State University

## SOURCE CODE

Available at: [r.dem.stats source code](https://github.com/OSGeo/grass-addons/tree/raster/r.dem/r.dem.stats) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.dem/r.dem.stats))

Latest change: Thursday Aug 20 19:32:37 2026 in commit: d08d3855fee677cee756453b391ad877fbafbb53

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
