<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast3d.list*** - Lists registered maps of a space time raster3d dataset.

## KEYWORDS

[temporal](temporal.html), [map management](topic_map_management.html), [list](keywords.html#list), [raster3d](keywords.html#raster3d), [voxel](keywords.html#voxel), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rast3d.list**  

</div>

**t.rast3d.list --help**  

<div id="synopsis">

**t.rast3d.list** \[-**s**\] **input**=*name* \[**order**=*string*\[,*string*,...\]\] \[**granule**=*string*\] \[**columns**=*string*\[,*string*,...\]\] \[**where**=*sql_query*\] \[**method**=*string*\] \[**separator**=*character*\] **format**=*name* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**order**=*string\[,*string*,...\]*  
Order the space time dataset by category

Options: *id, name, creator, mapset, temporal_type, creation_time, start_time, end_time, north, south, west, east, nsres, tbres, ewres, cols, rows, depths, number_of_cells, min, max*

**granule**=*string*  
The granule to be used for listing. The granule must be specified as string eg.: absolute time "1 months" or relative time "1"

**columns**=*string\[,*string*,...\]*  
Columns to be printed to stdout

Options: *id, name, creator, mapset, temporal_type, creation_time, start_time, end_time, north, south, west, east, nsres, tbres, ewres, cols, rows, depths, number_of_cells, min, max, interval_length, distance_from_begin*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**method**=*string*  
Method used for data listing

Options: *cols, comma, delta, deltagaps, gran*

Default: *cols*

**separator**=*character*  
Field separator character between the output columns

Special characters: pipe, comma, space, tab, newline

Default:

**format**=*name* **\[required\]**  
Output format

Options: *plain, line, json, yaml, csv*

Default: *plain*

**plain**: Plain text output

**line**: Comma separated list of map names

**json**: JSON (JavaScript Object Notation)

**yaml**: YAML (YAML Ain't Markup Language)

**csv**: CSV (Comma Separated Values)

**output**=*name*  
Name for output file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.rast3d.list* provides the same functionality as [t.rast.list](t.rast.list.html), the only difference is the 3D raster map layer metadata. Please refer to the manual page of [t.rast.list](t.rast.list.html).

## <span id="see-also">SEE ALSO</span>

*[t.rast.list](t.rast.list.html), [g.list](g.list.html), [t.create](t.create.html), [t.info](t.info.html), [t.list](t.list.html), [t.vect.list](t.vect.list.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.rast3d.list source code](https://github.com/OSGeo/grass/tree/main/temporal/t.rast3d.list) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.rast3d.list))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
