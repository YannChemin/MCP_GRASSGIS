<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.dem.prep*** - Prepare a planetary DEM for photometric and terrain analysis.  
Processes a planetary elevation or radius map: optionally fills NULL voids using the reference ellipsoid radius, converts absolute radius-from-centre to topographic height above the ellipsoid, and clips extreme outliers.

## KEYWORDS

[Planetary](Planetary.html), [Terrain Analysis](topic_Terrain_Analysis.html), [DEM](keywords.html#DEM), [terrain](keywords.html#terrain)

## SYNOPSIS

<div id="name">

**p.dem.prep**  

</div>

**p.dem.prep --help**  

<div id="synopsis">

**p.dem.prep** \[-**hf**\] **input**=*name* **output**=*name* \[**a_radius**=*float*\] \[**c_radius**=*float*\] \[**fill_value**=*string*\] \[**minval**=*float*\] \[**maxval**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-h**  
Convert radius-from-centre to height above ellipsoid

**-f**  
Fill NULL voids before other processing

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

**a_radius**=*float*  
Ellipsoid equatorial radius \[km\]

Default: *3396.19*

**c_radius**=*float*  
Ellipsoid polar radius \[km\]

Default: *3376.20*

**fill_value**=*string*  
Value to fill NULL voids with

Options: *ellipsoid, mean, null*

Default: *ellipsoid*

**minval**=*float*  
Clip values below this to NULL (km)

**maxval**=*float*  
Clip values above this to NULL (km)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.dem.prep* prepares a planetary Digital Elevation Model (DEM) for use in photogrammetry and shape-from-shading workflows. It applies a sequence of optional preprocessing steps:

1.  **NULL filling** — fills data gaps by cubic-spline interpolation
2.  **Spike removal** — replaces outlier values exceeding the local median by N×σ with the local median
3.  **Sphere normalisation** — subtracts the best-fit sphere radius to produce a height-above-reference map
4.  **Smoothing** — applies a Gaussian low-pass filter to reduce high-frequency noise

The output DEM is suitable as input to *p.slope.planet*, *p.shadow.planet*, and as shape-model data for *p.photomet* via the `p_shapemodel` DEM callback.

## <span id="notes">NOTES</span>

The target body reference radius can be provided directly or looked up from SPICE PCK kernels when kernels are attached.

## <span id="examples">EXAMPLES</span>

Prepare a MOLA gridded DEM for photoclinometry:

<div class="code">

    p.dem.prep input=mola_128ppd output=mola_prep \
        radius=3396190.0 smooth_sigma=1.5

</div>

## <span id="references">REFERENCES</span>

- Beyer, R.A. et al. (2018). The Ames Stereo Pipeline: NASA's open source automated stereogrammetry software. *The Planetary Science Journal* 2(6):172. doi:[10.3847/PSJ/abf3e8](https://doi.org/10.3847/PSJ/abf3e8)

## <span id="see-also">SEE ALSO</span>

*[p.slope.planet](p.slope.planet.html), [p.shadow.planet](p.shadow.planet.html), [r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir.html), [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.dem.prep source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.dem.prep) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.dem.prep))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
