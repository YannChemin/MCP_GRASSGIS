<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast3d.extract*** - Extracts a subset of a space time 3D raster dataset.

## KEYWORDS

[temporal](temporal.html), [extract](topic_extract.html), [raster3d](keywords.html#raster3d), [voxel](keywords.html#voxel), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rast3d.extract**  

</div>

**t.rast3d.extract --help**  

<div id="synopsis">

**t.rast3d.extract** \[-**n**\] **input**=*name* \[**where**=*sql_query*\] \[**expression**=*string*\] **output**=*name* \[**basename**=*string*\] \[**suffix**=*name*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Register Null maps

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
Name of the input space time raster3d dataset

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**expression**=*string*  
The r3.mapcalc expression assigned to all extracted 3D raster maps

**output**=*name* **\[required\]**  
Name of the output space time raster3d dataset

**basename**=*string*  
Basename of the new generated 3D raster maps

**suffix**=*name*  
Suffix to add at basename: set 'gran' for granularity, 'time' for the full time format, 'num' for numerical suffix with a specific number of digits (default %%05)

Default: *gran*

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

*t.rast3d.extract* is used to extract a subset of a space time 3D raster dataset and to store that subset in a different space time 3D raster dataset. It has exactly the same functionality as [t.rast.extract](t.rast.extract.html). The only difference is the that this module works on STR3DS and 3D raster maps.

Please refer to [t.rast.extract](t.rast.extract.html) for documentation and examples.

## <span id="see-also">SEE ALSO</span>

*[t.rast.extract](t.rast.extract.html), [t.create](t.create.html), [t.info](t.info.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.rast3d.extract source code](https://github.com/OSGeo/grass/tree/main/temporal/t.rast3d.extract) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.rast3d.extract))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
