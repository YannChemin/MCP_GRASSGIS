<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.out.dxf*** - Exports vector map to DXF file format.

## KEYWORDS

[vector](vector.html), [export](topic_export.html), [output](keywords.html#output), [DXF](keywords.html#DXF)

## SYNOPSIS

<div id="name">

**v.out.dxf**  

</div>

**v.out.dxf --help**  

<div id="synopsis">

**v.out.dxf** **input**=*name* \[**layer**=*string*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**output**=*name* **\[required\]**  
Name for DXF output file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The GRASS program *v.out.dxf* conversion program generates an ASCII DXF (AutoCAD) file from a GRASS vector. The output file is placed in the user's current working directory unless the user specifies a full pathname for the *output*.

## <span id="notes">NOTES</span>

DXF files output by AutoCAD have the suffix `.dxf`

## <span id="references">REFERENCES</span>

[AutoCad DXF](https://en.wikipedia.org/wiki/AutoCAD_DXF) (from Wikipedia, the free encyclopedia)

## <span id="see-also">SEE ALSO</span>

*[v.in.dxf](v.in.dxf.html)*

*[Introduction to GRASS vector map processing](vectorintro.html)*

## <span id="authors">AUTHORS</span>

Charles Ehlschlaeger, U.S. Army Construction Engineering Research Laboratory,  
wrote original *v.out.dxf* program in 4/89.

Update to GRASS 5.7 Radim Blazek, 10/2004

## SOURCE CODE

Available at: [v.out.dxf source code](https://github.com/OSGeo/grass/tree/main/vector/v.out.dxf) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.out.dxf))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
