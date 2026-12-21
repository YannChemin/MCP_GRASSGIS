<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.patch*** - Patches multiple space time raster maps into a single raster map using r.patch.

## KEYWORDS

[temporal](temporal.html), [aggregation](topic_aggregation.html), [series](keywords.html#series), [raster](keywords.html#raster), [merge](keywords.html#merge), [patching](keywords.html#patching), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rast.patch**  

</div>

**t.rast.patch --help**  

<div id="synopsis">

**t.rast.patch** \[-**tzsv**\] **input**=*name* \[**where**=*sql_query*\] **output**=*name* \[**sort**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Do not assign the space time raster dataset start and end time to the output map

**-z**  
Use zero (0) for transparency instead of NULL

**-s**  
Do not create color and category files

**-v**  
Patch to virtual raster map (r.buildvrt)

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
Name of the input space time raster dataset

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**output**=*name* **\[required\]**  
Name for output raster map

**sort**=*string*  
Sort order (see sort parameter)

Options: *asc, desc*

Default: *desc*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

This module patches raster maps that have gaps in time with subsequent maps (within a space time raster dataset) using *r.patch* or **r.buildvrt**. Hence it is a wrapper for those two modules in the temporal domain.

By default *r.patch* is used to create a patched raster map. Especially for temporary data, using **r.buildvrt** for patching can be advantageous with regards to processing time and storage space. **r.buildvrt** creates a virtual raser map and is used when the **v-flag** is given. The **v-flag** excludes the **z-flag** (using zero (0) for transperancy) and **s-flag (do not create color and category files)**.

The input of this module is a single space time raster dataset, the output is a single raster map layer. A subset of the input space time raster dataset can be selected using the **where** option. The sorting of the raster map layer can be set using the **sort** option. Be aware that the sorting of the maps significantly influences the result of the patch. By default the maps are sorted by **desc** by the *start_time* so that the newest raster map is the first input map in **r.patch**/**r.buildvrt**.

Please note that the color table of the first input raster is used for the resulting map when the **v-flag** is used. Values in the resulting raster map that exeed the range of that first raster map will then be rendered on the screen like no data. In that case, please update the color table or the resulting map with **r.colors**

*t.rast.patch* is a simple wrapper for the raster module **r.patch** or **r.buildvrt**.

## <span id="example">EXAMPLE</span>

The example uses the North Carolina extra time series of MODIS Land Surface Temperature maps ([download](https://grass.osgeo.org/download/data/)). (The mapset has to be unzip in one of the North Carolina locations.)

Patching the MODIS Land Surface Temperature for 2016 (filling missing pixels by subsequent maps in the time series):

<div class="code">

    t.rast.patch input=LST_Day_monthly@modis_lst output=LST_Day_patched_2016 \
      where="start_time >= '2016-01' and start_time <= '2016-12'"
    r.info LST_Day_patched_2016

</div>

Patching the MODIS Land Surface Temperature for 2016 (filling missing pixels by subsequent maps in the time series) using a virtual mosaic (**r.buildvrt**):

<div class="code">

    t.rast.patch -v input=LST_Day_monthly@modis_lst output=LST_Day_patched_2016_vrt \
      where="start_time >= '2016-01' and start_time <= '2016-12'"
    # Assign a new color table that covers the entire range of the resulting map
    r.colors map=LST_Day_patched_2016_vrt color=grey
    r.info LST_Day_patched_2016_vrt

</div>

## <span id="see-also">SEE ALSO</span>

*[r.buildvrt](https://grass.osgeo.org/grass-stable/manuals/r.buildvrt.html), [r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html), [t.rast.series](https://grass.osgeo.org/grass-stable/manuals/t.rast.series.html), [t.create](https://grass.osgeo.org/grass-stable/manuals/t.create.html), [t.info](https://grass.osgeo.org/grass-stable/manuals/t.info.html), [t.merge](https://grass.osgeo.org/grass-stable/manuals/t.merge.html)*

[Temporal data processing Wiki](https://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## <span id="author">AUTHOR</span>

Anika Bettge, mundialis GmbH & Co. KG

## SOURCE CODE

Available at: [t.rast.patch source code](https://github.com/OSGeo/grass-addons/tree/src/temporal/t.rast.patch) ([history](https://github.com/OSGeo/grass-addons/commits/src/temporal/t.rast.patch))

Latest change: Friday Feb 20 18:45:23 2026 in commit: 97019d6b5166779ce787eb7767922c1a51ceb4ff

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
