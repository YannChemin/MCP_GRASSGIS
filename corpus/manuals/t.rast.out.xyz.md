<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.out.xyz*** - Export space time raster dataset to a CSV file.

## KEYWORDS

[temporal](temporal.html), [raster](topic_raster.html), [export](keywords.html#export), [ASCII](keywords.html#ASCII), [conversion](keywords.html#conversion)

## SYNOPSIS

<div id="name">

**t.rast.out.xyz**  

</div>

**t.rast.out.xyz --help**  

<div id="synopsis">

**t.rast.out.xyz** \[-**i**\] **strds**=*name* \[**output**=*name*\] \[**where**=*sql_query*\] \[**separator**=*character*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Include no data values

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

**strds**=*name* **\[required\]**  
Name of the input space time raster dataset

**output**=*name*  
Name for the output file or "-" in case stdout should be used

Default: *-*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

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

The t.rast.out.xyz module exports a space time raster dataset as a list of x,y,z values into an ASCII text file.

## <span id="notes">NOTES</span>

By default, this module does not export x,y coordinates for raster cells containing a NULL value. This includes cells masked by a raster MASK. However, using the flag **-i** also these raster cells will be included in the exported data. *t.rast.out.xyz* is simply a front-end for "`r.out.xyz`".

## <span id="example">EXAMPLE</span>

<div class="code">

    # export strds without NULL cells
    t.rast.out.xyz strds=mystrds output=/tmp/mystrds.csv

    # export strds including NULL cells and for a certain time period
    t.rast.out.xyz -i strds=mystrds output=/tmp/mystrds.csv \
     where="start_time > '2010-01-01 00:00:00'"

</div>

## <span id="see-also">SEE ALSO</span>

[r.out.xyz](https://grass.osgeo.org/grass-stable/manuals/r.out.xyz.html), [t.rast.out.vtk](t.rast.out.vtk.html)

## <span id="author">AUTHOR</span>

Luca Delucchi, *Fondazione Edmund Mach*

## SOURCE CODE

Available at: [t.rast.out.xyz source code](https://github.com/OSGeo/grass-addons/tree/src/temporal/t.rast.out.xyz) ([history](https://github.com/OSGeo/grass-addons/commits/src/temporal/t.rast.out.xyz))

Latest change: Wednesday Jun 17 14:05:16 2026 in commit: 2b69c1e5403d2a3377c287af027fcbad020a088c

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
