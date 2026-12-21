<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.what.rast3*** - Uploads 3D raster values at positions of vector points to the table.

## KEYWORDS

[vector](vector.html), [sampling](topic_sampling.html), [raster](keywords.html#raster), [position](keywords.html#position), [querying](keywords.html#querying), [attribute table](keywords.html#attribute%20table), [surface information](keywords.html#surface%20information)

## SYNOPSIS

<div id="name">

**v.what.rast3**  

</div>

**v.what.rast3 --help**  

<div id="synopsis">

**v.what.rast3** **map**=*name* \[**layer**=*string*\] **raster_3d**=*name* **column**=*name* \[**where**=*sql_query*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of vector points map for which to edit attributes

Or data source for direct OGR access

**layer**=*string*  
Layer number or name

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**raster_3d**=*name* **\[required\]**  
Name of existing 3D raster map to be queried

**column**=*name* **\[required\]**  
Name of attribute column to be updated with the query result

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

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

*v.what.rast3* reads 3D raster value for each point in the vector and updates **col** column in vector attribute table by this value. The column should be type double. This module is based on [v.what.rast](v.what.rast.html).  
If more points have the same category, attribute value is set to NULL. If 3D raster values is NULL, attribute value is set to NULL.

## <span id="notes">NOTES</span>

## <span id="examples">EXAMPLES</span>

A\) Reading values from 3D raster map at position of vector points, writing these values into a column of the attribute table connected to the vector map:  

<div class="code">

    v.what.rast3 map=pnts raster3d=plume column=concentration

</div>

B\) In case of a vector map without attached attribute table, first add a new attribute table. This table is then populated with values queried from the raster map:  

<div class="code">

    # create new random 3d vector points map
    v.random -z output=pnts npoints=100 zmin=0  zmax=50

    # add new table, link to map
    v.db.addtable map=pnts column="concentration double precision"

    # query raster map and upload values to vector table into specified column
    g.region raster3d=plume -p
    v.what.rast3 map=pnts raster3d=plume column=concentration

    # verify new attribute table:
    v.db.select map=pnts

    # verify statistics of uploaded values:
    v.univar map=pnts column=concentration type=point

</div>

## <span id="see-also">SEE ALSO</span>

*[v.db.addtable](v.db.addtable.html), [v.db.select](v.db.select.html), [v.what.rast](v.what.rast.html), [v.what.vect](v.what.vect.html), [v.univar](v.univar.html)*

## <span id="author">AUTHOR</span>

Soeren Gebbert, heavily based on v.what.rast by Radim Blazek

## SOURCE CODE

Available at: [v.what.rast3 source code](https://github.com/OSGeo/grass/tree/main/vector/v.what.rast3) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.what.rast3))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
