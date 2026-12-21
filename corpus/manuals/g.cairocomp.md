<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.cairocomp*** - Overlays multiple X Pixmaps.

## KEYWORDS

[general](general.html), [display](topic_display.html)

## SYNOPSIS

<div id="name">

**g.cairocomp**  

</div>

**g.cairocomp --help**  

<div id="synopsis">

**g.cairocomp** \[-**d**\] **input**=*name*\[,*name*,...\] **output**=*name* \[**visual**=*integer*\] \[**screen**=*integer*\] \[**opacity**=*float*\[,*float*,...\]\] **width**=*integer* **height**=*integer* \[**bgcolor**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Do not composite; just delete input Pixmaps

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

**input**=*name\[,*name*,...\]* **\[required\]**  
Name of input file(s)

**output**=*name* **\[required\]**  
Name for output file

**visual**=*integer*  
Output Visual XID

**screen**=*integer*  
Output screen

**opacity**=*float\[,*float*,...\]*  
Layer opacities

**width**=*integer* **\[required\]**  
Image width

**height**=*integer* **\[required\]**  
Image height

**bgcolor**=*name*  
Background color (R:G:B:A)

Either a standard color name or R:G:B triplet

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.cairocomp* isn't meant for end users.

*g.cairocomp* is similar to *[g.pnmcomp](g.pnmcomp.html)*, except that it works with X Pixmaps instead of PNM files.

## <span id="see-also">SEE ALSO</span>

*[g.pnmcomp](g.pnmcomp.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [g.cairocomp source code](https://github.com/OSGeo/grass/tree/main/general/g.cairocomp) ([history](https://github.com/OSGeo/grass/commits/main/general/g.cairocomp))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
