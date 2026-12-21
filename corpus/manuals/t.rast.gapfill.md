<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.gapfill*** - Replaces gaps in a space time raster dataset with interpolated raster maps.

## KEYWORDS

[temporal](temporal.html), [interpolation](topic_interpolation.html), [raster](keywords.html#raster), [time](keywords.html#time), [no-data filling](keywords.html#no-data%20filling)

## SYNOPSIS

<div id="name">

**t.rast.gapfill**  

</div>

**t.rast.gapfill --help**  

<div id="synopsis">

**t.rast.gapfill** \[-**t**\] **input**=*name* \[**where**=*sql_query*\] **basename**=*string* \[**suffix**=*name*\] \[**nprocs**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Assign the space time raster dataset start and end time to the output map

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

**basename**=*string* **\[required\]**  
Basename of the new generated output maps

A numerical suffix separated by an underscore will be attached to create a unique identifier

**suffix**=*name*  
Suffix to add at basename: set 'gran' for granularity, 'time' for the full time format, 'num' for numerical suffix with a specific number of digits (default %%05)

Default: *gran*

**nprocs**=*integer*  
Number of interpolation processes to run in parallel

Default: *1*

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

*t.rast.gapfill* fills temporal gaps in space time raster datasets using linear interpolation. Temporal all gaps will be detected in the input space time raster dataset automatically. The predecessor and successor maps of the gaps will be identified and used to linear interpolate the raster map between them.

## <span id="notes">NOTES</span>

This module uses [r.series.interp](r.series.interp.html) to perform the interpolation for each gap independently. Hence several interpolation processes can be run in parallel.

Each gap is re-sampled by the space time raster dataset granularity. Therefore several time stamped raster map layers will be interpolated if the gap is larger than the STRDS granularity.

## <span id="examples">EXAMPLES</span>

In this example we will create 3 raster maps and register them in the temporal database an then in the newly created space time raster dataset. There are gaps of one and two day size between the raster maps. The values of the maps are chosen so that the interpolated values can be estimated. We expect one map with a value of 2 for the first gap and two maps (values 3.666 and 4.333) for the second gap after interpolation.

<div class="code">

    r.mapcalc expression="map1 = 1"
    r.mapcalc expression="map2 = 3"
    r.mapcalc expression="map3 = 5"

    t.register type=raster maps=map1 start=2012-08-20 end=2012-08-21
    t.register type=raster maps=map2 start=2012-08-22 end=2012-08-23
    t.register type=raster maps=map3 start=2012-08-25 end=2012-08-26

    t.create type=strds temporaltype=absolute \
             output=precipitation_daily \
             title="Daily precipitation" \
             description="Test dataset with daily precipitation"

    t.register type=raster input=precipitation_daily maps=map1,map2,map3

    # the output shows three missing maps
    t.rast.list input=precipitation_daily columns=name,start_time,min,max

    name|start_time|min|max
    map1|2012-08-20 00:00:00|1.0|1.0
    map2|2012-08-22 00:00:00|3.0|3.0
    map3|2012-08-25 00:00:00|5.0|5.0


    t.rast.list input=precipitation_daily method=deltagaps

    id|name|mapset|start_time|end_time|interval_length|distance_from_begin
    map1@PERMANENT|map1|PERMANENT|2012-08-20 00:00:00|2012-08-21 00:00:00|1.0|0.0
    None|None|None|2012-08-21 00:00:00|2012-08-22 00:00:00|1.0|1.0
    map2@PERMANENT|map2|PERMANENT|2012-08-22 00:00:00|2012-08-23 00:00:00|1.0|2.0
    None|None|None|2012-08-23 00:00:00|2012-08-25 00:00:00|2.0|3.0
    map3@PERMANENT|map3|PERMANENT|2012-08-25 00:00:00|2012-08-26 00:00:00|1.0|5.0

    t.rast.gapfill input=precipitation_daily basename=gap

    t.rast.list input=precipitation_daily columns=name,start_time,min,max

    name|start_time|min|max
    map1|2012-08-20 00:00:00|1.0|1.0
    gap_6_1|2012-08-21 00:00:00|2.0|2.0
    map2|2012-08-22 00:00:00|3.0|3.0
    gap_7_1|2012-08-23 00:00:00|3.666667|3.666667
    gap_7_2|2012-08-24 00:00:00|4.333333|4.333333
    map3|2012-08-25 00:00:00|5.0|5.0

</div>

## <span id="see-also">SEE ALSO</span>

*[r.series.interp](r.series.interp.html), [t.create](t.create.html), [t.info](t.info.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.rast.gapfill source code](https://github.com/OSGeo/grass/tree/main/temporal/t.rast.gapfill) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.rast.gapfill))

Latest change: Friday Sep 18 14:48:08 2026 in commit: 08f30e8994dcce1437d4d295cf9d7cdbf8ad9094

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
