<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.what.rast.multi*** - Uploads values of multiple rasters at positions of vector points to the table.

## KEYWORDS

[vector](vector.html), [sampling](topic_sampling.html), [raster](keywords.html#raster), [position](keywords.html#position), [querying](keywords.html#querying), [attribute table](keywords.html#attribute%20table), [surface information](keywords.html#surface%20information)

## SYNOPSIS

<div id="name">

**v.what.rast.multi**  

</div>

**v.what.rast.multi --help**  

<div id="synopsis">

**v.what.rast.multi** \[-**im**\] **map**=*name* \[**layer**=*string*\] \[**type**=*string*\[,*string*,...\]\] **raster**=*name*\[,*name*,...\] \[**columns**=*name*\[,*name*,...\]\] \[**where**=*sql_query*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Interpolate values from the nearest four cells

**-m**  
Retain mapset name

When no column names are provided, the column names are created using the names of the input layers. Using this flag will retain the mapset part of the name (if given), but replacing the @ for an underscore.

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

Vector features can have category values in different layers.

Default: *1*

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, centroid*

Default: *point*

**raster**=*name\[,*name*,...\]* **\[required\]**  
Name of existing raster map to be queried

**columns**=*name\[,*name*,...\]*  
Names of attribute columns to be updated with the query result

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#transferring-raster-values-into-existing-attribute-table-of-vector-points-map" class="toc">Transferring raster values into existing attribute table of vector points map</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.what.rast.multi* retrieves raster value from a given set of raster map for each point or centroid stored in a given vector map. It can update a **column** in the linked vector attribute table with the retrieved raster cell value or print it. It is essentially a wrapper around *v.what.rast*.

The column type needs to be numeric (integer, float, double, ...). If the column doesn't exist in the vector attribute table than the module will create the new column of type corresponding with the input raster map.

If the **-p** flag is used, then the attribute table is not updated and the results are printed to standard output.

If the **-i** flag is used, then the value to be uploaded to the database is interpolated from the four nearest raster cells values using an inverse distance weighting method (IDW). This is useful for cases when the vector point density is much higher than the raster cell size.

## <span id="notes">NOTES</span>

Points and centroid with shared category number cannot be processed. To solved this, unique categories may be added with *[v.category](https://grass.osgeo.org/grass-stable/manuals/v.category.html)* in a separate layer.

If multiple points have the same category, the attribute value is set to NULL. If the raster value is NULL, then attribute value is set to NULL.

*v.what.rast.multi* operates on the attribute table. To modify the vector geometry instead, use *[v.drape](https://grass.osgeo.org/grass-stable/manuals/v.drape.html)*.

Categories and values are output unsorted with the print flag. To sort them pipe the output of this module into the UNIX `sort` tool (`sort -n`). If you need coordinates, after sorting use *[v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html)* and the UNIX `paste` tool (`paste -d'|'`). In the case of a NULL result, a "`*`" will be printed in lieu of the value.

The interpolation flag is only useful for continuous value raster maps, if a categorical raster is given as input the results will be nonsense. Since the search window is limited to four raster cells there may still be raster cell-edge artifacts visible in the results, this compromise has been made for processing speed. If one or more of the nearest four raster cells is NULL, then only the raster cells containing values will be used in the weighted average.

## <span id="examples">EXAMPLES</span>

### <span id="transferring-raster-values-into-existing-attribute-table-of-vector-points-map">Transferring raster values into existing attribute table of vector points map</span>

Reading values from raster map at position of vector points, writing these values into a column of the attribute table connected to the vector map:

<div class="code">

    # set computational region
    g.region raster=slope -p

    # work on copy of original geodetic points map
    g.copy vector=geodetic_pts,mygeodetic_pts

    # query raster cells
    v.what.rast.multi map=mygeodetic_pts raster=elev_state_500m,slope,aspect columns=elevation,slope,aspect

    # print results
    v.db.select map=mygeodetic_pts columns=elevatin,slope,aspect separator=comma where="SLOPE > 0"

</div>

## <span id="see-also">SEE ALSO</span>

*[v.what.rast](https://grass.osgeo.org/grass-stable/manuals/v.what.rast.html)*

## <span id="author">AUTHOR</span>

Pierre Roudier  

## SOURCE CODE

Available at: [v.what.rast.multi source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.what.rast.multi) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.what.rast.multi))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
