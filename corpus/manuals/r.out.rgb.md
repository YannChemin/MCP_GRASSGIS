<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.rgb*** - Exports a RGB raster scene as multilayer GeoTiff and returns a SLD for the RGB composite.

## KEYWORDS

[export](export.html), [raster](topic_raster.html), [SLD](keywords.html#SLD)

## SYNOPSIS

<div id="name">

**r.out.rgb**  

</div>

**r.out.rgb --help**  

<div id="synopsis">

**r.out.rgb** **red**=*name* **green**=*name* **blue**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**red**=*name* **\[required\]**  
Raster map

Name of input raster map

**green**=*name* **\[required\]**  
Raster map

Name of input raster map

**blue**=*name* **\[required\]**  
Raster map

Name of input raster map

**output**=*name* **\[required\]**  
RGB output GeoTiff file

Name for output file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.out.rgb* is a GRASS GIS addon python script to export a RGB raster as GeoTiff and to return a SLD for the RGB composite.

## <span id="example">EXAMPLE</span>

<div class="code">

    r.out.rgb red=red green=green blue=blue output=rgb_output.tif 

</div>

## <span id="see-also">SEE ALSO</span>

*[r.out.gdal](r.out.gdal.html)*

## <span id="author">AUTHOR</span>

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [r.out.rgb source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/r.out.rgb) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/r.out.rgb))

Latest change: Tuesday Sep 15 13:05:08 2026 in commit: 19e20006b68394c6b666e757806410a1624b86b4

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
