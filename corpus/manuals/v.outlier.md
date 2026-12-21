<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.outlier*** - Removes outliers from vector point data.

## KEYWORDS

[vector](vector.html), [statistics](topic_statistics.html), [extract](keywords.html#extract), [select](keywords.html#select), [filter](keywords.html#filter), [LIDAR](keywords.html#LIDAR)

## SYNOPSIS

<div id="name">

**v.outlier**  

</div>

**v.outlier --help**  

<div id="synopsis">

**v.outlier** \[-**e**\] **input**=*name* **output**=*name* **outlier**=*name* \[**qgis**=*name*\] \[**ew_step**=*float*\] \[**ns_step**=*float*\] \[**lambda**=*float*\] \[**threshold**=*float*\] \[**filter**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Estimate point density and distance

Estimate point density and distance for the input vector points within the current region extends and quit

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

**output**=*name* **\[required\]**  
Name for output vector map

**outlier**=*name* **\[required\]**  
Name for output outlier vector map

**qgis**=*name*  
Name for vector map for visualization in QGIS

**ew_step**=*float*  
Length of each spline step in the east-west direction

Default: 10 \* east-west resolution

**ns_step**=*float*  
Length of each spline step in the north-south direction

Default: 10 \* north-south resolution

**lambda**=*float*  
Tykhonov regularization weight

Default: *0.1*

**threshold**=*float*  
Threshold for the outliers

Default: *50*

**filter**=*string*  
Filtering option

Options: *both, positive, negative*

Default: *both*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#basic-outlier-removal" class="toc">Basic outlier removal</a>
  - <a href="#basic-outlier-removal" class="toc">Basic outlier removal</a>
  - <a href="#north-carolina-dataset-example" class="toc">North Carolina dataset example</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.outlier* removes outliers in a 3D point cloud. By default, the outlier identification is done by a bicubic spline interpolation of the observation with a high regularization parameter and a low resolution in south-north and east-west directions. Those points that differ in an absolute value more than the given threshold from a fixed value, reckoned from its surroundings by the interpolation, are considered as an outlier, and hence are removed.

The *filter* option specifies if all outliers will be removed (default), or only positive or only negative outliers. Filtering out only positive outliers can be useful to filter out vegetation returns (e.g. from forest canopies) from LIDAR point clouds, in order to extract digital terrain models (DTMs). Filtering out only negative outliers can be useful to estimate vegetation height.

There is a flag to create a vector that can be visualized in QGIS. That means that topology is built and the z coordinate is considered as a category.

## <span id="examples">EXAMPLES</span>

### <span id="basic-outlier-removal">Basic outlier removal</span>

<div class="code">

    v.outlier input=vector_map output=vector_output outlier=vector_outlier thres_O=25

</div>

In this case, a basic outlier removal is done with a threshold of 25 m.

### <span id="basic-outlier-removal">Basic outlier removal</span>

<div class="code">

    v.outlier input=vector_map output=vector_output outlier=vector_outlier qgis=vector_qgis

</div>

Now, the outlier removal uses the default threshold and there is also an output vector available for visualization in QGIS (<http://www.qgis.org>).

### <span id="north-carolina-dataset-example">North Carolina dataset example</span>

<div class="code">

    v.outlier input=elev_lid792_bepts output=elev_lid792_bepts_nooutliers \
      outlier=elev_lid792_bepts_outliers ew_step=5 ns_step=5 thres_o=0.1

</div>

## <span id="notes">NOTES</span>

This module is designed to work with LIDAR data, so not topology is built but in the QGIS output.

## <span id="see-also">SEE ALSO</span>

*[v.surf.bspline](v.surf.bspline.html)*

## <span id="authors">AUTHORS</span>

Original version of the program in GRASS 5.4:  
Maria Antonia Brovelli, Massimiliano Cannata, Ulisse Longoni and Mirko Reguzzoni  
  
Updates for GRASS 6:  
Roberto Antolin

## SOURCE CODE

Available at: [v.outlier source code](https://github.com/OSGeo/grass/tree/main/vector/v.outlier) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.outlier))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
