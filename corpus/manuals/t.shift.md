<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.shift*** - Shifts temporally the maps of a space time dataset.

## KEYWORDS

[temporal](temporal.html), [time management](topic_time_management.html), [shift](keywords.html#shift), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.shift**  

</div>

**t.shift --help**  

<div id="synopsis">

**t.shift** **input**=*name* \[**type**=*name*\] **granularity**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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
Name of an existing space time dataset

**type**=*name*  
Type of the input space time dataset

Options: *strds, stvds, str3ds*

Default: *strds*

**granularity**=*string* **\[required\]**  
Shift granularity

Format absolute time: "x years, x months, x weeks, x days, x hours, x minutes, x seconds", relative time is of type integer

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.shift* is designed to temporally shift all registered maps in a space time dataset with a user defined granularity. Raster, 3D raster and vector space time datasets are supported.

The format of the absolute time granularity is "number unit". Number is an integer, unit is the temporal unit that can be one of year(s), month(s), week(s), day(s), hour(s), minute(s) or second(s).

The granularity in case of relative time is an integer. The temporal unit is the unit of the space time dataset and can not be modified.

## <span id="notes">NOTES</span>

Be careful when shifting space time datasets with absolute time. The temporal granularity may change if you shift a space time dataset with a unit that is different from the space time dataset granularity. Be aware that the shifting with months and years may result in incorrect days per month. Shifting the date 20012-03-31 with a granularity of one month will result in 2012-04-31 which is incorrect. In this case an error will raise and the shifting will not performed for the whole dataset.

You can use the extraction module to shift only a subset of maps from a space time dataset. Be aware that the shifting of maps affect all space time datasets in which they are registered.

## <span id="example">EXAMPLE</span>

We create 6 raster maps and register them in a space time raster dataset using an increment of one day. Then we shift the time intervals with a granularity of 12 hours.

<div class="code">

    r.mapcalc expression="prec_1 = rand(0, 550)"
    r.mapcalc expression="prec_2 = rand(0, 450)"
    r.mapcalc expression="prec_3 = rand(0, 320)"
    r.mapcalc expression="prec_4 = rand(0, 510)"
    r.mapcalc expression="prec_5 = rand(0, 300)"
    r.mapcalc expression="prec_6 = rand(0, 650)"

    t.create type=strds temporaltype=absolute \
             output=precipitation_daily \
             title="Daily precipitation" \
             description="Test dataset with daily precipitation"

    t.register -i type=raster input=precipitation_daily \
               maps=prec_1,prec_2,prec_3,prec_4,prec_5,prec_6 \
               start=2012-01-01 increment="1 day"

    t.info type=strds input=precipitation_daily

     +-------------------- Space Time Raster Dataset -----------------------------+
     |                                                                            |
     +-------------------- Basic information -------------------------------------+
     | Id: ........................ precipitation_daily@PERMANENT
     | Name: ...................... precipitation_daily
     | Mapset: .................... PERMANENT
     | Creator: ................... soeren
     | Temporal type: ............. absolute
     | Creation time: ............. 2014-11-23 19:20:26.004855
     | Modification time:.......... 2014-11-23 19:20:26.471536
     | Semantic type:.............. mean
     +-------------------- Absolute time -----------------------------------------+
     | Start time:................. 2012-01-01 00:00:00
     | End time:................... 2012-01-07 00:00:00
     | Granularity:................ 1 day
     | Temporal type of maps:...... interval
     +-------------------- Spatial extent ----------------------------------------+
     | North:...................... 80.0
     | South:...................... 0.0
     | East:.. .................... 120.0
     | West:....................... 0.0
     | Top:........................ 0.0
     | Bottom:..................... 0.0
     +-------------------- Metadata information ----------------------------------+
     | Raster register table:...... raster_map_register_882043e9afaa4e60b845aceb1a1fee2c
     | North-South resolution min:. 10.0
     | North-South resolution max:. 10.0
     | East-west resolution min:... 10.0
     | East-west resolution max:... 10.0
     | Minimum value min:.......... 0.0
     | Minimum value max:.......... 16.0
     | Maximum value min:.......... 297.0
     | Maximum value max:.......... 647.0
     | Aggregation type:........... None
     | Number of registered maps:.. 6
     |
     | Title:
     | Daily precipitation
     | Description:
     | Test dataset with daily precipitation
     | Command history:
     | # 2014-11-23 19:20:26
     | t.create type="strds" temporaltype="absolute"
     |     output="precipitation_daily" title="Daily precipitation"
     |     description="Test dataset with daily precipitation"
     | # 2014-11-23 19:20:26
     | t.register -i type="rast" input="precipitation_daily"
     |     maps="prec_1,prec_2,prec_3,prec_4,prec_5,prec_6" start="2012-01-01"
     |     increment="1 day"
     |
     +----------------------------------------------------------------------------+

    t.rast.list input=precipitation_daily

    name|mapset|start_time|end_time
    prec_1|PERMANENT|2012-01-01 00:00:00|2012-01-02 00:00:00
    prec_2|PERMANENT|2012-01-02 00:00:00|2012-01-03 00:00:00
    prec_3|PERMANENT|2012-01-03 00:00:00|2012-01-04 00:00:00
    prec_4|PERMANENT|2012-01-04 00:00:00|2012-01-05 00:00:00
    prec_5|PERMANENT|2012-01-05 00:00:00|2012-01-06 00:00:00
    prec_6|PERMANENT|2012-01-06 00:00:00|2012-01-07 00:00:00


    t.shift type=strds input=precipitation_daily granularity="12 hours"

    t.info type=strds input=precipitation_daily

     +-------------------- Space Time Raster Dataset -----------------------------+
     |                                                                            |
     +-------------------- Basic information -------------------------------------+
     | Id: ........................ precipitation_daily@PERMANENT
     | Name: ...................... precipitation_daily
     | Mapset: .................... PERMANENT
     | Creator: ................... soeren
     | Temporal type: ............. absolute
     | Creation time: ............. 2014-11-23 19:20:26.004855
     | Modification time:.......... 2014-11-23 19:21:08.240018
     | Semantic type:.............. mean
     +-------------------- Absolute time -----------------------------------------+
     | Start time:................. 2012-01-01 12:00:00
     | End time:................... 2012-01-07 12:00:00
     | Granularity:................ 24 hours
     | Temporal type of maps:...... interval
     +-------------------- Spatial extent ----------------------------------------+
     | North:...................... 80.0
     | South:...................... 0.0
     | East:.. .................... 120.0
     | West:....................... 0.0
     | Top:........................ 0.0
     | Bottom:..................... 0.0
     +-------------------- Metadata information ----------------------------------+
     | Raster register table:...... raster_map_register_882043e9afaa4e60b845aceb1a1fee2c
     | North-South resolution min:. 10.0
     | North-South resolution max:. 10.0
     | East-west resolution min:... 10.0
     | East-west resolution max:... 10.0
     | Minimum value min:.......... 0.0
     | Minimum value max:.......... 16.0
     | Maximum value min:.......... 297.0
     | Maximum value max:.......... 647.0
     | Aggregation type:........... None
     | Number of registered maps:.. 6
     |
     | Title:
     | Daily precipitation
     | Description:
     | Test dataset with daily precipitation
     | Command history:
     | # 2014-11-23 19:20:26
     | t.create type="strds" temporaltype="absolute"
     |     output="precipitation_daily" title="Daily precipitation"
     |     description="Test dataset with daily precipitation"
     | # 2014-11-23 19:20:26
     | t.register -i type="rast" input="precipitation_daily"
     |     maps="prec_1,prec_2,prec_3,prec_4,prec_5,prec_6" start="2012-01-01"
     |     increment="1 day"
     | # 2014-11-23 19:21:08
     | t.shift type="strds" input="precipitation_daily"
     |     granularity="12 hours"
     |
     +----------------------------------------------------------------------------+


    t.rast.list input=precipitation_daily

    name|mapset|start_time|end_time
    prec_1|PERMANENT|2012-01-01 12:00:00|2012-01-02 12:00:00
    prec_2|PERMANENT|2012-01-02 12:00:00|2012-01-03 12:00:00
    prec_3|PERMANENT|2012-01-03 12:00:00|2012-01-04 12:00:00
    prec_4|PERMANENT|2012-01-04 12:00:00|2012-01-05 12:00:00
    prec_5|PERMANENT|2012-01-05 12:00:00|2012-01-06 12:00:00
    prec_6|PERMANENT|2012-01-06 12:00:00|2012-01-07 12:00:00

</div>

## <span id="see-also">SEE ALSO</span>

*[t.create](t.create.html), [t.register](t.register.html), [t.snap](t.snap.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.shift source code](https://github.com/OSGeo/grass/tree/main/temporal/t.shift) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.shift))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
