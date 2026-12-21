<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.spreadpath*** - Recursively traces the least cost path backwards to cells from which the cumulative cost was determined.

## KEYWORDS

[raster](raster.html), [fire](topic_fire.html), [cumulative costs](keywords.html#cumulative%20costs)

## SYNOPSIS

<div id="name">

**r.spreadpath**  

</div>

**r.spreadpath --help**  

<div id="synopsis">

**r.spreadpath** **x_input**=*name* **y_input**=*name* \[**coordinates**=*east,north*\[,*east,north*,...\]\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**x_input**=*name* **\[required\]**  
Name of raster map containing back-path easting information

**y_input**=*name* **\[required\]**  
Name of raster map containing back-path northing information

**coordinates**=*east,north\[,*east,north*,...\]*  
The map E and N grid coordinates of starting points

**output**=*name* **\[required\]**  
Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#parameters:" class="toc">Parameters:</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.spreadpath* is part of the wildfire simulation toolset. Preparational steps for the fire simulation are the calculation of the rate of spread (ROS) with *r.ros*, and the creating of spread map with *r.spread*. Eventually, the fire path(s) based on starting point(s) are calculated with *r.spreadpath*.

*r.spreadpath* recursively traces the least cost path backwards to the origin, given backlink information input map layers and target locations from where paths are to be traced. The backlink information map layers record each cell's backlink UTM northing (the y_input) and easting (the x_input) coordinates from which the cell's cumulative cost was determined.

The backlink inputs can be generated from another GRASS raster program *r.spread*. One of the major applications of *r.spreadpath* along with *r.spread* is to accurately find the least cost corridors and/or paths on a raster setting. More information on *r.spread* and *r.spreadpath* can be found in Xu (1994).

## <span id="parameters:">Parameters:</span>

**x_input=***name*  
Name of input raster map layer containing backlink UTM easting coordinates.

**y_input=***name*  
Name of input raster map layer containing backlink UTM northing coordinates.

**coordinates =***x,y\[,x,y,x,y, ...\]*  
Each x,y coordinate pair gives the easting and northing (respectively) geographic coordinates of a target point from which to backwards trace the least cost path. As many points as desired can be entered by the user.

**output=***name*  
Name of raster map layer to contain output. Also can be used as the map layer of the input target points. If so used, the input target point map will be overwritten by the output.

## <span id="references">REFERENCES</span>

- Xu, Jianping, 1994, Simulating the spread of wildfires using a geographic information system and remote sensing, Ph. D. Dissertation, Rutgers University, New Brunswick, New Jersey ([ref](https://dl.acm.org/citation.cfm?id=921466)).

## <span id="see-also">SEE ALSO</span>

*[r.spread](r.spread.html), [r.ros](r.ros.html)* Sample data download: [firedemo.sh](https://grass.osgeo.org/sampledata/firedemo_grass7.sh) (run this script within the "Fire simulation data set" project).

## <span id="authors">AUTHORS</span>

Jianping Xu and Richard G. Lathrop, Jr., Center for Remote Sensing and Spatial Analysis, Rutgers University.

## SOURCE CODE

Available at: [r.spreadpath source code](https://github.com/OSGeo/grass/tree/main/raster/r.spreadpath) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.spreadpath))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
