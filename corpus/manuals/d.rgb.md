<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***d.rgb*** - Displays three user-specified raster maps as red, green, and blue overlays in the active graphics frame.

## KEYWORDS

[display](display.html), [graphics](topic_graphics.html), [raster](keywords.html#raster), [RGB](keywords.html#RGB)

## SYNOPSIS

<div id="name">

**d.rgb**  

</div>

**d.rgb --help**  

<div id="synopsis">

**d.rgb** \[-**n**\] **red**=*name* **green**=*name* **blue**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Make null cells opaque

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
Name of raster map to be used for \<red\>

**green**=*name* **\[required\]**  
Name of raster map to be used for \<green\>

**blue**=*name* **\[required\]**  
Name of raster map to be used for \<blue\>

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*d.rgb* displays three user-specified raster maps as red, green, and blue overlays in the active graphics frame.

*RGB* stands for **red**, **green**, and **blue**. *d.rgb* visually combines three raster maps to form a color image. For each map, the corresponding component from the layer's color table is used (e.g. for the red layer, the red component is used, and so on). In general, the input raster maps should use a grey-scale color table.

## <span id="notes">NOTES</span>

*d.rgb* does not attempt to quantize the combined image into a fixed number of colors. Nor does it have an option to generate a composite layer (see *r.composite* for that). The image and raster maps will not display properly if the graphics device does not have a reasonable sampling of the RGB color-space.

If color quality of satellite image color composites seems to appear poor, run *[i.colors.enhance](i.colors.enhance.html)* on the selected satellite channels.

An alternative is the assignment of grey color tables to each band with *[r.colors](r.colors.html)*:

<div class="code">

    r.info -r image.1

    min=0
    max=255

    r.colors map=image.1 color=grey

    r.colors map=image.2 rast=image.1
    r.colors map=image.3 rast=image.1

</div>

To write out the color composite to a combined R/G/B raster maps, use *[r.composite](r.composite.html)*.

## <span id="example">EXAMPLE</span>

Visual color composite of a LANDSAT scene (North Carolina sample dataset):

<div class="code">

    g.region raster=lsat7_2002_10 -p
    d.rgb blue=lsat7_2002_10 green=lsat7_2002_20 red=lsat7_2002_30

</div>

<div style="margin: 10px" align="center">

<img src="d_rgb.png" data-border="0" alt="d.rgb example" />  
*Figure: Visual color composite of a LANDSAT scene (North Carolina sample dataset)*

</div>

## <span id="see-also">SEE ALSO</span>

*[d.colortable](d.colortable.html), [d.his](d.his.html), [r.blend](r.blend.html), [r.mapcalc](r.mapcalc.html), [r.colors](r.colors.html), [r.composite](r.composite.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [d.rgb source code](https://github.com/OSGeo/grass/tree/main/display/d.rgb) ([history](https://github.com/OSGeo/grass/commits/main/display/d.rgb))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Display index](display.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
