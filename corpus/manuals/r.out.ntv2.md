<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.ntv2*** - Exports NTv2 datum transformation grid

## KEYWORDS

## SYNOPSIS

<div id="name">

**r.out.ntv2**  

</div>

**r.out.ntv2 --help**  

<div id="synopsis">

**r.out.ntv2** **latshift**=*string* **lonshift**=*string* **output**=*string* \[**systemt**=*string*\] \[**majort**=*string*\] \[**minort**=*string*\] \[**systemf**=*string*\] \[**majorf**=*string*\] \[**minorf**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**latshift**=*string* **\[required\]**  
Input raster map of lattitude datum shift values

**lonshift**=*string* **\[required\]**  
Input raster map of longitude datum shift values

**output**=*string* **\[required\]**  
Output NTv2 datum transformation grid file

**systemt**=*string*  
Transformation grid's destination coordinate system name

Default: *WGS84*

**majort**=*string*  
Major ellipsoid axis of the transformation grid's destination coordinate system

Default: *6378137*

**minort**=*string*  
Minor ellipsoid axis of the transformation grid's destination coordinate system

Default: *6356752.314245*

**systemf**=*string*  
Transformation grid's input coordinate system name

Default: *UNKNOWN*

**majorf**=*string*  
Major ellipsoid axis of the transformation grid's input coordinate system

Default: *UNKNOWN*

**minorf**=*string*  
Minor ellipsoid axis of the transformation grid's input coordinate system

Default: *UNKNOWN*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.out.ntv2* converts a pair of GRASS raster maps containing longitude and lattitude coordinate offsets into an [NTv2 grid datum shift](https://proj.org/usage/transformation.html?highlight=nadgrids#grid-based-datum-adjustments) file.

## <span id="notes">NOTES</span>

NTv2 format supports only single-precission floating point data. GRASS GIS double-precision DCELL data need to be reduced to FCELL before export, eg. using [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html) `float()` function.

The user should adjust the region and resolution to match the input raster maps before export, using [g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html).

PROJ.4 and the software that depend on it, including GDAL, GRASS, QGIS, assume the NTv2 grid's destination coordinate system to be WGS84. The metadata values in the grid's header set with `majort`, `minort`, `systemt` parameters are ignored, same as the input coordinate system parameters (`majorf`, `minorf`, `systemf`). They are for documentation purposes only.

The `CREATED` and `UPDATED` output grid's metadata fields are set to, respectively, current date and time, in YYYYMMDD and HHMMSS format.

## <span id="see-also">SEE ALSO</span>

[NTv2 format description by ESRI](https://github.com/Esri/ntv2-file-routines)

## <span id="author">AUTHOR</span>

Maciej Sieczka

## SOURCE CODE

Available at: [r.out.ntv2 source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.out.ntv2) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.out.ntv2))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
