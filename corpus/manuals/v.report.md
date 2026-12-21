<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.report*** - Reports geometry statistics for vector maps.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [statistics](keywords.html#statistics)

## SYNOPSIS

<div id="name">

**v.report**  

</div>

**v.report --help**  

<div id="synopsis">

**v.report** \[-**cd**\] **map**=*name* \[**layer**=*string*\] **option**=*string* \[**units**=*string*\] \[**sort**=*string*\] \[**separator**=*character*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Do not include column names in output

**-d**  
Report for geometries with no database records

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

**map**=*name* **\[required\]**  
Name of vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**option**=*string* **\[required\]**  
Value to calculate

Options: *area, length, coor*

**units**=*string*  
Units

Options: *miles, feet, meters, kilometers, acres, hectares, percent*

**sort**=*string*  
Sort the result

Options: *asc, desc*

**asc**: Sort in ascending order

**desc**: Sort in descending order

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.report* generates a table showing the area present in each of the categories of a user-selected data layer.

Area is given in hectares, square meters, and square kilometers. If the units option is used, area is given in acres, square feet, and square miles.

Feet and acre units are always reported in their common versions (i.e. the International Foot, exactly 5280 feet in a mile), even when the coordinate reference system's standard map unit is the US Survey foot.

*v.report* works on the full map data; therefore, the current region is ignored. If you wish to spatially limit the statistics, a map subset must be created with *v.in.region* and *v.overlay*, and then run *v.report* on the new map.

## <span id="example">EXAMPLE</span>

North Carolina sample dataset:

<div class="code">

    v.report zipcodes_wake option=area units=hectares

</div>

In the output, there is an extra column added containing the results.

## <span id="see-also">SEE ALSO</span>

*[v.in.region](v.in.region.html), [v.to.db](v.to.db.html), [v.overlay](v.overlay.html)*

## <span id="author">AUTHOR</span>

Markus Neteler, GDF Hannover

## SOURCE CODE

Available at: [v.report source code](https://github.com/OSGeo/grass/tree/main/scripts/v.report) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.report))

Latest change: Friday Oct 16 06:49:33 2026 in commit: cbb8ab27f4de90e98b934442c9ee23562786b39e

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
