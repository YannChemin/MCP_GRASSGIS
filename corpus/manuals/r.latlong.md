<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.latlong*** - Creates a latitude/longitude raster map.

## KEYWORDS

[raster](raster.html), [latitude](topic_latitude.html), [longitude](keywords.html#longitude), [projection](keywords.html#projection)

## SYNOPSIS

<div id="name">

**r.latlong**  

</div>

**r.latlong --help**  

<div id="synopsis">

**r.latlong** \[-**l**\] **input**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
Longitude output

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
Name for output latitude or longitude raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.latlong* creates a latitude (degree decimal) map, or longitude if the -l flag is used, from any map in any projection using PROJ library. This is an input to *r.sun* and *i.evapo.potrad*.

## <span id="notes">NOTES</span>

The PROJ [website](https://proj.org).

## <span id="todo">TODO</span>

Datum transform is not implemented, the same datum is taken as output.

## <span id="example">EXAMPLE</span>

<div class="code">

    g.region raster=elevation -p
    r.latlong input=elevation output=latitude

</div>

## <span id="see-also">SEE ALSO</span>

*[r.sun](r.sun.html), [r.sunhours](r.sunhours.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, International Rice Research Institute, The Philippines

## SOURCE CODE

Available at: [r.latlong source code](https://github.com/OSGeo/grass/tree/main/raster/r.latlong) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.latlong))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
