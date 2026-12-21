<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***test.r3flow*** - Testing flow lines.

## KEYWORDS

[raster3d](raster3d.html), [unit test](topic_unit_test.html)

## SYNOPSIS

<div id="name">

**test.r3flow**  

</div>

**test.r3flow --help**  

<div id="synopsis">

**test.r3flow** **test**=*string* \[**coordinates**=*float*\[,*float*,...\]\] \[**input**=*name*\[,*name*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**test**=*string* **\[required\]**  
Select what is tested

Options: *interpolation, gradient*

**coordinates**=*float\[,*float*,...\]*  
x,y,z coordinates

**input**=*name\[,*name*,...\]*  
Name of input 3D raster map(s)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

Testing module for *r3.flow*.

## <span id="see-also">SEE ALSO</span>

*[r3.flow](r3.flow.html)*

## <span id="author">AUTHOR</span>

Anna Petrasova

## SOURCE CODE

Available at: [test.r3flow source code](https://github.com/OSGeo/grass/tree/main/raster3d/r3.flow) ([history](https://github.com/OSGeo/grass/commits/main/raster3d/r3.flow))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
