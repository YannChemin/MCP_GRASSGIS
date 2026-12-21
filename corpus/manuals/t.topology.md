<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.topology*** - Lists temporal topology of a space time dataset.

## KEYWORDS

[temporal](temporal.html), [topology](topic_topology.html), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.topology**  

</div>

**t.topology --help**  

<div id="synopsis">

**t.topology** \[-**ms**\] **input**=*name* \[**type**=*name*\] \[**where**=*sql_query*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Print temporal topological relationships and exit

**-s**  
Print spatio-temporal topological relationships and exit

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
Name of the input space time dataset

**type**=*name*  
Type of the input space time dataset

Options: *strds, stvds, str3ds*

Default: *strds*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The module *t.topology* lists temporal relations of the maps in a space time dataset.

## <span id="example">EXAMPLE</span>

In order to obtain information about space time dataset topology, run:

<div class="code">

    t.topology tempmean_monthly@climate_2009_2012
     +-------------------- Basic information -------------------------------------+
     | Id: ........................ tempmean_monthly@climate_2009_2012
     | Name: ...................... tempmean_monthly
     | Mapset: .................... climate_2009_2012
     | Creator: ................... lucadelu
     | Temporal type: ............. absolute
     | Creation time: ............. 2014-11-28 10:40:55.060096
     | Modification time:.......... 2014-11-28 16:08:42.166628
     | Semantic type:.............. mean
     +-------------------- Temporal topology -------------------------------------+
     | Is subset of dataset: ...... False
     | Temporal topology is: ...... valid
     | Number of intervals: ....... 48
     | Invalid time stamps: ....... 0
     | Number of points: .......... 0
     | Number of gaps: ............ 0
     | Granularity: ............... 1 month
     +-------------------- Topological relations ---------------------------------+
     | Overlaps: .................. 0
     | Overlapped: ................ 0
     | Finishes: .................. 0
     | Started: ................... 0
     | Follows: ................... 47
     | Contains: .................. 0
     | Equal:...................... 0
     | Finished: .................. 0
     | Precedes: .................. 47
     | Starts: .................... 0
     | During: .................... 0
     +----------------------------------------------------------------------------+

</div>

## <span id="see-also">SEE ALSO</span>

*[t.create](t.create.html), [t.info](t.info.html)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.topology source code](https://github.com/OSGeo/grass/tree/main/temporal/t.topology) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.topology))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
