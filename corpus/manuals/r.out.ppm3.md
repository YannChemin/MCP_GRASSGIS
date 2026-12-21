<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.ppm3*** - Converts 3 GRASS raster layers (R,G,B) to a PPM image file.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [output](keywords.html#output)

## SYNOPSIS

<div id="name">

**r.out.ppm3**  

</div>

**r.out.ppm3 --help**  

<div id="synopsis">

**r.out.ppm3** \[-**c**\] **red**=*string* **green**=*string* **blue**=*string* **output**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Add comments to describe the region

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

**red**=*string* **\[required\]**  
Name of raster map to be used for \<red\>

**green**=*string* **\[required\]**  
Name of raster map to be used for \<green\>

**blue**=*string* **\[required\]**  
Name of raster map to be used for \<blue\>

**output**=*string* **\[required\]**  
Name for new PPM file. (use '-' for stdout)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**r.out.ppm3** converts 3 GRASS raster layers (R,G,B) to a PPM image file, using the current region.

This program converts a GRASS raster map to a PPM image file using the current region settings.

To get the full area and resolution of the raster map, run:

<div class="code">

    g.region raster=[mapname]

</div>

before running *r.out.ppm3*.

## <span id="notes">NOTES</span>

One pixel is written for each cell value, so if ew_res and ns_res differ, the aspect ratio of the resulting image will be off.

## <span id="see-also">SEE ALSO</span>

*[r.out.ppm](r.out.ppm.html),* *[r.in.gdal](r.in.gdal.html),* *[d.rgb](d.rgb.html)*

## <span id="author">AUTHOR</span>

Glynn Clements  
Based upon *r.out.ppm* and *d.rgb*.

## SOURCE CODE

Available at: [r.out.ppm3 source code](https://github.com/OSGeo/grass/tree/main/raster/r.out.ppm3) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.out.ppm3))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
