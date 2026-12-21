<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.surf.idw2*** - Provides surface interpolation from raster point data by Inverse Distance Squared Weighting.

## KEYWORDS

[raster](raster.html), [surface](topic_surface.html), [interpolation](keywords.html#interpolation), [IDW](keywords.html#IDW)

## SYNOPSIS

<div id="name">

**r.surf.idw2**  

</div>

**r.surf.idw2 --help**  

<div id="synopsis">

**r.surf.idw2** **input**=*name* **output**=*name* \[**npoints**=*count*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**npoints**=*count*  
Number of interpolation points

Default: *12*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.surf.idw2* fills a raster matrix with interpolated values generated from a set of irregularly spaced data points using numerical approximation (weighted averaging) techniques. The interpolated value of a cell is determined by values of nearby data points and the distance of the cell from those input points. In comparison with other methods, numerical approximation allows representation of more complex surfaces (particularly those with anomalous features), restricts the spatial influence of any errors, and generates the interpolated surface from the data points. It is the most appropriate method to apply to most spatial data. The **npoints** parameter defines the number of points to use for interpolation. The default is to use the 12 nearest points when interpolating the value for a particular cell.

## <span id="notes">NOTES</span>

The amount of memory used by this program is related to the number of non-zero data values in the input map layer. If the input raster map layer is very dense (i.e., contains many non-zero data points), the program may not be able to get all the memory it needs from the system. The time required to execute increases with the number of input data points.

If the user has a mask set, then interpolation is only done for those cells that fall within the mask. However, all non-zero data points in the input layer are used even if they fall outside the mask.

This program does not work with latitude/longitude data bases. Another surface generation program, named *[r.surf.idw](https://grass.osgeo.org/grass-stable/manuals/r.surf.idw.html)*, should be used with latitude/longitude data bases.

The user should refer to the manual entries for  
*[r.surf.idw](https://grass.osgeo.org/grass-stable/manuals/r.surf.idw.html)*  
*[r.surf.contour](https://grass.osgeo.org/grass-stable/manuals/r.surf.contour.html)*  
*[v.surf.rst](https://grass.osgeo.org/grass-stable/manuals/v.surf.rst.html)*  
to compare this surface generation program with others available in GRASS.

## <span id="known-issues">KNOWN ISSUES</span>

Module *r.surf.idw* works only for integer (CELL) raster maps.

## <span id="see-also">SEE ALSO</span>

*[r.surf.contour](https://grass.osgeo.org/grass-stable/manuals/r.surf.contour.html), [r.surf.idw](https://grass.osgeo.org/grass-stable/manuals/r.surf.idw.html), [r.surf.gauss](https://grass.osgeo.org/grass-stable/manuals/r.surf.gauss.html), [r.surf.fractal](https://grass.osgeo.org/grass-stable/manuals/r.surf.fractal.html), [r.surf.random](https://grass.osgeo.org/grass-stable/manuals/r.surf.random.html), [r.surf.idw2](https://grass.osgeo.org/grass-stable/manuals/r.surf.idw2.html), [v.surf.rst](https://grass.osgeo.org/grass-stable/manuals/v.surf.rst.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S.Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.surf.idw2 source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.surf.idw2) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.surf.idw2))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
