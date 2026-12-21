<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.stats*** - Calculates vector statistics

## KEYWORDS

[vector](vector.html), [statistics](topic_statistics.html), [shape](keywords.html#shape)

## SYNOPSIS

<div id="name">

**v.stats**  

</div>

**v.stats --help**  

<div id="synopsis">

**v.stats** \[-**r**\] **vector**=*name* \[**layer**=*integer*\] \[**rasters**=*name*\[,*name*,...\]\] \[**zones**=*name*\] \[**rprefix**=*string*\[,*string*,...\]\] \[**skipshape**=*string*\[,*string*,...\]\] \[**skipunivar**=*string*\[,*string*,...\]\] \[**shpcsv**=*string*\] \[**rstcsv**=*string*\[,*string*,...\]\] \[**rstpercentile**=*integer*\] \[**newlayer**=*integer*\] \[**newlayername**=*string*\] \[**newtabname**=*string*\] \[**separator**=*string*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Read from existing CSV files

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

**vector**=*name* **\[required\]**  
Name of vector map

Name of input vector map

**layer**=*integer*  
Vector layer

Default: *1*

**rasters**=*name\[,*name*,...\]*  
Name of input raster maps

**zones**=*name*  
Name of raster zones map

**rprefix**=*string\[,*string*,...\]*  
Raster prefixes

**skipshape**=*string\[,*string*,...\]*  
Skip shape columns

Default: *area_id*

**skipunivar**=*string\[,*string*,...\]*  
Skip shape columns

Default: *label,all_cells,non_null_cells,null_cells,mean_of_abs,sum,sum_abs*

**shpcsv**=*string*  
CSV with the vector statistics of the shape

**rstcsv**=*string\[,*string*,...\]*  
CSV with the statistics of the raster maps

**rstpercentile**=*integer*  
Raster percentile to use

Default: *90*

**newlayer**=*integer*  
New vector layer that will be add to the vector map

Default: *2*

**newlayername**=*string*  
New vector layer that will be add to the vector map

**newtabname**=*string*  
New vector layer that will be add to the vector map

**separator**=*string*  
New vector layer that will be add to the vector map

Default: *;*

**nprocs**=*integer*  
Number of process that will be used

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *v.stats* calculates vector statistics.

## <span id="author">AUTHOR</span>

Pietro Zambelli (University of Trento)

## SOURCE CODE

Available at: [v.stats source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.stats) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.stats))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
