<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.colors.contrastbrightness*** - Change the contrast/brightness of a raster.

## KEYWORDS

[raster](raster.html), [imagery](topic_imagery.html), [contrast](keywords.html#contrast), [brightness](keywords.html#brightness)

## SYNOPSIS

<div id="name">

**r.colors.contrastbrightness**  

</div>

**r.colors.contrastbrightness --help**  

<div id="synopsis">

**r.colors.contrastbrightness** **input**=*name* **output**=*name* **minimum**=*value* **maximum**=*value* **contrast**=*value* **brightness**=*value* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Raster map to change the contrast of.

**output**=*name* **\[required\]**  
Name for output raster map

**minimum**=*value* **\[required\]**  
Minimum input/output data value

**maximum**=*value* **\[required\]**  
Maximum input/output data value

**contrast**=*value* **\[required\]**  
Contrast (gain, 8bit=\>\[1.0-3.0\]

Default: *1.0*

**brightness**=*value* **\[required\]**  
Brightness (bias, 8bit=\>\[0.0-100.0\])

Default: *0.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.colors.contrastbrightness* module generates a contrasted version of the input raster map. The contrast is the gain of the affine transform, use values of 1.0-3.0 in case of an 8 bit image. The brightness is the bias of the affine transform, use values of 0.0-100.0 in case of an 8 bit image.

## <span id="examples">EXAMPLES</span>

Contrast enhancement of an 8-bit raster band This does nothing to the image:

<div class="code">

    r.colors.contrastbrightness min=0.0 max=255.0 contrast=1.0 brightness=0.0 input=myinraster output=myoutraster

</div>

This does change the contrast of the image:

<div class="code">

    r.colors.contrastbrightness min=0.0 max=255.0 contrast=3.0 brightness=0.0 input=myinraster output=myoutraster

</div>

This does change the brightness of the image:

<div class="code">

    r.colors.contrastbrightness min=0.0 max=255.0 contrast=1.0 brightness=100.0 input=myinraster output=myoutraster

</div>

## <span id="see-also">SEE ALSO</span>

*[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html), [v.colors](https://grass.osgeo.org/grass-stable/manuals/v.colors.html), [r3.colors](https://grass.osgeo.org/grass-stable/manuals/r3.colors.html), [r.cpt2grass](r.cpt2grass.html), [r.colors.matplotlib](r.colors.matplotlib.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, [JRC, Ispra, Italy](http://jrc.it/)

## SOURCE CODE

Available at: [r.colors.contrastbrightness source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.colors.contrastbrightness) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.colors.contrastbrightness))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
