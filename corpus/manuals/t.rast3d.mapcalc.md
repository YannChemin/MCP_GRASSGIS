<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast3d.mapcalc*** - Performs r3.mapcalc expressions on maps of sampled space time 3D raster datasets.

## KEYWORDS

[temporal](temporal.html), [algebra](topic_algebra.html), [raster3d](keywords.html#raster3d), [voxel](keywords.html#voxel), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rast3d.mapcalc**  

</div>

**t.rast3d.mapcalc --help**  

<div id="synopsis">

**t.rast3d.mapcalc** \[-**ns**\] **inputs**=*name*\[,*name*,...\] **expression**=*string* \[**method**=*name*\[,*name*,...\]\] **output**=*name* **basename**=*string* \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Register Null maps

**-s**  
Check the spatial topology of temporally related maps and process only spatially related maps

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

**inputs**=*name\[,*name*,...\]* **\[required\]**  
Name of the input space time raster3d datasets

**expression**=*string* **\[required\]**  
r3.mapcalc expression applied to each time step of the sampled data

**method**=*name\[,*name*,...\]*  
The method to be used for sampling the input dataset

Options: *start, during, overlap, contain, equal, follows, precedes*

Default: *during,overlap,contain,equal*

**output**=*name* **\[required\]**  
Name of the output space time raster3d dataset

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
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.rast3d.mapcalc* provides exact the same functionality as *t.rast.mapcalc*, but for space time 3D raster datasets. Please refer to [t.rast.mapcalc](t.rast.mapcalc.html) for documentation.

It is a simple wrapper for [r3.mapcalc](r3.mapcalc.html) enhanced with temporal functions.

## <span id="see-also">SEE ALSO</span>

*[t.rast.mapcalc](t.rast.mapcalc.html), [t.rast3d.algebra](t.rast3d.algebra.html), [r3.mapcalc](r3.mapcalc.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.rast3d.mapcalc source code](https://github.com/OSGeo/grass/tree/main/temporal/t.rast3d.mapcalc) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.rast3d.mapcalc))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
