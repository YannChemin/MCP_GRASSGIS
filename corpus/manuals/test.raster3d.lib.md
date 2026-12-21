<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***test.raster3d.lib*** - Performs unit and integration tests for the raster3d library

## KEYWORDS

[raster3d](raster3d.html), [unit test](topic_unit_test.html)

## SYNOPSIS

<div id="name">

**test.raster3d.lib**  

</div>

**test.raster3d.lib --help**  

<div id="synopsis">

**test.raster3d.lib** \[-**ul**\] \[**unit**=*string*\] \[**depths**=*integer*\] \[**rows**=*integer*\] \[**cols**=*integer*\] \[**tile_size**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-u**  
Run all unit tests

**-l**  
Switch zip compression on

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

**unit**=*string*  
Choose the unit tests to run

Options: *coord, putget, large*

**depths**=*integer*  
The number of depths to be used for the large file put/get value test

Default: *20*

**rows**=*integer*  
The number of rows to be used for the large file put/get value test

Default: *5400*

**cols**=*integer*  
The number of columns to be used for the large file put/get value test

Default: *10800*

**tile_size**=*integer*  
The tile size in kilo bytes to be used for the large file put/get value test. Set the tile size to 2048 and the number of row\*cols\*depths \> 130000 to reproduce the tile rle error.

Default: *32*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*test.raster3d.lib* is a module dedicated for testing the raster 3d library functionality and to perform benchmark runs. This module is used by the testing framework to perform library tests.

## <span id="author">AUTHOR</span>

Sören Gebbert

## SOURCE CODE

Available at: [test.raster3d.lib source code](https://github.com/OSGeo/grass/tree/main/lib/raster3d/test) ([history](https://github.com/OSGeo/grass/commits/main/lib/raster3d/test))

Latest change: Wednesday Sep 30 02:22:22 2026 in commit: 0d3ba7078cbd36b771ea76d2d6af7867b001b0df

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
