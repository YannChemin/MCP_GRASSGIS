<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.stream.slope*** - Calculates local parameters for slope subsystem.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [stream network](keywords.html#stream%20network), [stream local parameters](keywords.html#stream%20local%20parameters)

## SYNOPSIS

<div id="name">

**r.stream.slope**  

</div>

**r.stream.slope --help**  

<div id="synopsis">

**r.stream.slope** **direction**=*name* **elevation**=*name* \[**difference**=*name*\] \[**gradient**=*name*\] \[**maxcurv**=*name*\] \[**mincurv**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**direction**=*name* **\[required\]**  
Name of input raster map with flow direction

**elevation**=*name* **\[required\]**  
Name of input elevation raster map

**difference**=*name*  
Name for output local downstream elevation difference raster map

**gradient**=*name*  
Name for output local downstream gradient raster map

**maxcurv**=*name*  
Name for output local downstream maximum curvature raster map

**mincurv**=*name*  
Name for output local downstream minimum curvature raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#options" class="toc">OPTIONS</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.stream.slope* calculates local downstream elevation change and local downstream minimum and maximum curvature.

## <span id="options">OPTIONS</span>

*direction*  
Flow direction: name of input direction map produced by *r.watershed* or *r.stream.extract*. If r.stream.extract output map is used, it only has non-NULL values in places where streams occur. NULL (nodata) cells are ignored, zero and negative values are valid direction data if they vary from -8 to 8 (CCW from East in steps of 45 degrees). Direction map shall be of type CELL values. Region resolution and map resolution must be the same.

*elevation*  
Elevation: name of input elevation map or any other map we want to calculate. Map can be of type CELL, FCELL or DCELL. It is not restricted to resolution of region settings like *direction*.

*difference*  
Output downstream elevation difference: difference between elevation of current cell and downstream cell. Shall always be positive. Negative values show, that current cell is pit or depression cell. Module is prepared to be used with elevation but can be also used to calculate local difference of any feature along watercourses in slope subsystem. In that way elevation map must be replaced by map we want to calculate. If we use different map than elevation, rest of parameters have no sense to calculate

*gradient*  
Output downstream gradient: Downstream elevation difference divided by distance.

*maxcurv*  
Output maximum linear curvature along watercourse. Calculated along watercourse between highest upstream cell, current cell and downstream cell (there can be only one or no downstream cell but more than on upstream)

*mincurv*  
Output minimum linear curvature along watercourse. Calculated along watercourse between lowest upstream cell, current cell and downstream cell (there can be only one or no downstream cell but more than on upstream)

## <span id="example">EXAMPLE</span>

<div class="code">

    g.region -p -a raster=elevation
    r.watershed elevation=elevation threshold=10000 drainage=dirs stream=streams
    r.stream.slope dir=dirs elevation=elevation difference=downstream_elev_difference \
      gradient=downstream_gradient maxcurv=downstream_maxcurv mincurv=downstream_mincurv

</div>

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.stream.channel](r.stream.channel.html), [r.stream.distance](r.stream.distance.html), [r.stream.extract](https://grass.osgeo.org/grass-stable/manuals/r.stream.extract.html), [r.stream.order](r.stream.order.html), [r.stream.segment](r.stream.segment.html), [r.stream.snap](r.stream.snap.html), [r.stream.stats](r.stream.stats.html), [r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html)*

See also [r.streams.\* modules](https://grasswiki.osgeo.org/wiki/R.stream.*_modules) wiki page.

## <span id="author">AUTHOR</span>

Jarek Jasiewicz, Adam Mickiewicz University, Geoecology and Geoinformation Institute.

## SOURCE CODE

Available at: [r.stream.slope source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.stream.slope) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.stream.slope))

Latest change: Thursday Feb 26 02:30:19 2026 in commit: 76a26c60f2f909d4901d56e482b7377e807ecc34

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
