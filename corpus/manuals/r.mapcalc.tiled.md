<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.mapcalc.tiled*** - Runs r.mapcalc in parallel over tiles.

## KEYWORDS

[raster](raster.html), [algebra](topic_algebra.html), [tiling](keywords.html#tiling)

## SYNOPSIS

<div id="name">

**r.mapcalc.tiled**  

</div>

**r.mapcalc.tiled --help**  

<div id="synopsis">

**r.mapcalc.tiled** **expression**=*string* \[**output**=*name*\] \[**width**=*integer*\] \[**height**=*integer*\] **overlap**=*integer* \[**nprocs**=*integer*\] \[**processes**=*integer*\] \[**mapset_prefix**=*string*\] \[**patch_backend**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**expression**=*string* **\[required\]**  
Expression to send to r.mapcalc

**output**=*name*  
Name of raster output map resulting from expression

**width**=*integer*  
Width of tiles (columns)

**height**=*integer*  
Height of tiles (rows)

**overlap**=*integer* **\[required\]**  
Overlap of tiles

Default: *0*

**nprocs**=*integer*  
Number of r.mapcalc processes to run in parallel

Options: *1-*

**processes**=*integer*  
This option is obsolete and replaced by nprocs

Number of r.mapcalc processes to run in parallel, use nprocs option instead

Options: *1-*

**mapset_prefix**=*string*  
Mapset prefix

**patch_backend**=*string*  
Backend for patching computed tiles

If backend is not specified, original serial implementation with RasterRow is used

Options: *RasterRow, r.patch*

**RasterRow**: serial patching with PyGRASS RasterRow

**r.patch**: parallelized r.patch (with zero overlap only)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.mapcalc.tiled* cuts a raster input map into tiles and runs [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html) over these tiles before patching the result together into a single output raster map.

The user provides the map calculation **expression**. The output map name is automatically extracted from that expression by extracting the string before the '='. If the **expression** is more complex, the user can also provide the the output map name with the parameter **output**

Tiles can be defined with the **width**, **height** and **overlap** parameters. If no **width** and **height** is specified, they are automatically computed from the number of processes and current computational region (with GRASS GIS v8.2 and above). For example, 8 processes result in 8 tiles where the tile width is equal to the number of columns. If **nprocs** is higher than one, these tiles will be processed in parallel.

The **mapset_prefix** parameter ensures that the temporary mapsets created during the tiled processing have unique names. This is useful if the user runs *r.mapcalc.tiled* several times in parallel (e.g. in an HPC environment).

Option **patch_backend** can switch how the resulting tiles are merged. With **patch_backend=RasterRow** (default) the original [GridModule](https://grass.osgeo.org/grass-stable/manuals/libpython/pygrass.modules.grid.html) implementation is used. With **patch_backend=r.patch** module [r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html) is used with the number of cores specified with **nprocs**. This backend can only be used with 0 overlap.

## <span id="example">EXAMPLE</span>

Run **r.mapcalc** over tiles with size 1000x1000 using 4 parallel processes (North Carolina sample dataset):

<div class="code">

    g.region raster=ortho_2001_t792_1m
    r.mapcalc.tiled expression="bright_pixels = if(ortho_2001_t792_1m > 200, 1, 0)" \
       width=1000 height=1000 nprocs=4

</div>

## <span id="see-also">SEE ALSO</span>

[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)

## <span id="author">AUTHOR</span>

Moritz Lennert

## SOURCE CODE

Available at: [r.mapcalc.tiled source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.mapcalc.tiled) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.mapcalc.tiled))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
