<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.strds.stats*** - Calculates univariate statistics from given space-time raster datasets based on a vector map

## KEYWORDS

[vector](vector.html), [temporal](topic_temporal.html), [statistics](keywords.html#statistics), [univariate statistics](keywords.html#univariate%20statistics), [querying](keywords.html#querying), [attribute table](keywords.html#attribute%20table), [time](keywords.html#time), [zonal statistics](keywords.html#zonal%20statistics)

## SYNOPSIS

<div id="name">

**v.strds.stats**  

</div>

**v.strds.stats --help**  

<div id="synopsis">

**v.strds.stats** **input**=*name* **strds**=*name*\[,*name*,...\] **output**=*name* \[**where**=*sql_query*\] \[**t_where**=*sql_query*\] \[**method**=*string*\[,*string*,...\]\] \[**percentile**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**output**=*name* **\[required\]**  
Name for output vector map

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**t_where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**method**=*string\[,*string*,...\]*  
The methods to use

Default: *number,minimum,maximum,range,average,stddev,variance,coeff_var,sum,first_quartile,median,third_quartile,percentile*

**percentile**=*integer*  
Percentile to calculate

Default: *90*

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

*v.strds.stats* calculates univariate statistics from given space-time raster datasets (STRDS) based on a vector map and uploads statistics to new attribute columns.

## <span id="notes">NOTES</span>

## <span id="examples">EXAMPLES</span>

<div class="code">

    v.strds.stats input=myvector strds=mystrds output=newvector

</div>

## <span id="see-also">SEE ALSO</span>

*[v.what.rast](https://grass.osgeo.org/grass-stable/manuals/v.what.rast.html), [t.vect.observe.strds](https://grass.osgeo.org/grass-stable/manuals/t.vect.observe.strds.html)*

## <span id="author">AUTHOR</span>

Luca Delucchi, Fondazione Edmund Mach

## SOURCE CODE

Available at: [v.strds.stats source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.strds.stats) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.strds.stats))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
