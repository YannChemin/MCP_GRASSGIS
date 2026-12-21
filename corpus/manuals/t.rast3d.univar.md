<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast3d.univar*** - Calculates univariate statistics from the non-null cells for each registered 3D raster map of a space time 3D raster dataset.

## KEYWORDS

[temporal](temporal.html), [statistics](topic_statistics.html), [raster3d](keywords.html#raster3d), [voxel](keywords.html#voxel), [time](keywords.html#time), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**t.rast3d.univar**  

</div>

**t.rast3d.univar --help**  

<div id="synopsis">

**t.rast3d.univar** \[-**es**\] **input**=*name* \[**zones**=*name*\] \[**nprocs**=*integer*\] \[**output**=*name*\] \[**percentile**=*float*\[,*float*,...\]\] \[**where**=*sql_query*\] \[**region_relation**=*string*\] \[**separator**=*character*\] **format**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Calculate extended statistics

**-s**  
Suppress printing of column names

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

**zones**=*name*  
Raster map with zones to compute statistics for

3D raster map with zones

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**output**=*name*  
Name for output file

**percentile**=*float\[,*float*,...\]*  
Percentile to calculate (requires extended statistics flag)

Options: *0-100*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**region_relation**=*string*  
Process only maps with this spatial relation to the current computational region

Options: *overlaps, contains, is_contained*

**separator**=*character*  
Field separator character between the output columns

Special characters: pipe, comma, space, tab, newline

Default:

**format**=*name* **\[required\]**  
Output format

Options: *plain, json, csv*

Default: *plain*

**plain**: Plain text output

**json**: JSON (JavaScript Object Notation)

**csv**: CSV (Comma Separated Values)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.rast3d.univar* provides the same functionality as [t.rast.univar](t.rast.univar.html), the only difference is the 3D raster map layer metadata. Please refer to the manual page of [t.rast.univar](t.rast.univar.html) for documentation and examples.

## <span id="see-also">SEE ALSO</span>

*[t.rast.univar](t.rast.univar.html), [t.create](t.create.html), [t.info](t.info.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture  
Stefan Blumentrath (support for zones)

## SOURCE CODE

Available at: [t.rast3d.univar source code](https://github.com/OSGeo/grass/tree/main/temporal/t.rast3d.univar) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.rast3d.univar))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
