<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.null*** - Manages NULL-values of a given space time raster dataset.

## KEYWORDS

[temporal](temporal.html), [raster](topic_raster.html), [null data](keywords.html#null%20data), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**t.rast.null**  

</div>

**t.rast.null --help**  

<div id="synopsis">

**t.rast.null** **input**=*name* \[**setnull**=*string*\[,*string*,...\]\] \[**null**=*float*\] \[**where**=*sql_query*\] \[**nprocs**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of the input space time raster dataset

**setnull**=*string\[,*string*,...\]*  
List of cell values to be set to NULL

**null**=*float*  
The value to replace the null value by

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**nprocs**=*integer*  
Number of r.null processes to run in parallel

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

***t.rast.null*** manages NULL-values of the input space time raster dataset.

The **setnull** parameter is used to specify values in the ranges to be set to NULL. A range is either a single value (e.g., 5.3), or a pair of values (e.g., 4.76-34.56). Existing NULL-values are left NULL, unless the null argument is requested.

The **null** parameter eliminates the NULL value and replaces it with the given value. This argument is applied only to existing NULL values, and not to the NULLs created by the **setnull** argument.

## <span id="examples">EXAMPLES</span>

Set specific values (0,-1 and -2) of a space time raster dataset to NULL:

<div class="code">

        t.rast.null input=MY_INPUT_DATASET setnull=0,-1,-2

</div>

## <span id="see-also">SEE ALSO</span>

*[r.null](https://grass.osgeo.org/grass-stable/manuals/r.null.html)*

## <span id="author">AUTHOR</span>

Luca Delucchi, Fondazione Edmund Mach

## SOURCE CODE

Available at: [t.rast.null source code](https://github.com/OSGeo/grass-addons/tree/src/temporal/t.rast.null) ([history](https://github.com/OSGeo/grass-addons/commits/src/temporal/t.rast.null))

Latest change: Friday Feb 20 18:45:23 2026 in commit: 97019d6b5166779ce787eb7767922c1a51ceb4ff

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
