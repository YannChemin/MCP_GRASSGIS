<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.what*** - Queries a vector map at given locations.

## KEYWORDS

[vector](vector.html), [querying](topic_querying.html), [position](keywords.html#position)

## SYNOPSIS

<div id="name">

**v.what**  

</div>

**v.what --help**  

<div id="synopsis">

**v.what** \[-**aidgjm**\] **map**=*name*\[,*name*,...\] \[**layer**=*string*\[,*string*,...\]\] \[**type**=*string*\[,*string*,...\]\] **coordinates**=*east,north* \[**distance**=*float*\] \[**columns**=*name*\[,*name*,...\]\] \[**format**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Print attribute information

**-i**  
Print attribute database connection information

**-d**  
Print topological information (debugging)

Prints internal information for topology debugging

**-g**  
Print the stats in shell script style \[deprecated\]

This flag is deprecated and will be removed in a future release. Use format=shell instead.

**-j**  
Print the stats in JSON \[deprecated\]

This flag is deprecated and will be removed in a future release. Use format=json instead.

**-m**  
Print multiple features for each map if they meet the criteria

For JSON, this places features under a "features" key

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

**map**=*name\[,*name*,...\]* **\[required\]**  
Name of vector map(s)

**layer**=*string\[,*string*,...\]*  
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid, area, face, kernel*

Default: *point,line,area,face*

**coordinates**=*east,north* **\[required\]**  
Coordinates for query

'-' for standard input

**distance**=*float*  
Query threshold distance

Default: *0*

**columns**=*name\[,*name*,...\]*  
Name of attribute column(s)

Default: all columns

**format**=*name*  
Output format

Options: *plain, shell, json*

**plain**: Plain text output

**shell**: shell script style output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.what* outputs the category number value(s) associated with user-specified location(s) in user-specified vector map layer(s). This module was derived from the *d.what.vect* module by removing all interactive code and modification of the output for easy parsing. Using the *-g* flag generates script-style output which is easily parsable.

## <span id="example">EXAMPLE</span>

North Carolina sample dataset example:

Query polygon at given position:

<div class="code">

    v.what zipcodes_wake coordinates=637502.25,221744.25

</div>

Find closest hospital to given position within given distance (search radius):

<div class="code">

    v.what hospitals coordinates=542690.4,204802.7 distance=2000000

</div>

## <span id="see-also">SEE ALSO</span>

*[d.what.rast](d.what.rast.html), [d.what.vect](d.what.vect.html), [v.rast.stats](v.rast.stats.html), [v.vect.stats](v.vect.stats.html), [v.what.rast](v.what.rast.html), [v.what.rast3](v.what.rast3.html), [v.what.vect](v.what.vect.html)*

## <span id="author">AUTHOR</span>

Trevor Wiens  
Edmonton, Alberta, Canada

## SOURCE CODE

Available at: [v.what source code](https://github.com/OSGeo/grass/tree/main/vector/v.what) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.what))

Latest change: Monday Nov 23 17:24:40 2026 in commit: 3c111629dc9f840f8b2766fe0a6bd946d37cfed1

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
