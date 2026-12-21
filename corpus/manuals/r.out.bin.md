<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.bin*** - Exports a GRASS raster to a binary array.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [output](keywords.html#output)

## SYNOPSIS

<div id="name">

**r.out.bin**  

</div>

**r.out.bin --help**  

<div id="synopsis">

**r.out.bin** \[-**ifhbs**\] **input**=*string* \[**output**=*string*\] \[**null**=*float*\] \[**bytes**=*integer*\] \[**order**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Generate integer output

**-f**  
Generate floating-point output

**-h**  
Export array with GMT compatible header

**-b**  
Generate BIL world and header files

**-s**  
Byte swap output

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

**input**=*string* **\[required\]**  
Name of input raster map

**output**=*string*  
Name for output binary map (use output=- for stdout)

**null**=*float*  
Value to write out for null

Default: *0*

**bytes**=*integer*  
Number of bytes per cell

Options: *1, 2, 4, 8*

**order**=*string*  
Output byte order

Options: *big, little, native, swap*

Default: *native*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.out.bin* program exports a GRASS raster map to a binary array file. Optionally, output can be sent to standard output (stdout) for direct input (pipe) into other applications. Data is exported according to the original GRASS raster type (e.g. float). If the "-i" flag is specified, an integer array is output. The region parameters are printed to stderr.

## <span id="notes">NOTES</span>

With the -h flag, data can be directly used by [GMT](https://www.generic-mapping-tools.org/) as Grid Format 1 (float) or 2 (short). For example:

<div class="code">

    r.out.bin -h input=grass.raster output=new.grd
    grdinfo new.grd=1 (if float)

</div>

Exported data can be piped directly into the GMT program xyz2grd.

<div class="code">

    r.out.bin input=grass.raster output=- | xyz2grd -R....  -ZTLf -

</div>

The example uses the GMT program xyz2grd with the -ZTLf flag indicating that a float array was output.

## <span id="see-also">SEE ALSO</span>

*[r.in.bin](r.in.bin.html), [r.in.ascii](r.in.ascii.html), [r.in.gdal](r.in.gdal.html), [r.out.ascii](r.out.ascii.html)*

## <span id="author">AUTHOR</span>

This program is derived from *[r.out.ascii](r.out.ascii.html)* with a few modifications.  
Author: [Bob Covill](mailto:bcovill@tekmap.ns.ca)

## SOURCE CODE

Available at: [r.out.bin source code](https://github.com/OSGeo/grass/tree/main/raster/r.out.bin) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.out.bin))

Latest change: Wednesday Sep 02 22:29:57 2026 in commit: c1d26452e11fb2bc542ade2ec75a5366931109bc

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
