<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.gridatb*** - Imports GRIDATB.FOR map file (TOPMODEL) into a GRASS raster map.

## KEYWORDS

[raster](raster.html), [import](topic_import.html)

## SYNOPSIS

<div id="name">

**r.in.gridatb**  

</div>

**r.in.gridatb --help**  

<div id="synopsis">

**r.in.gridatb** **input**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
GRIDATB i/o map file

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.gridatb* imports GRIDATB.FOR map file (TOPMODEL) into GRASS raster map.

## <span id="see-also">SEE ALSO</span>

*[r.topmodel](r.topmodel.html), [r.out.gridatb](r.out.gridatb.html)*

## <span id="author">AUTHOR</span>

Huidae Cho based on code from Keith Beven

## SOURCE CODE

Available at: [r.in.gridatb source code](https://github.com/OSGeo/grass/tree/main/raster/r.in.gridatb) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.in.gridatb))

Latest change: Wednesday Sep 02 22:29:57 2026 in commit: c1d26452e11fb2bc542ade2ec75a5366931109bc

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
