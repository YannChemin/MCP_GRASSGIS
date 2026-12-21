<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.ascii*** - Converts a GRASS ASCII raster file to binary raster map.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [conversion](keywords.html#conversion), [ASCII](keywords.html#ASCII)

## SYNOPSIS

<div id="name">

**r.in.ascii**  

</div>

**r.in.ascii --help**  

<div id="synopsis">

**r.in.ascii** \[-**s**\] **input**=*name* **output**=*name* \[**type**=*string*\] \[**title**=*phrase*\] \[**multiplier**=*float*\] \[**null_value**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
SURFER (Golden Software) ASCII file will be imported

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
Name of input file to be imported

'-' for standard input

**output**=*name* **\[required\]**  
Name for output raster map

**type**=*string*  
Type of raster map to be created

Default: CELL for integer values, DCELL for floating-point values

Options: *CELL, FCELL, DCELL*

**CELL**: Integer

**FCELL**: Single precision floating point

**DCELL**: Double precision floating point

**title**=*phrase*  
Title for resultant raster map

**multiplier**=*float*  
Multiplier for ASCII data

Default: read from header

**null_value**=*string*  
String representing NULL value data cell

Default: read from header

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.ascii* allows a user to create a (binary) GRASS raster map layer from an ASCII raster input file with (optional) TITLE.

The GRASS ASCII **input** file has a header section which describes the location and size of the data, followed by the data itself.

The header has 6 lines:

<div class="code">

    north:   xxxxxx.xx
    south:   xxxxxx.xx
    east:    xxxxxx.xx
    west:    xxxxxx.xx
    rows:    r
    cols:    c

</div>

The north, south, east, and west field values entered are the coordinates of the edges of the geographic region. The rows and cols field values entered describe the dimensions of the matrix of data to follow. The data which follows is *r* rows of *c* integers.

Optionally the following parameters can be defined in the header section:

<div class="code">

    null: nn
    type: float
    multiplier: 2.

</div>

"null" defines a string or number to be converted to NULL value (no data).  
"type" defines the data type (int, float double) and is not required.  
"multiplier" is an optional parameter to multiply each cell value.

## <span id="notes">NOTES</span>

The geographic coordinates north, south, east, and west describe the outer edges of the geographic region. They run along the edges of the cells at the edge of the geographic region and *not* through the center of the cells at the edges. The NW value occurs at the beginning of the first line of data, and the SW value occurs at the beginning of the last line of data.

The data (which follows the header section) must contain `r` *x* `c` values, but it is not necessary that all the data for a row be on one line. A row may be split over many lines.

The imported cell type can be forced using the **type** option, default is auto-detection.

The header information in ESRI Raster ASCII files differs from GRASS. To convert an Arc/Info (ArcView) ASCII grid file into GRASS, see *[r.in.gdal](r.in.gdal.html)*.

SURFER (Golden Software) ASCII files may be imported by passing the **-s** flag.

## <span id="example">EXAMPLE</span>

The following is a sample **input** file to *r.in.ascii*:

<div class="code">

    north:                   4299000.00
    south:                   4247000.00
    east:                     528000.00
    west:                     500000.00
    rows:                         10
    cols:                         15
    null:                      -9999

    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15
    1 2 3 4 5 6 7 8 9 10 11 12 13 14 15

</div>

## <span id="see-also">SEE ALSO</span>

*[r.import](r.import.html), [r.out.ascii](r.out.ascii.html), [r.in.gdal](r.in.gdal.html), [r.out.gdal](r.out.gdal.html), [r.in.bin](r.in.bin.html), [r3.in.ascii](r3.in.ascii.html)*

## <span id="authors">AUTHORS</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory  
Surfer support by Roger Miller

## SOURCE CODE

Available at: [r.in.ascii source code](https://github.com/OSGeo/grass/tree/main/raster/r.in.ascii) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.in.ascii))

Latest change: Wednesday Sep 23 09:29:09 2026 in commit: 2d317200d9e2742d81d7e6a269aabe94737b08f9

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
