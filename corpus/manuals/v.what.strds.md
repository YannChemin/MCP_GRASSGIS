<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.what.strds*** - Uploads space time raster dataset values at positions of vector points to the table.

## KEYWORDS

[vector](vector.html), [temporal](topic_temporal.html), [sampling](keywords.html#sampling), [position](keywords.html#position), [querying](keywords.html#querying), [attribute table](keywords.html#attribute%20table), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**v.what.strds**  

</div>

**v.what.strds --help**  

<div id="synopsis">

**v.what.strds** \[-**u**\] **input**=*name* **strds**=*name*\[,*name*,...\] \[**output**=*name*\] \[**where**=*sql_query*\] \[**t_where**=*sql_query*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-u**  
Update attribute table of input vector map

Instead of creating a new vector map update the attribute table with value(s)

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
Name of input vector map

Or data source for direct OGR access

**strds**=*name\[,*name*,...\]* **\[required\]**  
Name of the input space time raster datasets

**output**=*name*  
Name for output vector map

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**t_where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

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

*v.what.strds* retrieves raster values from a given space-time raster datasets (STRDS) using a point vector map.

## <span id="notes">NOTES</span>

TBD.

## <span id="examples">EXAMPLES</span>

<div class="code">

    v.what.strds input=mypoints strds=mystrds output=newvector

</div>

## <span id="see-also">SEE ALSO</span>

*[v.what.rast](v.what.rast.html), [t.vect.observe.strds](t.vect.observe.strds.html)*

## <span id="author">AUTHOR</span>

Luca Delucchi

## SOURCE CODE

Available at: [v.what.strds source code](https://github.com/OSGeo/grass/tree/main/scripts/v.what.strds) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.what.strds))

Latest change: Saturday Oct 10 18:06:57 2026 in commit: 8f7506115d6125bf18f9edd87a39d4b7cbee59b7

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
