<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.bitpattern*** - Compares bit patterns with a raster map.

## KEYWORDS

[raster](raster.html), [algebra](topic_algebra.html)

## SYNOPSIS

<div id="name">

**r.bitpattern**  

</div>

**r.bitpattern --help**  

<div id="synopsis">

**r.bitpattern** **input**=*name* **output**=*name* **pattern**=*integer* **patval**=*integer* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**pattern**=*integer* **\[required\]**  
Bit pattern position(s)

**patval**=*integer* **\[required\]**  
Bit pattern value

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.bitpattern* performs bit pattern comparisons. The module can be used to pixelwise verify a satellite image for low quality pixels if a Quality Control Bit Index map is provided (e.g. as for MODIS sensor maps). The functionality is two-fold:

1.  define position: set bit(s) to 1 which shall match, then convert this position pattern to integer, set pattern= parameter with that integer value
2.  define pattern \*value\* which should be in that position: first bit pattern of value, convert to integer, set patval= parameter

If several bitpatterns have to be tested, the resulting maps can be used to exclude low quality pixels in the input satellite image using *r.mapcalc* (OR and NOT operators).

## <span id="example">EXAMPLE</span>

1.  Define position:

            xx xx 1x xx
            binary: 1000 -> integer: 8 -> pattern=8

2.  Define value:

            Ex.: We want to check for 0 in that position
            xx xx 0x xx
            binary: 0000 -> integer: 0 -> patval=0
            If value can be arbitrary (0/1), then assume 0 value

## <span id="see-also">SEE ALSO</span>

*[i.modis.qc](https://grass.osgeo.org/grass-stable/manuals/i.modis.qc.html), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## <span id="authors">AUTHORS</span>

Radim Blazek, Markus Neteler

## SOURCE CODE

Available at: [r.bitpattern source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.bitpattern) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.bitpattern))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
