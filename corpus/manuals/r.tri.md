<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.tri*** - Computes the Terrain Ruggedness Index.

## KEYWORDS

[raster](raster.html), [surface](topic_surface.html), [terrain](keywords.html#terrain), [ruggedness](keywords.html#ruggedness), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**r.tri**  

</div>

**r.tri --help**  

<div id="synopsis">

**r.tri** \[-**c**\] **input**=*name* **output**=*name* **size**=*integer* \[**exponent**=*float*\] \[**processes**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Use circular neighborhood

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
Input elevation raster

**output**=*name* **\[required\]**  
Output Terrain Ruggedness Index (TRI)

**size**=*integer* **\[required\]**  
Size of neighbourhood in cells (\> 2 and \<= 51)

Default: *3*

**exponent**=*float*  
Distance weighting exponent (\>= 0 and \<= 4.0)

Default: *0.0*

**processes**=*integer*  
Number of processing cores for tiled calculation

Number of processing cores for tiled calculation (negative numbers are all cpus -1, -2 etc.)

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.tri* calculates the Terrain Ruggedness Index (TRI) of Riley et al. (1999). The index represents the mean change in elevation between a grid cell and its neighbours, over a user-specified moving window size. The original calculation in Riley et al. (1999) used only a 3x3 neighbourhood and represented the sum of the absolute deviations between the center pixel and its immediate 8 neighbours. In r.tri, this calculation is modified so that the calculation can be extended over any scale by taking the mean of the absolute deviations.

## <span id="notes">NOTES</span>

*r.tri* produces fairly similar results to the average deviation of elevation values, apart from the center pixel is used in place of the mean. In practice, this produces a slightly less smoothed result that can potentially highlight finer-scale terrain features. However, because the terrain ruggedness index does not consider the distance of each cell from the centre cell in it's calculation, the TRI results can become noisy with large window sizes. To avoid this, weighting each cell by the inverse of its distance can be used by setting the *exponent* parameter to \> 0.

Similar to many other GRASS GIS algorithms, cell padding is not performed automatically which will leave null values at the boundaries of the output raster relative to the size of the input raster. To minimize this effect the DEM needs to be buffered/grown prior to using r.tri.

Currently, *r.tri* is implemented using a *r.mapcalc* focal function. This becomes slow for large window sizes. To reduce computational times for large raster datasets, setting *processes* parameter to \> 1 will use a parallelized and tiled calculations that is spread across multiple processing cores. This option requires the GRASS addon [r.mapcalc.tiled](r.mapcalc.tiled.html) to be installed.

## <span id="example">EXAMPLE</span>

<div class="code">

    d.rast map=elev_lid792_1m@PERMANENT
    g.region raster=elev_lid792_1m@PERMANENT -a
    r.tri input=elev_lid792_1m@PERMANENT size=9 output=tri

</div>

![Terrain Ruggedness Index](r_tri.png)

## <span id="references">REFERENCES</span>

Riley, S. J., S. D. DeGloria and R. Elliot (1999). A terrain ruggedness index that quantifies topographic heterogeneity, Intermountain Journal of Sciences, vol. 5, No. 1-4, 1999.

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.mapcalc.tiled](r.mapcalc.tiled.html)*

## <span id="author">AUTHOR</span>

Steven Pawley

## SOURCE CODE

Available at: [r.tri source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.tri) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.tri))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
