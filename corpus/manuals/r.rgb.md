<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.rgb*** - Splits a raster map into red, green and blue maps.

## KEYWORDS

[raster](raster.html), [RGB](topic_RGB.html), [separate](keywords.html#separate), [split](keywords.html#split)

## SYNOPSIS

<div id="name">

**r.rgb**  

</div>

**r.rgb --help**  

<div id="synopsis">

**r.rgb** **input**=*name* \[**red**=*name*\] \[**green**=*name*\] \[**blue**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**red**=*name*  
Red channel raster map name

**green**=*name*  
Green channel raster map name

**blue**=*name*  
Blue channel raster map name

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.rgb* generates separate red, green and blue maps from a raster map and its associated color table (grey255).

## <span id="example">EXAMPLE</span>

<div class="code">

    g.region raster=elevation -p
    r.rgb input=elevation red=elevation.r green=elevation.g blue=elevation.b

</div>

In this case *r.rgb* produces in the current mapset three new raster maps - 'elevation.r', 'elevation.g', 'elevation.b'.

![](r_rgb_elevation.png)  

## <span id="see-also">SEE ALSO</span>

*[r.composite](r.composite.html), [r.blend](r.blend.html), [r.colors](r.colors.html), [r.mapcalc](r.mapcalc.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.rgb source code](https://github.com/OSGeo/grass/tree/main/scripts/r.rgb) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.rgb))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
