<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.gbif*** - importing of GBIF species distribution data

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html)

## SYNOPSIS

<div id="name">

**v.in.gbif**  

</div>

**v.in.gbif --help**  

<div id="synopsis">

**v.in.gbif** \[-**cr**\] **input**=*name* **output**=*name* \[**dir**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Create GDAL VRT data set of GBIF data

**-r**  
Reproject data on-the-fly if no latlon (WGS84) location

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
Name of input file

**output**=*name* **\[required\]**  
name of imported GBIF data set

**dir**=*name*  
Directory where the output will be found

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.gbif* imports [GBIF](https://www.gbif.org/) species distribution data. GBIF data is by definition in WGS84 geographic coordinates.

The species distribution data downloaded from [GBIF](https://www.gbif.org/) hast to be unzipped before importing the csv file.

*v.in.gbif* saves the data to an intermediate [GDAL](https://gdal.org) [VRT - Virtual Datasource](https://gdal.org/drivers/vector/vrt.html) which will be imported by [v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html). The VRT data set can be copied to a user defined directory by *-c* flag and used in any GDAL aware software. As some column names in the original data set are similar to [SQL reserverd key words](https://www.postgresql.org/docs/devel/sql-keywords-appendix.html), the columns will renamed with the prefix *g\_*.

By the *-r* flag an on-the-fly reprojection of the data can be invoked using [v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html), if the location is not in WGS84. Quality of on-the-fly reprojection is not garanteed. The traditional reprojection procedure in GRASS GIS can also be used instead.

## <span id="example">EXAMPLE</span>

<div class="code">

      # import GBIF data
      v.in.gbif input=0004248-150811131857512.csv output=chondrilla

      # create GDAL VRT files based upon GBIF data in user defined directory by -c flag
      v.in.gbif -c input=0004248-150811131857512.csv /
      output=chondrilla dir=C:\data\
     

</div>

## <span id="see-also">SEE ALSO</span>

*[v.import](https://grass.osgeo.org/grass-stable/manuals/v.import.html), [v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html), [v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html), [v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html)*

## <span id="author">AUTHOR</span>

Helmut Kudrnovsky

## SOURCE CODE

Available at: [v.in.gbif source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.in.gbif) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.in.gbif))

Latest change: Wednesday Nov 18 16:07:29 2026 in commit: 305308ba10a3c7061e53eab418a98891a4bfa0f3

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
