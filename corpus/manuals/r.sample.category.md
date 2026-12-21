<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.sample.category*** - Create sampling points from each category in a raster map

## KEYWORDS

[raster](raster.html), [sampling](topic_sampling.html), [random](keywords.html#random), [points](keywords.html#points), [vector](keywords.html#vector), [stratified random sampling](keywords.html#stratified%20random%20sampling), [category](keywords.html#category)

## SYNOPSIS

<div id="name">

**r.sample.category**  

</div>

**r.sample.category --help**  

<div id="synopsis">

**r.sample.category** \[-**s**\] **input**=*name* **output**=*name* \[**sampled**=*name*\[,*name*,...\]\] **npoints**=*integer*\[,*integer*,...\] \[**random_seed**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
If number of cells in category \< npoints, skip category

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
Name of input raster map with categories (classes)

**output**=*name* **\[required\]**  
Name of output vector map with points at random locations

**sampled**=*name\[,*name*,...\]*  
Names of input raster maps to be sampled

**npoints**=*integer\[,*integer*,...\]* **\[required\]**  
Number of sampling points per category in the input map

You can provide multiple numbers, one for each category in input raster (sorted ascending)

**random_seed**=*integer*  
Seed for random number generator

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#generate-random-points" class="toc">Generate random points</a>
  - <a href="#create-a-table-with-values-sampled-from-rasters" class="toc">Create a table with values sampled from rasters</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.sample.category* generates points at random locations. Each category (class) in a raster map will contain specified number of random points.

Different number of points can be specified for different categories. For example, if there are categories 1, 4, 7 in the input raster map, and npoints=100,200,300, 100 points will be generated in category 1, 200 points in category 4 and 300 points in category 7. If only one number is specified, it will be used for every category.

## <span id="notes">NOTES</span>

Mask (*[r.mask](https://grass.osgeo.org/grass-stable/manuals/r.mask.html)*) to create points in areas with each category, thus mask cannot be active when the module is used.

Categories are identified based on current computational region.

## <span id="example">EXAMPLE</span>

### <span id="generate-random-points">Generate random points</span>

Generate three points at random location for each category (class) in the raster map:

<div class="code">

    g.region raster=landclass96
    r.sample.category input=landclass96 output=landclass_points npoints=3

</div>

Show the result:

<div class="code">

    d.rast map=landclass96
    d.vect map=landclass_points icon=basic/circle fill_color=aqua color=blue size=10

</div>

![](r.sample.category.png)  
Figure: Three random points in each category of landclass raster map

### <span id="create-a-table-with-values-sampled-from-rasters">Create a table with values sampled from rasters</span>

Create 2 random points per each category (class) in landclass96 raster and sample elevation and geology_30m rasters at these points:

<div class="code">

    r.sample.category input=landclass96 output=landclass_points sampled=elevation,geology_30m npoints=2

</div>

Look at the created data:

<div class="code">

    v.db.select landclass_points sep=comma

</div>

The result of *[v.db.select](https://grass.osgeo.org/grass-stable/manuals/v.db.select.html)* is CSV table which can be used, for example in a spreadsheet application:

<div class="code">

    cat,landclass96,elevation,geology_30m
    1,1,102.7855,270
    2,1,105.78,270
    3,2,114.5954,217
    4,2,137.4816,921
    5,3,71.19167,270
    6,3,93.33904,270
    7,4,76.41077,262
    8,4,97.54424,217
    9,5,138.455,405
    10,5,88.8075,270
    11,6,126.5298,217
    12,6,86.73177,217
    13,7,134.5381,217
    14,7,99.6844,270

</div>

## <span id="see-also">SEE ALSO</span>

*[v.sample](https://grass.osgeo.org/grass-stable/manuals/v.sample.html), [r.random](https://grass.osgeo.org/grass-stable/manuals/r.random.html), [r.random.cells](https://grass.osgeo.org/grass-stable/manuals/r.random.cells.html), [v.random](https://grass.osgeo.org/grass-stable/manuals/v.random.html), [v.what.rast](https://grass.osgeo.org/grass-stable/manuals/v.what.rast.html), [r.describe](https://grass.osgeo.org/grass-stable/manuals/r.describe.html)*

## <span id="authors">AUTHORS</span>

Vaclav Petras, [NCSU OSGeoREL](http://gis.ncsu.edu/osgeorel/),  
Anna Petrasova, [NCSU OSGeoREL](http://gis.ncsu.edu/osgeorel/)

## SOURCE CODE

Available at: [r.sample.category source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.sample.category) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.sample.category))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
