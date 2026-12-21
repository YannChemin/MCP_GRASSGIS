<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.plane*** - Creates raster plane map given dip (inclination), aspect (azimuth) and one point.

## KEYWORDS

[raster](raster.html), [elevation](topic_elevation.html)

## SYNOPSIS

<div id="name">

**r.plane**  

</div>

**r.plane --help**  

<div id="synopsis">

**r.plane** **output**=*name* **dip**=*float* **azimuth**=*float* **easting**=*float* **northing**=*float* **elevation**=*float* \[**type**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**output**=*name* **\[required\]**  
Name for output raster map

**dip**=*float* **\[required\]**  
Dip of plane in degrees

Options: *-90-90*

Default: *0.0*

**azimuth**=*float* **\[required\]**  
Azimuth of the plane in degrees

Options: *0-360*

Default: *0.0*

**easting**=*float* **\[required\]**  
Easting coordinate of a point on the plane

**northing**=*float* **\[required\]**  
Northing coordinate of a point on the plane

**elevation**=*float* **\[required\]**  
Elevation coordinate of a point on the plane

**type**=*string*  
Type of raster map to be created

Storage type for resultant raster map

Options: *CELL, FCELL, DCELL*

Default: *FCELL*

**CELL**: Integer

**FCELL**: Single precision floating point

**DCELL**: Double precision floating point

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.plane* creates a tilted plane raster map given user-specified parameters for inclination, azimuth, and the geographic location of a point on the plane.  
The angle orientations of the *azimuth* parameter increase counter-clockwise, i.e., 0 degree = N, 45 degree = NW, 90 degree = W etc.

Increasing values of the *dip* parameter progressively lower (or dip) the northern half of the plane, and incline the southern half, assuming the *azimuth* parameter is held constant at 0 degrees.

## <span id="notes">NOTES</span>

`g.region -c` provides the easting and northing coordinates for the center of the current region.

*CELL* (integer) maps take less disk space than *FCELL*s (floating point), which in turn take up less space than *DCELL*s (double precision floating point).

## <span id="example">EXAMPLE</span>

A tilted plane in the North Carolina sample dataset region:

<div class="code">

    # set computational region
    g.region raster=elev_lid792_1m -p

    # get center coordinates as an example
    g.region -c
    # get terrain height at point
    r.what map=elev_lid792_1m coordinates=638650.0,220375.0
    # shows elevation: 116.7734

    # generate tilted plane
    r.plane myplane30 dip=30 az=75 east=638650.0 north=220375.0 \
            elev=116.7734 type=FCELL

</div>

<div align="center" style="margin: 10px">

[<img src="r_plane_3d.png" data-border="0" width="600" height="360" alt="r.plane example" />](r_plane_3d.png)  
*Figure: Tilted plane shown in NVIZ along with elevation map*

</div>

## <span id="authors">AUTHORS</span>

Stefan Jäger (1994), University of Heidelberg during a stay at USGS  
Updated to GRASS 5.7 by Michael Barton, Arizona State University  
Full rewrite for GRASS 7 by Glynn Clements

## SOURCE CODE

Available at: [r.plane source code](https://github.com/OSGeo/grass/tree/main/scripts/r.plane) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.plane))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
