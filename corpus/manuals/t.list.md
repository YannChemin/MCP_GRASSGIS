<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.list*** - Lists space time datasets and maps registered in the temporal database.

## KEYWORDS

[temporal](temporal.html), [map management](topic_map_management.html), [list](keywords.html#list), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.list**  

</div>

**t.list --help**  

<div id="synopsis">

**t.list** \[-**c**\] \[**type**=*string*\[,*string*,...\]\] \[**temporaltype**=*name*\[,*name*,...\]\] \[**order**=*string*\[,*string*,...\]\] \[**columns**=*string*\[,*string*,...\]\] \[**where**=*sql_query*\] **format**=*name* \[**mapset**=*name*\[,*name*,...\]\] \[**separator**=*character*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Print the column names as first row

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

**type**=*string\[,*string*,...\]*  
Type of the space time dataset or map, default is strds

Options: *strds, str3ds, stvds, raster, raster_3d, vector*

Default: *strds*

**temporaltype**=*name\[,*name*,...\]*  
The temporal type of the space time dataset

Options: *absolute, relative*

Default: *absolute,relative*

**order**=*string\[,*string*,...\]*  
Sort the space time dataset by category

Columns number_of_maps and granularity only available for space time datasets

Options: *id, name, semantic_label, creator, mapset, number_of_maps, creation_time, start_time, end_time, interval, north, south, west, east, granularity*

Default: *id*

**columns**=*string\[,*string*,...\]*  
Columns to be printed to stdout

Columns number_of_maps and granularity only available for space time datasets

Options: *id, name, type, semantic_type, semantic_label, creator, mapset, number_of_maps, creation_time, start_time, end_time, north, south, west, east, granularity, all*

Default:

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**format**=*name* **\[required\]**  
Output format

Options: *plain, line, json, csv*

Default: *plain*

**plain**: Plain text output

**line**: Comma separated list of dataset names

**json**: JSON (JavaScript Object Notation)

**csv**: CSV (Comma Separated Values)

**mapset**=*name\[,*name*,...\]*  
Name of mapset (default: current search path)

Name of mapsets to list ('.' for current, '\*' for all mapsets)

**separator**=*character*  
Field separator character between the output columns

Special characters: pipe, comma, space, tab, newline

Default:

**output**=*name*  
Name for output file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.list* lists any dataset that is registered in the temporal database. Datasets are raster, 3D raster and vector maps as well as their corresponding space time datasets (STRDS, STR3DS and STVDS). The type of the dataset can be specified using the *type* option, default is STRDS. By default all datasets with relative and absolute time are listed. However, the user has the ability to specify a single temporal type with the *temporaltype* option. The user can define the columns that should be printed for each dataset and the order of the datasets. In addition a SQL WHERE statement can be specified to select a subset of the requested datasets.

## <span id="notes">NOTES</span>

The SQL *where* and *sort* expression will be applied for each temporal database that was found in accessible mapsets. Hence sorting works only on mapset basis.

Temporal databases stored in other mapsets can be used as long as they are in the user's current mapset search path (managed with [g.mapsets](g.mapsets.html)).

## <span id="examples">EXAMPLES</span>

Obtain the list of space time raster dataset(s):

<div class="code">

    t.list strds
    ----------------------------------------------
    Space time raster datasets with absolute time available in mapset <climate_2000_2012>:
    tempmean_monthly@climate_2000_2012

</div>

Obtain the list of space time raster datasets in a specific mapset (Note that the target mapset must be in the user's search path):

<div class="code">

    # strds in PERMANENT
    t.list strds where="mapset = 'PERMANENT'"
    ----------------------------------------------

    # strds in climate_2000_2012
    t.list strds where="mapset = 'climate_2000_2012'"
    ----------------------------------------------
    Space time raster datasets with absolute time available in mapset <climate_2000_2012>:
    precip_abs@climate_2000_2012
    precipitation@climate_2000_2012
    tempmean@climate_2000_2012

</div>

The *where* option can also be used to list the stds with a certain pattern in their name, i.e. as the pattern option in [g.list](g.list.html).

<div class="code">

    # strds whose name start with "precip"
    t.list type=strds where="name LIKE 'precip%'"
    ----------------------------------------------
    Space time raster datasets with absolute time available in mapset <climate_1970_2012>:
    precip_abs@climate_1970_2012
    precipitation@climate_1970_2012

</div>

The user can also obtain the list of time stamped raster maps. These maps might be registered in strds or not. The output of the following command can vary according to the accessible mapsets specified through [g.mapsets](g.mapsets.html).

<div class="code">

    t.list raster
    Time stamped raster maps with absolute time available in mapset <climate_2000_2012>:
    2009_01_tempmean@climate_2000_2012
    2009_02_tempmean@climate_2000_2012
    2009_03_tempmean@climate_2000_2012
    ...
    2012_10_tempmean@climate_2000_2012
    2012_11_tempmean@climate_2000_2012
    2012_12_tempmean@climate_2000_2012

</div>

## <span id="see-also">SEE ALSO</span>

*[g.list](g.list.html), [t.create](t.create.html), [t.info](t.info.html), [t.rast.list](t.rast.list.html), [t.rast3d.list](t.rast3d.list.html), [t.vect.list](t.vect.list.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.list source code](https://github.com/OSGeo/grass/tree/main/temporal/t.list) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.list))

Latest change: Wednesday Sep 23 07:12:03 2026 in commit: a3f2e913243e8e47a0fd373a21cab751d32e4f01

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
