<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.gridatb*** - Exports GRASS raster map to GRIDATB.FOR map file (TOPMODEL).

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [output](keywords.html#output)

## SYNOPSIS

<div id="name">

**r.out.gridatb**  

</div>

**r.out.gridatb --help**  

<div id="synopsis">

**r.out.gridatb** **input**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name for output file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.out.gridatb* exports a GRASS raster map to GRIDATB.FOR map file (TOPMODEL)

## <span id="see-also">SEE ALSO</span>

*[r.topmodel](r.topmodel.html), [r.in.gridatb](r.in.gridatb.html)*

## <span id="author">AUTHOR</span>

Huidae Cho based on code from Keith Beven

## SOURCE CODE

Available at: [r.out.gridatb source code](https://github.com/OSGeo/grass/tree/main/raster/r.out.gridatb) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.out.gridatb))

Latest change: Wednesday Sep 02 22:29:57 2026 in commit: c1d26452e11fb2bc542ade2ec75a5366931109bc

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
