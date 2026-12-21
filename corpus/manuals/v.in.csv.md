<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.csv*** - Import a CSV file using pyproj for CRS transformation  

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [projection](keywords.html#projection), [transformation](keywords.html#transformation), [point](keywords.html#point), [ASCII](keywords.html#ASCII), [CSV](keywords.html#CSV)

## SYNOPSIS

<div id="name">

**v.in.csv**  

</div>

**v.in.csv --help**  

<div id="synopsis">

**v.in.csv** **input**=*name* **output**=*name* **separator**=*character* **latitude**=*string* **longitude**=*string* **crs**=*string* \[**limit**=*integer*\] \[**int_columns**=*string*\[,*string*,...\]\] \[**real_columns**=*string*\[,*string*,...\]\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input file

**output**=*name* **\[required\]**  
Name for output vector map

**separator**=*character* **\[required\]**  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *comma*

**latitude**=*string* **\[required\]**  
Name of column used as latitude

**longitude**=*string* **\[required\]**  
Name of column used as longitude

**crs**=*string* **\[required\]**  
Coordinate reference system (CRS) of the coordinates

EPSG code (e.g. 4326 or EPSG:4326), WKT string, and PROJ string are recognized

Default: *EPSG:4326*

**limit**=*integer*  
Limit number of lines processed

Options: *1-*

**int_columns**=*string\[,*string*,...\]*  
Names of columns which are integers

**real_columns**=*string\[,*string*,...\]*  
Names of columns which are double floating point numbers (floats)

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

*v.in.csv* imports rows from a CSV (Comma Separated Value) file into a vector map as points with attributes. The separator for CSV is comma (`,`) by default, but it can be set to any single character such as semicolon (`;`), pipe (`|`), or tabulator.

## <span id="notes">NOTES</span>

The module requires the "pyproj" Python package to work.

## <span id="examples">EXAMPLES</span>

The following imports CSV file called `latest_sites.csv` in the current directory into the current mapset as point vector map named `sampling_sites` using the default coordinate transformation from WGS84. Latitude and longitude are in columns `Site_Lat` and `Site_Long`.

<div class="code">

    v.in.csv input=latest_sites.csv output=sampling_sites latitude=Site_Lat longitude=Site_Long

</div>

## <span id="see-also">SEE ALSO</span>

- *[v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html)* for the underlying module with finer control (but not coordinate transformation),
- *[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)* for an alternative CSV import using GDAL/OGR.

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU Center for Geospatial Analytics](https://cnr.ncsu.edu/geospatial/)

## SOURCE CODE

Available at: [v.in.csv source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.in.csv) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.in.csv))

Latest change: Tuesday Jun 02 17:26:38 2026 in commit: 6469c2fa65e2670f2b28f95d3d0c29c55ddb174b

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
