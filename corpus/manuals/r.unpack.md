<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.unpack*** - Imports a GRASS specific raster archive file (packed with r.pack) as a raster map

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [copying](keywords.html#copying)

## SYNOPSIS

<div id="name">

**r.unpack**  

</div>

**r.unpack --help**  

<div id="synopsis">

**r.unpack** \[-**op**\] **input**=*name.pack* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-o**  
Override projection check (use current projects's CRS)

Assume that the dataset has same coordinate reference system as the current project

**-p**  
Print projection information of input pack file and exit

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

**input**=*name.pack* **\[required\]**  
Name of input pack file

**output**=*name*  
Name for output raster map (default: taken from input file internals)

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

*r.unpack* allows unpacking raster maps packed by *[r.pack](r.pack.html)*.

## <span id="notes">NOTES</span>

Name of the raster map is determined by default from pack file internals. Optionally the name can be given by **output** parameter. Currently only 2D raster maps are supported.

## <span id="example">EXAMPLE</span>

Pack up raster map *aspect* into *aspect.pack* file.

<div class="code">

    r.pack input=aspect

</div>

the raster map can be afterwards unpacked by

<div class="code">

    r.unpack input=aspect.pack

</div>

## <span id="see-also">SEE ALSO</span>

*[r.pack](r.pack.html), [r.in.gdal](r.in.gdal.html), [v.pack](v.pack.html)*

## <span id="authors">AUTHORS</span>

Original Bash script written by Hamish Bowman, Otago University, New Zealand as GRASS AddOns  
Converted to Python and updated for GRASS 7 by Martin Landa, CTU in Prague, Czech Republic

## SOURCE CODE

Available at: [r.unpack source code](https://github.com/OSGeo/grass/tree/main/scripts/r.unpack) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.unpack))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
