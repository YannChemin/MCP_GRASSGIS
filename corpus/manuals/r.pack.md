<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.pack*** - Exports a raster map as GRASS specific archive file

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [copying](keywords.html#copying)

## SYNOPSIS

<div id="name">

**r.pack**  

</div>

**r.pack --help**  

<div id="synopsis">

**r.pack** \[-**c**\] **input**=*name* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Switch the compression off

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
Name of raster map to pack up

**output**=*name*  
Name for output file (default is \<input\>.pack)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.pack* collects raster map elements and support files and compressed them using *gzip* algorithm for copying. The resulting packed file can be afterwards unpacked within a GRASS session by *[r.unpack](r.unpack.html)*. Since the selected raster map is not exported but natively stored, the current region is not respected. Hence *r.pack* stores the entire raster map.

## <span id="notes">NOTES</span>

By default, the name of the pack file is determined from the **input** parameter. Optionally a different name can be given by **output** parameter. Currently only 2D raster maps are supported.

## <span id="example">EXAMPLE</span>

Pack up the entire raster map *aspect* into *aspect.pack* file:

<div class="code">

    r.pack input=aspect

</div>

The packed raster map file *aspect.pack* can afterwards be unpacked by

<div class="code">

    r.unpack input=aspect.pack

</div>

## <span id="see-also">SEE ALSO</span>

*[r.unpack](r.unpack.html), [r.in.gdal](r.in.gdal.html), [g.copy](g.copy.html), [r.proj](r.proj.html), [v.unpack](v.unpack.html)*

## <span id="authors">AUTHORS</span>

Original Bash script written by Hamish Bowman, Otago University, New Zealand  
Converted to Python and updated for GRASS 7 by Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [r.pack source code](https://github.com/OSGeo/grass/tree/main/scripts/r.pack) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.pack))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
