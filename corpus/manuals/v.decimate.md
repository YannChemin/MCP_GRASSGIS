<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.decimate*** - Decimates a point cloud  
Copies points from one vector to another while applying different decimations

## KEYWORDS

[vector](vector.html), [LIDAR](topic_LIDAR.html), [generalization](keywords.html#generalization), [decimation](keywords.html#decimation), [extract](keywords.html#extract), [select](keywords.html#select), [points](keywords.html#points), [level1](keywords.html#level1)

## SYNOPSIS

<div id="name">

**v.decimate**  

</div>

**v.decimate --help**  

<div id="synopsis">

**v.decimate** \[-**gfczxbt**\] **input**=*name* \[**layer**=*string*\] **output**=*name* \[**zrange**=*min,max*\] \[**cats**=*range*\] \[**skip**=*integer*\] \[**preserve**=*integer*\] \[**offset**=*integer*\] \[**limit**=*integer*\] \[**zdiff**=*float*\] \[**cell_limit**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Apply grid-based decimation

**-f**  
Use only first point in grid cell during grid-based decimation

**-c**  
Only one point per cat in grid cell

**-z**  
Use z in grid decimation

**-x**  
Store only the coordinates, throw away categories

Do not story any categories even if they are present in input data

**-b**  
Do not build topology

Advantageous when handling a large number of points

**-t**  
Do not create attribute table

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
Name of input vector map

Or data source for direct OGR access

**layer**=*string*  
Layer number or name ('-1' for all layers)

A single vector map can be connected to multiple database tables. This number determines which table to use. When used with direct OGR access this is the layer name.

Default: *-1*

**output**=*name* **\[required\]**  
Name for output vector map

**zrange**=*min,max*  
Filter range for z data (min,max)

**cats**=*range*  
Category values

Example: 1,3,7-9,13

**skip**=*integer*  
Throw away every n-th point

For example, 5 will import 80 percent of points. If not specified, all points are copied

**preserve**=*integer*  
Preserve only every n-th point

For example, 4 will import 25 percent of points. If not specified, all points are copied

**offset**=*integer*  
Skip first n points

Skips the given number of points at the beginning.

**limit**=*integer*  
Copy only n points

Copies only the given number of points

**zdiff**=*float*  
Minimal difference of z values

Minimal difference between z values in grid-based decimation

**cell_limit**=*integer*  
Preserve only n points per grid cell

Preserves only the given number of points per grid cell in grid-based decimation

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.decimate* reduces number of points in the input vector map and copies them over to the output vector map. Different point decimation techniques can be applied to reduce the number of points.

Two main decimation techniques are:

- count-based decimation (**skip**, **preserve**, **offset** and **limit** options)
- grid-based decimation (**-g** flag)

The grid-based decimation will remove points based on:

- similar z coordinates (**-z** flag and **zdiff** option)
- same categories (**-c** flag)
- count of points (**-f** flag and **cell_limit** option)

The grid-based decimation is currently using a 2D grid, so the points are placed and compared within this 2D grid. The comparison can happen using z coordinates or categories. Note that although the grid is only 2D, the module works with 3D points.

The grid-based decimation extent and resolution depend on the current computational region as set by *[g.region](g.region.html)*. As a consequence, the output is limited only to computational region in this case.

TODO: Currently, any output is limited by the region.

The count-based decimation result highly depends on how the data are ordered in the input. This applies especially to **offset** and **limit** options where the resulting shape and densities can be surprising. The options **skip** and **preserve** are influenced by order of points in a similar way but they usually keep relative density of points (which may or may not be desired). On the other hand, the grid-based decimation will generally result in more even density of output points (see Figure 1).

Besides decimation, point count can be reduced by applying different selections or filters, these are:

- selection by category (**cats** option)
- selection by z values (**zrange** option)

## <span id="notes">NOTES</span>

The grid-based decimation requires all points which will be saved in output to fit into the computer's memory (RAM). It is advantageous to have the region only in the area with the points, otherwise unnecessary memory is allocated. Higher (finer) resolutions and higher amount of preserved points per cell require more memory. The count-based decimation has no limitation regarding the available memory.

Significant speed up can be gained using **-b** flag which disables building of topology for the output vector map. This may limit the use of the vector map by some modules, but for example, this module works without topology as well.

## <span id="examples">EXAMPLES</span>

Keep only every forth point, throw away the rest:

<div class="code">

    v.decimate input=points_all output=points_decimated_every_4 preserve=4

</div>

Keep only points within a grid cell (given by the current computational region) which has unique categories (e.g. LIDAR classes):

<div class="code">

    v.decimate input=points_all output=points_decimated_unique_cats layer=1 -g -c

</div>

![](v_decimate_original.png) ![](v_decimate_count.png) ![](v_decimate_grid_cat.png)

*Figure 1: Comparison of original points, decimation result with every forth point preserved, and grid-based decimation result with points with unique categories in each grid cell*

Keep only points with category 2 and keep only approximately 80% of the points:

<div class="code">

    v.decimate input=points_all output=points_decimated_ skip=5 cats=2 layer=1

</div>

## <span id="references">REFERENCES</span>

- Petras, V., Petrasova, A., Jeziorska, J., Mitasova, H. (2016). Processing UAV and LiDAR point clouds in grass GIS. The International Archives of Photogrammetry, Remote Sensing and Spatial Information Sciences, 41, 945 ([DOI](https://doi.org/10.5194/isprsarchives-XLI-B7-945-2016))

## <span id="see-also">SEE ALSO</span>

*[v.extract](v.extract.html), [v.outlier](v.outlier.html), [v.select](v.select.html), [v.category](v.category.html), [v.build](v.build.html), [v.in.pdal](v.in.pdal.html), [g.region](g.region.html)*

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [v.decimate source code](https://github.com/OSGeo/grass/tree/main/vector/v.decimate) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.decimate))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
