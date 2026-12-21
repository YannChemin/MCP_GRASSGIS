<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast3d.algebra*** - Apply temporal and spatial operations on space time 3D raster datasets using temporal 3D raster algebra.

## KEYWORDS

[temporal](temporal.html), [algebra](topic_algebra.html), [raster3d](keywords.html#raster3d), [voxel](keywords.html#voxel), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rast3d.algebra**  

</div>

**t.rast3d.algebra --help**  

<div id="synopsis">

**t.rast3d.algebra** \[-**sng**\] **expression**=*string* **basename**=*string* \[**nprocs**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Check the spatial topology of temporally related maps and process only spatially related maps

**-n**  
Register Null maps

**-g**  
Use granularity sampling instead of the temporal topology approach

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
Algebraic expression for temporal and spatial analysis of space time 3D raster datasets

**basename**=*string* **\[required\]**  
Basename of the new generated output maps

A numerical suffix separated by an underscore will be attached to create a unique identifier

**nprocs**=*integer*  
Number of r3.mapcalc processes to run in parallel

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.rast3d.algebra* performs temporal and spatial map algebra operations on space time 3D raster datasets (STR3DS) by using the temporal 3D raster algebra.

### <span id="notes">NOTES</span>

The module expects an **expression** as input parameter in the following form:

`"result = expression"`

The statement structure is exact the same as of *t.rast.algebra*, see [t.rast.algebra](t.rast.algebra.html) but allows four-dimensional indexing.

## <span id="see-also">SEE ALSO</span>

*[t.rast.algebra](t.rast.algebra.html), [t.rast3d.mapcalc](t.rast3d.mapcalc.html), [r.mapcalc](r.mapcalc.html), [t.vect.algebra](t.vect.algebra.html), [t.select](t.select.html)*

## <span id="authors">AUTHORS</span>

Thomas Leppelt, Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.rast3d.algebra source code](https://github.com/OSGeo/grass/tree/main/temporal/t.rast3d.algebra) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.rast3d.algebra))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
