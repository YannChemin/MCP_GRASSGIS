<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.tpi*** - Calculates the multiscale topographic position index

## KEYWORDS

[raster](raster.html), [surface](topic_surface.html), [terrain](keywords.html#terrain), [topography](keywords.html#topography)

## SYNOPSIS

<div id="name">

**r.tpi**  

</div>

**r.tpi --help**  

<div id="synopsis">

**r.tpi** **input**=*name* **minradius**=*integer* **maxradius**=*integer* **steps**=*integer* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Elevation

Input DEM from which to calculate mTPI

**minradius**=*integer* **\[required\]**  
Smoothing neighborhood radius size (minimum)

Minimum neighborhood radius in cells for DEM smoothing

Default: *1*

**maxradius**=*integer* **\[required\]**  
Smoothing neighborhood radius size (maximum)

Maximum neighborhood radius in cells for DEM smoothing

Default: *31*

**steps**=*integer* **\[required\]**  
Number of scaling steps

Number of steps to use for DEM generalization between minradius and maxradius

Default: *5*

**output**=*name* **\[required\]**  
Multi-scale topographic position index

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.tpi*calculates a multiscale version of the Topographic Position Index (TPI) of Guisan et al. (1999). The TPI is calculated by averaging a DEM over a user-specified moving window size and subtracting the original DEM from the averaged version to get the residual. This has the effect of extracting finer-scale landforms from regional-scale relief. Positive TPI values represent ridges or hills, and negative TPI values represent valleys or pits.

Unlike the original TPI, *r.tpi* implements a multiscale version that calculates a standardized TPI over multiple neighborhood radii from *minradius* to *maxradius*, starting at the largest neighborhood size. For subsequent steps, the standardized TPI is updated with pixels where the absolute TPI values exceed the TPI values of the previous step. For large neighborhoods \> 15, resampling is used rather than a focal function to generalize the DEM.

## <span id="example">EXAMPLE</span>

<div class="code">

    g.region raster=elevation@PERMANENT -a
    r.tpi input=elevation@PERMANENT minradius=1 maxradius=25 steps=5 output=tpi

</div>

![Multiscale TPI](r_tpi.png)

## <span id="references">REFERENCES</span>

Guisan, A., S. B. Weiss, A. D. Weiss 1999. GLM versus CCA spatial modeling of plant species distribution. Plant Ecology 143: 107-122

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),*

## <span id="author">AUTHOR</span>

Steven Pawley

## SOURCE CODE

Available at: [r.tpi source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.tpi) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.tpi))

Latest change: Monday Feb 09 14:40:56 2026 in commit: 1c1a231381feff2de567cc2a514475e38696f432

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
