<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.profile.points*** - Creates a profile (transect) from points

## KEYWORDS

[vector](vector.html), [points](topic_points.html), [profile](keywords.html#profile), [transect](keywords.html#transect), [lidar](keywords.html#lidar), [point cloud](keywords.html#point%20cloud)

## SYNOPSIS

<div id="name">

**v.profile.points**  

</div>

**v.profile.points --help**  

<div id="synopsis">

**v.profile.points** \[-**z**\] \[**line_input**=*name*\] \[**coordinates**=*east,north*\[,*east,north*,...\]\] \[**point_input**=*name*\] \[**file_input**=*name*\] **output**=*name* \[**width**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-z**  
Start the z coordinates at 0 instead of the actual height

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

**line_input**=*name*  
Vector map with a single line (with 2 points)

Vector line prepared ahead

**coordinates**=*east,north\[,*east,north*,...\]*  
Line coordinates (x,y,x,y)

Two pairs of coordinates as an alternative to a vector line

**point_input**=*name*  
Vector map with points

Or data source for direct OGR access

**file_input**=*name*  
LAS (or LAZ) file with a point cloud

Name of input file

**output**=*name* **\[required\]**  
Name for output vector map

**width**=*float*  
Width of profile in map units

Default width is 5% of the profile length

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#workflow-in-gui" class="toc">Workflow in GUI</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.profile.points* creates profile (transect) from vector point map or a lidar point cloud stored in a LAS file. A LAS (or LAZ) file is imported with *v.in.pdal* limited to the bounding box of the profile area and then clipped to the profile area. When *v.in.pdal* is not available, *v.in.lidar* is used instead.

<div align="center" style="margin: 10px">

![r.profile.points sample output](v_profile_points.png)  
*Figure: Profile (transect) of a lidar point cloud, closer points are darker, further points are lighter*

</div>

### <span id="workflow-in-gui">Workflow in GUI</span>

First Map Display should contain some base layers such as point density raster or digital elevation model. First Map Display should contain the resulting profile or profiles. Optionally a grid overlay can be added. The "Zoom to selected map layers" button in the Map Display toolbar should be used to zoom to the newly created profile. The **coordinates** option in the Line tab can be activated, deactivated, or cleared during the work as need.

<div align="center" style="margin: 10px">

[<img src="v_profile_points_workspace.png" width="600" alt="r.profile.points sample output" />](v_profile_points_workspace.png)  
*Figure: Creating the profile in GUI: running module from the top left window; selecting line points in the Map Display in the top right; resulting profile in the bottom.*

</div>

## <span id="notes">NOTES</span>

ASCII files such as CSV can be profiled after import and raster maps can be profiles after conversion to vector points. It is advantageous to limit the import or the conversion just to the area of interest to avoid unnecessary overhead.

## <span id="example">EXAMPLE</span>

<div class="code">

    v.profile.points file_input=.../points.las output=points_profile width=5 \
        coordinates=2090904,731231,2091435,731252

</div>

## <span id="see-also">SEE ALSO</span>

*[v.in.lidar](v.in.lidar.html), [v.in.pdal](v.in.pdal.html), [v.select](v.select.html), [v.transform](v.transform.html)*

## <span id="authors">AUTHORS</span>

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [v.profile.points source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.profile.points) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.profile.points))

Latest change: Wednesday Oct 28 22:35:56 2026 in commit: d9402b0c0968a937aa2f7213638dd419468c1f8b

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
