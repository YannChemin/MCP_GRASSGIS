<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.gsflow.mapdata*** - Upload data to PRMS data

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [hydrology](keywords.html#hydrology), [GSFLOW](keywords.html#GSFLOW)

## SYNOPSIS

<div id="name">

**v.gsflow.mapdata**  

</div>

**v.gsflow.mapdata --help**  

<div id="synopsis">

**v.gsflow.mapdata** **map**=*name* \[**vector_area**=*name*\] \[**vector_points**=*name*\] \[**raster**=*name*\] \[**dxy**=*string*\] \[**column**=*string*\] \[**from_column**=*string*\] \[**attrtype**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**map**=*name* **\[required\]**  
GSFLOW vect: HRUs, MODFLOW grid, gravres, segments, or reaches

Or data source for direct OGR access

**vector_area**=*name*  
Input vector area (polygon) data set (e.g., geologic map)

Or data source for direct OGR access

**vector_points**=*name*  
Input vector points data set (e.g., field surveys at points)

Or data source for direct OGR access

**raster**=*name*  
Input raster gridded data set (e.g., gridded soils data)

Name of input raster map

**dxy**=*string*  
Cell size for rasterization of vector_area, if needed

Default: *100*

**column**=*string*  
Column to which to upload data (will create if doesn't exist)

**from_column**=*string*  
Column from which to upload data (for vector input)

**attrtype**=*string*  
Data type in column; user may treat int as float

Options: *int, float, string*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.gsflow.mapdata* allows the user to add attributes from any raster or vector (area or point) data set to a GSFLOW set of HRUs, MODFLOW grid cells, gravity reservoirs, stream segments, or stream reaches. It does so by using either an averaging or a nearest-neighbor approach, depending on the type of both the data source geometry (raster, vector area, vector point) and, if it is a vector, the data source in the column (integer, string (varchar), or float (double precision)).  
Nearest-neighbor ([v.distance](https://grass.osgeo.org/grass-stable/manuals/v.distance.html),) is used for:  
Vector point data  
Vector area data in which the data type in the column that is queried is integer or varchar  
An average ([v.rast.stats](https://grass.osgeo.org/grass-stable/manuals/v.rast.stats.html),) is used for:  
Raster data  
Vector area data with data in the column that is queried that is of "double precision" type  

## <span id="see-also">SEE ALSO</span>

*[v.gsflow.export](v.gsflow.export), [v.gsflow.gravres](v.gsflow.gravres), [v.gsflow.grid](v.gsflow.grid), [v.gsflow.hruparams](v.gsflow.hruparams.html), [v.gsflow.reaches](v.gsflow.reaches.html), [v.gsflow.segments](v.gsflow.segments.html), [r.gsflow.hydrodem](r.gsflow.hydrodem.html), [v.stream.inbasin](v.stream.inbasin.html), [v.stream.network](v.stream.network.html)*

## <span id="author">AUTHOR</span>

Andrew D. Wickert

## SOURCE CODE

Available at: [v.gsflow.mapdata source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.gsflow.mapdata) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.gsflow.mapdata))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
