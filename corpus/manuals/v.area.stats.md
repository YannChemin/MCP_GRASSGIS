<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.area.stats*** - Populates attribute values from vector features.

## KEYWORDS

[vector](vector.html), [attribute table](topic_attribute_table.html), [database](keywords.html#database)

## SYNOPSIS

<div id="name">

**v.area.stats**  

</div>

**v.area.stats --help**  

<div id="synopsis">

**v.area.stats** \[-**get**\] **map**=*name* \[**layer**=*string*\] \[**output**=*name*\] \[**separator**=*character*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Print the stats in shell script style

**-e**  
Calculate extended statistics

**-t**  
Table output format instead of standard output format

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

**map**=*name* **\[required\]**  
Name of vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name (write to)

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**output**=*name*  
Name for output file (if omitted or "-" output to stdout)

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

</div>

## SOURCE CODE

Available at: [v.area.stats source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.area.stats) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.area.stats))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
