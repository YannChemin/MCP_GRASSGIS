<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.random*** - Generates random 2D/3D vector points.

## KEYWORDS

[vector](vector.html), [sampling](topic_sampling.html), [statistics](keywords.html#statistics), [random](keywords.html#random), [point pattern](keywords.html#point%20pattern), [stratified random sampling](keywords.html#stratified%20random%20sampling), [level1](keywords.html#level1)

## SYNOPSIS

<div id="name">

**v.random**  

</div>

**v.random --help**  

<div id="synopsis">

**v.random** \[-**zab**\] **output**=*name* **npoints**=*integer* \[**restrict**=*name*\] \[**layer**=*string*\] \[**cats**=*range*\] \[**where**=*sql_query*\] \[**zmin**=*float*\] \[**zmax**=*float*\] \[**seed**=*integer*\] \[**column**=*name*\] \[**column_type**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-z**  
Create 3D output

**-a**  
Generate n points for each individual area (requires restrict parameter)

**-b**  
Do not build topology

Advantageous when handling a large number of points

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

**output**=*name* **\[required\]**  
Name for output vector map

**npoints**=*integer* **\[required\]**  
Number of points to be created

**restrict**=*name*  
Name of input vector map

Restrict points to areas in input vector

**layer**=*string*  
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**cats**=*range*  
Category values

Example: 1,3,7-9,13

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword

Example: income \< 1000 and population \>= 10000

**zmin**=*float*  
Minimum z height (needs -z flag or column name)

Default: *0.0*

**zmax**=*float*  
Maximum z height (needs -z flag or column name)

Default: *0.0*

**seed**=*integer*  
Seed value for the random number generator

Using the same seed ensures identical results, while a randomly generated seed produces different outcomes in each run.

**column**=*name*  
Name of column for z values

Writes z values to column

**column_type**=*string*  
Type of column for z values

Options: *integer, double precision*

Default: *double precision*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#restriction-to-vector-areas" class="toc">Restriction to vector areas</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#generating-random-points-in-2d" class="toc">Generating random points in 2D</a>
  - <a href="#generating-random-points-in-2d-with-binary-attributes" class="toc">Generating random points in 2D with binary attributes</a>
  - <a href="#generating-random-points-in-3d" class="toc">Generating random points in 3D</a>
  - <a href="#generating-random-points-in-selected-areas" class="toc">Generating random points in selected areas</a>
  - <a href="#generating-random-adjacent-areas" class="toc">Generating random adjacent areas</a>
  - <a href="#random-sampling-from-raster-map" class="toc">Random sampling from raster map</a>
  - <a href="#random-sampling-from-vector-map" class="toc">Random sampling from vector map</a>
  - <a href="#stratified-random-sampling:-random-sampling-from-vector-map-by-attribute" class="toc">Stratified random sampling: Random sampling from vector map by attribute</a>
  - <a href="#stratified-random-sampling:-random-sampling-from-vector-map-with-spatial-constraints" class="toc">Stratified random sampling: Random sampling from vector map with spatial constraints</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.random* randomly generates vector points within the current region using the selected random number generator.

*v.random* can generate also 3D vector points or write random value to the attribute table. Point height range or attribute value range is controlled by specifying **zmin** and **zmax** options. Both z values are included in range (*zmin \<= z \<= zmax*). Generated random attribute value type can be controlled by **column_type**. Use *integer* column type for integers and *double precision* for floating point numbers. Integer values are calculated by rounding random floating point number.

To produce repeatable results a random seed can be set using the option **seed**.

### <span id="restriction-to-vector-areas">Restriction to vector areas</span>

If an **restrict** vector map with areas is specified, the location of random points is restricted to the selected areas. By default, the requested number of points are distributed across all areas.

If the **-a** flag is given, the requested number of points is generated for each individual area. For example, if 20 points should be generated and the input map has 100 individual areas, 2000 points will be generated in total.

Attributes attached to **restrict** vector map are also transferred if the **layer** parameter is defined \> 0, see *[example](#stratified-random-sampling:-random-sampling-from-vector-map-by-attribute)* below.

## <span id="notes">NOTES</span>

Importantly, attributes will only be transferred if **layer** \> 0 (e.g., `layer=1`).

## <span id="examples">EXAMPLES</span>

All examples are based on the North Carolina sample dataset.

### <span id="generating-random-points-in-2d">Generating random points in 2D</span>

Generate 20 random points with binary attributes (only 0 or 1):

<div class="code">

    v.random output=binary_random npoints=20 zmin=0 zmax=1 column='binary'
    v.db.select binary_random
    cat|binary
    1|0.63495
    2|0.233421
    3|0.489302
    4|0.748264
    5|0.505556
    6|0.32975
    [...]

    v.univar -d binary_random
    Calculating geometric distances between 20 primitives...
    [...]
    minimum: 148.515
    maximum: 16572.8
    [...]

</div>

### <span id="generating-random-points-in-2d-with-binary-attributes">Generating random points in 2D with binary attributes</span>

Generate 20 random points with binary attributes (only 0 or 1):

<div class="code">

    v.random output=binary_random npoints=20 zmin=0 zmax=1 column='binary' column_type=integer
    v.db.select binary_random
    cat|binary
    1|0
    2|0
    3|0
    4|0
    5|1
    6|0
    [...]

</div>

### <span id="generating-random-points-in-3d">Generating random points in 3D</span>

Generate 20 random 3D points using a specific random seed:

<div class="code">

    v.random seed=52 output=height_random npoints=40 zmin=110 zmax=170 -z
    v.univar -d height_random
    Calculating geometric distances between 40 primitives...
    [...]
    minimum: 334.889
    maximum: 18351.9
    range: 18017
    sum: 5.38425e+06
    mean: 7266.2
    mean of absolute values: 7266.2
    population standard deviation: 3563.95
    [...]
    skewness: 0.34703

</div>

<img src="vrandom_z.png" data-border="1" />  
Random points with different X, Y, and Z coordinates

### <span id="generating-random-points-in-selected-areas">Generating random points in selected areas</span>

Generate 3 random points only in selected areas ("RALEIGH" related ZIP code areas):

<div class="code">

    v.random restrict=zipcodes_wake output=zipcodes_local_random_n3 npoints=3 where="ZIPNAME = 'RALEIGH'" -a

    # visualization
    d.mon wx0
    d.vect zipcodes_wake
    d.vect zipcodes_wake fcolor=yellow where="ZIPNAME = 'RALEIGH'"
    d.vect zipcodes_local_random_n3 color=red icon=basic/circle

</div>

<div align="center" style="margin: 10px">

[<img src="v_random_points_in_polygon.png" data-border="0" width="400" height="368" alt="v.random example" />](v_random_points_in_polygon.png)  
*Fixed number of random points generated in selected areas*

</div>

### <span id="generating-random-adjacent-areas">Generating random adjacent areas</span>

To generate random adjacent areas, first the centroids are generated as points, then a triangulation is run (North Carolina sample dataset:

<div class="code">

    g.region vector=nc_state
    v.random output=randpoints6k npoints=6000
    v.voronoi input=randpoints6k output=randareas6k
    v.info -t randareas6k
    v.category randareas6k option=print

    # plot vector areas
    d.mon wx0
    d.vect randareas6k -c

</div>

<img src="vrandom_polygons.png" data-border="1" />  
Random adjacent areas from random points (here: used as centroids)

To eventually obtain isolated areas, selected areas can be extracted with *[v.extract](v.extract.html)*.

These vector areas can also be rasterized:

<div class="code">

    # rasterize areas
    # note: rastermaps must result in at least 6k pixel in this example
    g.region vector=nc_state res=500 -p -a
    v.to.rast randareas6k out=randareas6k use=cat
    r.colors randareas6k color=random
    d.rast randareas6k

</div>

### <span id="random-sampling-from-raster-map">Random sampling from raster map</span>

Generate 20 random samples from a raster map:

<div class="code">

    g.region -p raster=elevation
    v.random output=random_samples npoints=20
    v.db.addtable map=random_samples columns='cat INTEGER, sample DOUBLE PRECISION'
    v.what.rast map=random_samples raster=elevation column=sample
    v.db.select random_samples
    cat|sample
    1|103.9935
    2|129.1266
    3|96.01388
    [...]

</div>

### <span id="random-sampling-from-vector-map">Random sampling from vector map</span>

Generate 20 random points and sample attribute data from geology (vector) map:

<div class="code">

    g.region -p vector=geology
    v.random output=random_samples npoints=20
    v.db.addtable map=random_samples columns='cat integer, geology varchar(100)'
    v.what.vect map=random_samples column=geology query_map=geology query_layer=1 query_column=GEO_NAME
    v.db.select random_samples
    cat|geology
    1|PzZm
    2|
    3|Zatm
    [...]

</div>

### <span id="stratified-random-sampling:-random-sampling-from-vector-map-by-attribute">Stratified random sampling: Random sampling from vector map by attribute</span>

Generate 20 random points restricted to forested areas:

<div class="code">

    g.region -p raster=landclass96
    r.to.vect -v input=landclass96 output=landclass96 type=area
    v.random restrict=landclass96 output=random_samples npoints=20 where="label = 'forest'" layer=1
    v.db.select map=random_samples
    cat|landclass96_cat|landclass96_label
    1|5|forest
    2|5|forest
    3|5|forest
    ...

</div>

<img src="vrandom_restricted_attr.png" data-border="1" />  
Random points only sampled in forested areas (stratified random sampling)

### <span id="stratified-random-sampling:-random-sampling-from-vector-map-with-spatial-constraints">Stratified random sampling: Random sampling from vector map with spatial constraints</span>

Generating n points for each individual area: in this example two random points in each water body:

<div class="code">

    g.region -p raster=landclass96
    r.to.vect -v input=landclass96 output=landclass96 type=area
    v.random restrict=landclass96 output=random_samples npoints=2 where="label = 'water'" layer=1 -a

</div>

<img src="vrandom_restricted_area.png" data-border="1" />  
Two random points sampled in each individual water body (stratified random sampling)

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.random](r.random.html), [v.db.addtable](v.db.addtable.html), [v.perturb](v.perturb.html), [v.sample](v.sample.html), [v.univar](v.univar.html), [v.what.rast](v.what.rast.html), [v.what.vect](v.what.vect.html)*

[SQL support in GRASS](sql.html)

## <span id="author">AUTHOR</span>

[James Darrell McCauley](http://mccauley-usa.com/) [\<darrell@mccauley-usa.com\>](mailto:darrell@mccauley-usa.com),  
when he was at: [Agricultural Engineering](http://ABE.www.ecn.purdue.edu/ABE/) [Purdue University](http://www.purdue.edu/)

## SOURCE CODE

Available at: [v.random source code](https://github.com/OSGeo/grass/tree/main/vector/v.random) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.random))

Latest change: Wednesday Oct 21 22:31:15 2026 in commit: 47597a929f1ee7b5aa2a9f9f38479f3431173bb7

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
