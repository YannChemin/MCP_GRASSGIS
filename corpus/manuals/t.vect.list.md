<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.vect.list*** - Lists registered maps of a space time vector dataset.

## KEYWORDS

[temporal](temporal.html), [map management](topic_map_management.html), [vector](keywords.html#vector), [list](keywords.html#list), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.vect.list**  

</div>

**t.vect.list --help**  

<div id="synopsis">

**t.vect.list** \[-**u**\] **input**=*name* \[**order**=*string*\[,*string*,...\]\] \[**columns**=*string*\[,*string*,...\]\] \[**where**=*sql_query*\] \[**method**=*string*\] **format**=*name* \[**separator**=*character*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-u**  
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
Name of the input space time vector dataset

**order**=*string\[,*string*,...\]*  
Sort the space time dataset by category

Options: *id, name, layer, creator, mapset, temporal_type, creation_time, start_time, end_time, north, south, west, east, points, lines, boundaries, centroids, faces, kernels, primitives, nodes, areas, islands, holes, volumes*

Default: *start_time*

**columns**=*string\[,*string*,...\]*  
Columns to be printed to stdout

Options: *id, name, layer, creator, mapset, temporal_type, creation_time, start_time, end_time, north, south, west, east, points, lines, boundaries, centroids, faces, kernels, primitives, nodes, areas, islands, holes, volumes*

Default: *name,layer,mapset,start_time,end_time*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**method**=*string*  
Method used for data listing

Options: *cols, comma, delta, deltagaps, gran*

Default: *cols*

**format**=*name* **\[required\]**  
Output format

Options: *plain, line, json, yaml, csv*

Default: *plain*

**plain**: Plain text output

**line**: Comma separated list of map names

**json**: JSON (JavaScript Object Notation)

**yaml**: YAML (YAML Ain't Markup Language)

**csv**: CSV (Comma Separated Values)

**separator**=*character*  
Field separator character between the output columns

Special characters: pipe, comma, space, tab, newline

**output**=*name*  
Name for output file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#default-query" class="toc">Default query</a>
  - <a href="#using-method-option" class="toc">Using method option</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *t.vect.list* module provides the same functionality as [t.rast.list](t.rast.list.html), the only difference is the vector map layer metadata.

## <span id="example">EXAMPLE</span>

### <span id="default-query">Default query</span>

This example show a relative space time vector dataset with the first three maps with a range of years, instead the last five are valid only for one year:

<div class="code">

    t.vect.list shoreline@shoreline
    name|layer|mapset|start_time|end_time
    shoreline_1849_1873|None|shoreline|1849|1873
    shoreline_1925_1946|None|shoreline|1925|1946
    shoreline_1970_1988|None|shoreline|1970|1988
    shoreline_1997|None|shoreline|1997|None
    shoreline_1998|None|shoreline|1998|None
    shoreline_2003|None|shoreline|2003|None
    shoreline_2004|None|shoreline|2004|None
    shoreline_2009|None|shoreline|2009|None

</div>

### <span id="using-method-option">Using method option</span>

Method option is able to show vector in different way. By default *cols* value is used, the value *deltagaps* will print the delta between maps and also the gaps if they exist (like in this example).

<div class="code">

    t.vect.list method=deltagaps input=shoreline
    id|name|layer|mapset|start_time|end_time|interval_length|distance_from_begin
    shoreline_1849_1873@shoreline|shoreline_1849_1873|None|shoreline|1849|1873|24|0
    None|None|None|None|1873|1925|52|24
    shoreline_1925_1946@shoreline|shoreline_1925_1946|None|shoreline|1925|1946|21|76
    None|None|None|None|1946|1970|24|97
    shoreline_1970_1988@shoreline|shoreline_1970_1988|None|shoreline|1970|1988|18|121
    None|None|None|None|1988|1997|9|139
    shoreline_1997@shoreline|shoreline_1997|None|shoreline|1997|None|None|148
    None|None|None|None|1997|1998|1|148
    shoreline_1998@shoreline|shoreline_1998|None|shoreline|1998|None|None|149
    None|None|None|None|1998|2003|5|149
    shoreline_2003@shoreline|shoreline_2003|None|shoreline|2003|None|None|154
    None|None|None|None|2003|2004|1|154
    shoreline_2004@shoreline|shoreline_2004|None|shoreline|2004|None|None|155
    None|None|None|None|2004|2009|5|155
    shoreline_2009@shoreline|shoreline_2009|None|shoreline|2009|None|None|160

</div>

## <span id="see-also">SEE ALSO</span>

*[g.list](g.list.html), [t.create](t.create.html), [t.info](t.info.html), [t.list](t.list.html), [t.rast.list](t.rast.list.html), [t.rast3d.list](t.rast3d.list.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert

## SOURCE CODE

Available at: [t.vect.list source code](https://github.com/OSGeo/grass/tree/main/temporal/t.vect.list) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.vect.list))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
