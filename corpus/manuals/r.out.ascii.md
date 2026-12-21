<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.ascii*** - Converts a raster map layer into a GRASS ASCII text file.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [output](keywords.html#output), [ASCII](keywords.html#ASCII), [Surfer](keywords.html#Surfer), [Modflow](keywords.html#Modflow), [Lisflood](keywords.html#Lisflood)

## SYNOPSIS

<div id="name">

**r.out.ascii**  

</div>

**r.out.ascii --help**  

<div id="synopsis">

**r.out.ascii** \[-**hsmli**\] **input**=*name* \[**output**=*name*\] \[**precision**=*integer*\] \[**width**=*integer*\] \[**null_value**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-h**  
Suppress printing of header information

**-s**  
Write SURFER (Golden Software) ASCII grid

**-m**  
Write MODFLOW (USGS) ASCII array

**-l**  
Write LISFLOOD (EU) ASCII array

**-i**  
Force output of integer values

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
Name of input raster map

**output**=*name*  
Name for output ASCII grid map (use out=- for stdout)

**precision**=*integer*  
Number of significant digits (floating point only)

**width**=*integer*  
Number of values printed before wrapping a line (only SURFER or MODFLOW format)

**null_value**=*string*  
String to represent null cell (GRASS grid only)

Default: *\**

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.out.ascii* converts a user-specified raster map layer (**input=***name*) into an ASCII grid in a text file (**output=***name*) suitable for export to other computer systems.

The GRASS program *[r.in.ascii](r.in.ascii.html)* can be used to perform the reverse function, converting an ASCII file in suitable format to GRASS raster map format.

To write a SURFER .grd ASCII GRID file (with reverted row order and different header) use the *-s* flag:

<div class="code">

    r.out.ascii -s input=inname output=outname.grd [dp=value]

</div>

NULL data are coded to "1.70141e+038" for SURFER ASCII GRID files (ignoring the *null=* parameter).

To write a LISFLOOD .dem ASCII GRID file (with different header) use the *-l* flag:

<div class="code">

    r.out.ascii -l input=inname output=outname.dem

</div>

NULL data output are set by the user at "-9999" in this case, see below:

<div class="code">

    ncols       1514
    nrows       2747
    xllcorner   212236
    yllcorner   2910116
    cellsize    120
    NODATA_value    -9999

</div>

## <span id="notes">NOTES</span>

The output from *r.out.ascii* may be placed into a file by using the UNIX redirection mechanism; e.g.:

<div class="code">

    r.out.ascii input=soils output=- > out.file

</div>

The output file out.file can then be printed or copied onto a CDROM or floppy disk for export purposes.

To export the raster values as x,y,z values of cell centers (one per line) use the *[r.out.xyz](r.out.xyz.html)* module.

## <span id="see-also">SEE ALSO</span>

*[r.in.ascii](r.in.ascii.html), [r.in.gdal](r.in.gdal.html), [r.out.bin](r.out.bin.html), [r.out.gdal](r.out.gdal.html), [r.out.xyz](r.out.xyz.html)*

## <span id="authors">AUTHORS</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

Surfer support by Markus Neteler

## SOURCE CODE

Available at: [r.out.ascii source code](https://github.com/OSGeo/grass/tree/main/raster/r.out.ascii) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.out.ascii))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
