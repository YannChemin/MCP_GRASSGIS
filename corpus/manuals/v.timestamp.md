<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.timestamp*** - Modifies a timestamp for a vector map.  
Print/add/remove a timestamp for a vector map.

## KEYWORDS

[vector](vector.html), [metadata](topic_metadata.html), [timestamp](keywords.html#timestamp), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**v.timestamp**  

</div>

**v.timestamp --help**  

<div id="synopsis">

**v.timestamp** **map**=*name* \[**layer**=*string*\] \[**date**=*timestamp*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**map**=*name* **\[required\]**  
Name of vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**date**=*timestamp*  
Datetime, datetime1/datetime2, or 'none' to remove

Format: '15 jan 1994' (absolute) or '2 years' (relative)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

This command has 2 modes of operation. If no **date** argument is supplied, then the current timestamp for the vector map is printed. If a date argument is specified, then the timestamp for the vector map is set to the specified date(s). See examples below.

See [TIMESTAMP FORMAT](r.timestamp.html#timestamp-format) description for details.

## <span id="notes">NOTES</span>

Strings containing spaces should be quoted. For specifying a range of time, the two timestamps should be separated by a forward slash. To remove the timestamp from a vector map, use **date=none**.

## <span id="examples">EXAMPLES</span>

Prints the timestamp for the "lidar" vector map. If there is no timestamp for "lidar", nothing is printed. If there is a timestamp, one or two time strings are printed, depending on if the timestamp for the map consists of a single date or two dates (ie start and end dates).

<div class="code">

    v.timestamp map=lidar

</div>

Sets the timestamp for "lidar" to the single date "15 sep 1987".

<div class="code">

    v.timestamp map=lidar date='15 sep 1987'

</div>

Sets the timestamp for "lidar" to have the start date "15 sep 1987" and the end date "20 feb 1988".

<div class="code">

    v.timestamp map=lidar date='15 sep 1987/20 feb 1988'

</div>

Removes the timestamp for the "lidar" vector map.

<div class="code">

    v.timestamp map=lidar date=none

</div>

## <span id="known-issues">KNOWN ISSUES</span>

Spaces in the timestamp value are required.

## <span id="see-also">SEE ALSO</span>

*[v.info](v.info.html), [r.timestamp](r.timestamp.html), [r3.timestamp](r3.timestamp.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S.Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [v.timestamp source code](https://github.com/OSGeo/grass/tree/main/vector/v.timestamp) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.timestamp))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
