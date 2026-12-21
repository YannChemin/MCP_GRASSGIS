<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.vect.stats*** - Count points in areas, calculate statistics from point attributes.

## KEYWORDS

[vector](vector.html), [attribute table](topic_attribute_table.html), [database](keywords.html#database), [univariate statistics](keywords.html#univariate%20statistics), [zonal statistics](keywords.html#zonal%20statistics)

## SYNOPSIS

<div id="name">

**v.vect.stats**  

</div>

**v.vect.stats --help**  

<div id="synopsis">

**v.vect.stats** \[-**p**\] **points**=*name* **areas**=*name* \[**type**=*string*\[,*string*,...\]\] \[**points_layer**=*string*\] \[**points_cats**=*range*\] \[**points_where**=*sql_query*\] \[**areas_layer**=*string*\] \[**areas_cats**=*range*\] \[**areas_where**=*sql_query*\] \[**method**=*string*\] \[**points_column**=*name*\] \[**count_column**=*name*\] \[**stats_column**=*name*\] \[**separator**=*character*\] **format**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Print output to stdout, do not update attribute table

First column is always area category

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

**points**=*name* **\[required\]**  
Name of existing vector map with points

Or data source for direct OGR access

**areas**=*name* **\[required\]**  
Name of existing vector map with areas

Or data source for direct OGR access

**type**=*string\[,*string*,...\]*  
Feature type

Input feature type

Options: *point, centroid*

Default: *point*

**points_layer**=*string*  
Layer number for points map

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**points_cats**=*range*  
Category values for points map

Example: 1,3,7-9,13

**points_where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword for points map

Example: income \< 1000 and population \>= 10000

**areas_layer**=*string*  
Layer number for area map

Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name.

Default: *1*

**areas_cats**=*range*  
Category values for area map

Example: 1,3,7-9,13

**areas_where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword for area map

Example: income \< 1000 and population \>= 10000

**method**=*string*  
Method for aggregate statistics

Options: *sum, average, median, mode, minimum, min_cat, maximum, max_cat, range, stddev, variance, diversity*

**points_column**=*name*  
Column name of points map to use for statistics

Column of points map must be numeric

**count_column**=*name*  
Column name to upload points count

Column to hold points count, must be of type integer, will be created if not existing

**stats_column**=*name*  
Column name to upload statistics

Column to hold statistics, must be of type double, will be created if not existing

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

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
  - <a href="#statistical-methods" class="toc">Statistical methods</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#preparation-for-examples" class="toc">Preparation for examples</a>
  - <a href="#count-points-per-polygon-with-printed-output" class="toc">Count points per polygon with printed output</a>
  - <a href="#count-points-per-polygon-with-column-update" class="toc">Count points per polygon with column update</a>
  - <a href="#average-values-of-points-in-polygon-with-printed-output" class="toc">Average values of points in polygon with printed output</a>
  - <a href="#average-values-of-points-in-polygon-with-column-update" class="toc">Average values of points in polygon with column update</a>
  - <a href="#point-statistics-in-a-hexagonal-grid" class="toc">Point statistics in a hexagonal grid</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.vect.stats* counts the number of points in vector map *points* falling into each area in vector map *areas*. Optionally statistics on point attributes in *points* are calculated for each area. The results are either uploaded to the attribute table of the vector map *areas* or printed to stdout.

### <span id="statistical-methods">Statistical methods</span>

Using numeric attribute values of all points falling into a given area, a new value is determined with the selected method. *v.vect.stats* can perform the following operations:

**sum**  
The sum of values.

**average**  
The average value of all point attributes (sum / count).

**median**  
The value found half-way through a list of the attribute values, when these are ranged in numerical order.

**mode**  
The most frequently occurring value.

**minimum**  
The minimum observed value.

**min_cat**  
The point category corresponding to the minimum observed value.

**maximum**  
The maximum observed value.

**max_cat**  
The point category corresponding to the maximum observed value.

**range**  
The range of the observed values.

**stddev**  
The statistical standard deviation of the attribute values.

**variance**  
The statistical variance of the attribute values.

**diversity**  
The number of different attribute values.

## <span id="notes">NOTES</span>

Points not falling into any area are ignored. Areas without category (no centroid attached or centroid without category) are ignored. If no points are falling into a given area, the point count is set to 0 (zero) and the statistics result to "null".

The columns *count_column* and *stats_column* are created if not yet existing. If they do already exist, the *count_column* must be of type integer and the *stats_column* of type double precision.

In case that *v.vect.stats* complains about the *points_column* of the input points vector map not being numeric, the module *v.db.update* can be used to perform type casting, i.e. adding and populating an additional numeric column with the values type converted from string attributes to floating point numbers.

## <span id="examples">EXAMPLES</span>

### <span id="preparation-for-examples">Preparation for examples</span>

The subsequent examples are based on randomly sampled elevation data (North Carolina sample database):

<div class="code">

    # work on map copy for attribute editing
    g.copy vector=zipcodes_wake,myzipcodes_wake

    # set computational region: extent of ZIP code map, raster pixels
    # aligned to raster map
    g.region vector=myzipcodes_wake align=elev_state_500m -p
    #  generate random elevation points
    r.random elev_state_500m vector=rand5000 n=5000
    v.colors rand5000 color=elevation

    # visualization
    d.mon wx0
    d.vect myzipcodes_wake -c
    d.vect rand5000

</div>

These vector maps are used for the examples below.

### <span id="count-points-per-polygon-with-printed-output">Count points per polygon with printed output</span>

*See above for the creation of the input maps.*

Counting points per polygon, print results to terminal:

<div class="code">

    v.vect.stats points=rand5000 area=myzipcodes_wake -p

</div>

### <span id="count-points-per-polygon-with-column-update">Count points per polygon with column update</span>

*See above for the creation of the input maps.*

Counting of points per polygon, with update of "num_points" column (will be automatically created):

<div class="code">

    v.vect.stats points=rand5000 area=myzipcodes_wake count_column=num_points
    # verify result
    v.db.select myzipcodes_wake column=ZIPCODE_,ZIPNAME,num_points

</div>

### <span id="average-values-of-points-in-polygon-with-printed-output">Average values of points in polygon with printed output</span>

*See above for the creation of the input maps.*

Calculation of average point elevation per ZIP code polygon, printed to terminal in comma separated style:

<div class="code">

    # check name of point map column:
    v.info -c rand5000
    v.vect.stats points=rand5000 area=myzipcodes_wake \
      method=average points_column=value separator=comma -p

</div>

### <span id="average-values-of-points-in-polygon-with-column-update">Average values of points in polygon with column update</span>

*See above for the creation of the input maps.*

Calculation of average point elevation per ZIP code polygon, with update of "avg_elev" column and counting of points per polygon, with update of "num_points" column (new columns will be automatically created):

<div class="code">

    # check name of point map column:
    v.info -c rand5000
    v.vect.stats points=rand5000 area=myzipcodes_wake count_column=num_points \
      method=average points_column=value stats_column=avg_elev
    # verify result
    v.db.select myzipcodes_wake column=ZIPCODE_,ZIPNAME,avg_elev

</div>

### <span id="point-statistics-in-a-hexagonal-grid">Point statistics in a hexagonal grid</span>

The grid extent and size is influenced by the current computational region. The extent is based on the vector map *points_of_interest* from the basic North Carolina sample dataset.

<div class="code">

    g.region vector=points_of_interest res=2000 -pa

</div>

The hexagonal grid is created using the *[v.mkgrid](v.mkgrid.html)* module as a vector map based on the previously selected extent and size of the grid.

<div class="code">

    v.mkgrid map=hexagons -h

</div>

The *v.vect.stats* module counts the number of points and does one statistics on a selected column (here: *elev_m*).

<div class="code">

    v.vect.stats points=points_of_interest areas=hexagons method=average \
      points_column=elev_m count_column=count stats_column=average

</div>

User should note that some of the points may be outside the grid since the hexagons cannot cover all the area around the edges (the computational region extent needs to be enlarged if all points should be considered). The last command sets the vector map color table to `viridis` based on the `count` column.

<div class="code">

    v.colors map=hexagons use=attr column=average color=viridis

</div>

![](v_vect_stats.png)  
Point statistics in a hexagonal grid (count of points, average of values associated with point, standard deviation)

## <span id="see-also">SEE ALSO</span>

- *[v.rast.stats](v.rast.stats.html)* for zonal statistics of raster maps using vector zones (univariate statistics of a raster map),
- *[r.stats.zonal](r.stats.zonal.html)* for zonal statistics of raster map using raster zones (univariate statistics using two raster maps),
- *[v.what.vect](v.what.vect.html)* for querying one vector map by another,
- *[v.distance](v.distance.html)* for finding nearest features,
- *[r.distance](r.distance.html)* for computing distances between objects in raster maps,
- *[v.mkgrid](v.mkgrid.html)* for creating vector grids to aggregate point data.

## <span id="author">AUTHOR</span>

Markus Metz

## SOURCE CODE

Available at: [v.vect.stats source code](https://github.com/OSGeo/grass/tree/main/vector/v.vect.stats) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.vect.stats))

Latest change: Thursday Sep 03 22:11:51 2026 in commit: 985dd2421bb43d3805b709cd98cc06ee2ebae31a

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
