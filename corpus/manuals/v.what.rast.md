<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.what.rast*** - Uploads raster values at positions of vector points to the table.

## KEYWORDS

[vector](vector.html), [sampling](topic_sampling.html), [raster](keywords.html#raster), [position](keywords.html#position), [querying](keywords.html#querying), [attribute table](keywords.html#attribute%20table), [surface information](keywords.html#surface%20information)

## SYNOPSIS

<div id="name">

**v.what.rast**  

</div>

**v.what.rast --help**  

<div id="synopsis">

**v.what.rast** \[-**ip**\] **map**=*name* \[**layer**=*string*\] \[**type**=*string*\[,*string*,...\]\] **raster**=*name* \[**column**=*name*\] \[**where**=*sql_query*\] \[**separator**=*character*\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Interpolate values from the nearest four cells

**-p**  
Print categories and values instead of updating the database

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

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, centroid*

Default: *point*

**raster**=*name* **\[required\]**  
Name of existing raster map to be queried

**column**=*name*  
Name of attribute column to be updated with the query result

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**separator**=*character*  
Field separator for CSV style output

Special characters: pipe, comma, space, tab, newline

Default: *comma*

**format**=*name* **\[required\]**  
Output format

Options: *plain, csv, json*

Default: *plain*

**plain**: Human readable text output

**csv**: CSV (Comma Separated Values)

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#transferring-raster-values-into-existing-attribute-table-of-vector-points-map" class="toc">Transferring raster values into existing attribute table of vector points map</a>
  - <a href="#transferring-raster-values-into-new-vector-points-map" class="toc">Transferring raster values into new vector points map</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.what.rast* retrieves raster value from a given raster map for each point or centroid stored in a given vector map. It can update a **column** in the linked vector attribute table with the retrieved raster cell value or print it.

The column type needs to be numeric (integer, float, double, ...). If the column doesn't exist in the vector attribute table than the module will create the new column of type corresponding with the input raster map.

If the **-p** flag is used, then the attribute table is not updated and the results are printed to standard output.

If the **-i** flag is used, then the value to be uploaded to the database is interpolated from the four nearest raster cells values using an inverse distance weighting method (IDW). This is useful for cases when the vector point density is much higher than the raster cell size.

## <span id="notes">NOTES</span>

Points and centroid with shared category number cannot be processed. To solved this, unique categories may be added with *[v.category](v.category.html)* in a separate layer.

If multiple points have the same category, the attribute value is set to NULL. If the raster value is NULL, then attribute value is set to NULL.

*v.what.rast* operates on the attribute table. To modify the vector geometry instead, use *[v.drape](v.drape.html)*.

Categories and values are output unsorted with the print flag. To sort them pipe the output of this module into the UNIX `sort` tool (`sort -n`). If you need coordinates, after sorting use *[v.out.ascii](v.out.ascii.html)* and the UNIX `paste` tool (`paste -d'|'`). In the case of a NULL result, a "`*`" will be printed in lieu of the value.

The interpolation flag is only useful for continuous value raster maps, if a categorical raster is given as input the results will be nonsense. Since the search window is limited to four raster cells there may still be raster cell-edge artifacts visible in the results, this compromise has been made for processing speed. If one or more of the nearest four raster cells is NULL, then only the raster cells containing values will be used in the weighted average.

## <span id="examples">EXAMPLES</span>

### <span id="transferring-raster-values-into-existing-attribute-table-of-vector-points-map">Transferring raster values into existing attribute table of vector points map</span>

Reading values from raster map at position of vector points, writing these values into a column of the attribute table connected to the vector map:

<div class="code">

    # work on copy of original geodetic points map
    g.copy vector=geodetic_pts,mygeodetic_pts

    # set computational region to raster map to be queried
    g.region raster=elev_state_500m -p

    # query raster cells (a new column will be added to existing table)
    v.what.rast map=mygeodetic_pts raster=elev_state_500m column=height

    # compare official geodetic heights to those of elevation model
    v.db.select map=mygeodetic_pts columns=Z_VALUE,height separator=comma

</div>

### <span id="transferring-raster-values-into-new-vector-points-map">Transferring raster values into new vector points map</span>

In case of a vector map without attached attribute table, first add a new attribute table. This table is then populated with values queried from the raster map:

<div class="code">

    # create new random vector points map
    v.random pnts n=100

    # add new table, link to map
    v.db.addtable map=pnts column="height double precision"

    # set computational region to raster map to be queried
    g.region raster=elevation -p
    # query raster map and upload values to vector table into specified column
    v.what.rast map=pnts raster=elevation column=height

    # verify new attribute table:
    v.db.select pnts

    # verify statistics of uploaded values:
    v.univar map=pnts column=height type=point

</div>

## <span id="see-also">SEE ALSO</span>

*[v.category](v.category.html), [v.db.addtable](v.db.addtable.html), [v.db.select](v.db.select.html), [v.drape](v.drape.html), [v.univar](v.univar.html), [v.rast.stats](v.rast.stats.html), [v.what.vect](v.what.vect.html)*

## <span id="authors">AUTHORS</span>

Radim Blazek  
Hamish Bowman (interpolation)

## SOURCE CODE

Available at: [v.what.rast source code](https://github.com/OSGeo/grass/tree/main/vector/v.what.rast) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.what.rast))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
