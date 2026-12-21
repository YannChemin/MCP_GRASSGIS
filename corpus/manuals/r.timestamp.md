<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.timestamp*** - Modifies a timestamp for a raster map.  
Print/add/remove a timestamp for a raster map.

## KEYWORDS

[raster](raster.html), [metadata](topic_metadata.html), [timestamp](keywords.html#timestamp), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**r.timestamp**  

</div>

**r.timestamp --help**  

<div id="synopsis">

**r.timestamp** **map**=*name* \[**date**=*timestamp*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of raster map

**date**=*timestamp*  
Datetime, datetime1/datetime2, or 'none' to remove

Format: '15 jan 1994' (absolute) or '2 years' (relative)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#timestamp-format" class="toc">TIMESTAMP FORMAT</a>
  - <a href="#absolute" class="toc">Absolute</a>
  - <a href="#relative" class="toc">Relative</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.timestamp* has two modes of operation. If no **date** argument is supplied, then the current timestamp for the raster map is printed. If a date argument is specified, then the timestamp for the raster map is set to the specified date(s). See examples below.

## <span id="notes">NOTES</span>

Strings containing spaces should be quoted. For specifying a range of time, the two timestamps should be separated by a forward slash. To remove the timestamp from a raster map, use **date=none**.

## <span id="timestamp-format">TIMESTAMP FORMAT</span>

The timestamp values must use the format as described in the *GRASS Datetime Library*. The source tree for this library should have a description of the format. For convenience, the formats are reproduced here:

There are two types of datetime values:

- *absolute* and
- *relative*.

Absolute values specify exact dates and/or times. Relative values specify a span of time.

### <span id="absolute">Absolute</span>

The general format for absolute values is:

<div class="code">

      day month year [bc] hour:minute:seconds timezone

             day is 1-31
             month is jan,feb,...,dec
             year is 4 digit year
             [bc] if present, indicates dates is BC
             hour is 0-23 (24 hour clock)
             minute is 0-59
             second is 0-59.9999 (fractions of second allowed)
             timezone is +hhmm or -hhmm (eg, -0600)

</div>

Some parts can be missing, for example

<div class="code">

             1994 [bc]
             Jan 1994 [bc]
             15 jan 1000 [bc]
             15 jan 1994 [bc] 10 [+0000]
             15 jan 1994 [bc] 10:00 [+0100]
             15 jan 1994 [bc] 10:00:23.34 [-0500]

</div>

### <span id="relative">Relative</span>

There are two types of relative datetime values, year-month and day-second. The formats are:

<div class="code">

             [-] # years # months
             [-] # days # hours # minutes # seconds

</div>

The words years, months, days, hours, minutes, seconds are literal words, and the \# are the numeric values. Examples:

<div class="code">

             2 years
             5 months
             2 years 5 months
             100 days
             15 hours 25 minutes 35.34 seconds
             100 days 25 minutes
             1000 hours 35.34 seconds

</div>

The following are *illegal* because it mixes year-month and day-second (because the number of days in a month or in a year vary):

<div class="code">

             3 months 15 days
             3 years 10 days

</div>

## <span id="examples">EXAMPLES</span>

Prints the timestamp for the "soils" raster map. If there is no timestamp for "soils", nothing is printed. If there is a timestamp, one or two time strings are printed, depending on if the timestamp for the map consists of a single date or two dates (ie start and end dates).

<div class="code">

    r.timestamp map=soils

</div>

Sets the timestamp for "soils" to the single date "15 sep 1987".

<div class="code">

    r.timestamp map=soils date='15 sep 1987'

</div>

Sets the timestamp for "soils" to have the start date "15 sep 1987" and the end date "20 feb 1988".

<div class="code">

    r.timestamp map=soils date='15 sep 1987/20 feb 1988'

</div>

Sets the timestamp for "soils" to have the start date "18 feb 2005 10:30:00" and the end date "20 jul 2007 20:30:00".

<div class="code">

    r.timestamp map=soils date='18 feb 2005 10:30:00/20 jul 2007 20:30:00'

</div>

Removes the timestamp for the "soils" raster map.

<div class="code">

    r.timestamp map=soils date=none

</div>

## <span id="known-issues">KNOWN ISSUES</span>

Spaces in the timestamp value are required.

## <span id="see-also">SEE ALSO</span>

*[r.info](r.info.html), [r3.timestamp](r3.timestamp.html), [v.timestamp](v.timestamp.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S.Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.timestamp source code](https://github.com/OSGeo/grass/tree/main/raster/r.timestamp) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.timestamp))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
