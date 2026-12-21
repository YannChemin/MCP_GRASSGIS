<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.poly*** - Creates raster maps from ASCII polygon/line/point data files.

## KEYWORDS

[raster](raster.html), [import](topic_import.html)

## SYNOPSIS

<div id="name">

**r.in.poly**  

</div>

**r.in.poly --help**  

<div id="synopsis">

**r.in.poly** **input**=*name* **output**=*name* \[**title**=*phrase*\] \[**type**=*string*\] \[**null**=*integer*\] \[**rows**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input file; or "-" to read from stdin

**output**=*name* **\[required\]**  
Name for output raster map

**title**=*phrase*  
Title for resultant raster map

**type**=*string*  
Type of raster map to be created

Storage type for resultant raster map

Options: *CELL, FCELL, DCELL*

Default: *CELL*

**CELL**: Integer

**FCELL**: Single precision floating point

**DCELL**: Double precision floating point

**null**=*integer*  
Integer representing NULL value data cell

**rows**=*integer*  
Number of rows to hold in memory

Default: *4096*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#input-format" class="toc">Input Format</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.poly* allows the creation of GRASS binary raster maps from ASCII files in the current directory containing polygon, linear, and point features.

The **input** file is an ASCII text file containing the polygon, linear, and point feature definitions. The format of this file is described in the *INPUT FORMAT* section below.

The number of raster **rows** to hold in memory is per default 4096. This parameter allows users with less memory (or more) on their system to control how much memory *r.in.poly* uses. Usually the default value is fine.

## <span id="notes">NOTES</span>

The data will be imported using the current region settings to set the new raster map's bounds and resolution. Any features falling outside the current region will be cropped. The region settings are controlled with the *g.region* module.

The format is a simplified version of the standard GRASS vector ASCII format used by *v.in.ascii*.

Polygons are filled, i.e. they define an area.

### <span id="input-format">Input Format</span>

The input format for the **input** file consists of sections describing either polygonal areas, linear features, or point features. The basic format is:

<div class="code">

    A                      <for polygonal areas>
        easting northing
        .
        .
        .
    =   cat# label
    L                      <for linear features>
        easting northing
        .
        .
        .
    =   cat# label
    P                      <for single cell point features>
        easting northing
    =   cat# label

</div>

The `A` signals the beginning of a filled polygon. It must appear in the first column. The `L` signals the beginning of a linear feature. It also must appear in the first column. The `P` signals the beginning of a single cell point feature. Again, it must appear in the first column. The coordinates of the vertices of the polygon, or the coordinates defining the linear or point feature follow and must have a space in the first column and at least one space between the *easting* and the *northing.* To give meaning to the features, the "`=`" indicates that the feature currently being processed has category value *cat#* (which must be an integer) and a *label* (which may be more than one word, or which may be omitted).

## <span id="example">EXAMPLE</span>

An area described by four points:

<div class="code">

    A
      591316.80   4926455.50
      591410.25   4926482.40
      591434.60   4926393.60
      591341.20   4926368.70
    = 42 stadium

</div>

## <span id="see-also">SEE ALSO</span>

*[r.colors](r.colors.html), [d.rast.edit](d.rast.edit.html), [g.region](g.region.html), [r.in.xyz](r.in.xyz.html), [r.patch](r.patch.html), [v.in.ascii](v.in.ascii.html), [wxGUI vector digitizer](wxGUI.vdigit.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S.Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.in.poly source code](https://github.com/OSGeo/grass/tree/main/raster/r.in.poly) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.in.poly))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
