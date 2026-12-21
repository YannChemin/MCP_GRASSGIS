<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.ply.rectify*** - Imports PLY points, georeferences and exports them.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [export](keywords.html#export), [rectify](keywords.html#rectify)

## SYNOPSIS

<div id="name">

**v.ply.rectify**  

</div>

**v.ply.rectify --help**  

<div id="synopsis">

**v.ply.rectify** \[-**s**\] **input**=*name* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Also export point cloud shifted to center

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
Name of input PLY file

**output**=*name*  
Default is input name without .ply

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.ply.rectify* imports a PLY point cloud, georeferences and exports it. The first three vertex properties must be the x, y, z coordinates with property names "x", "y", "z", in this order.

A text file with Ground Control Points (GCPs) must exist in the same folder where the point cloud is located, and the textfile must have the same name like the point cloud, but ending on .txt instead of .ply.

The text file with GCPs must have the following format with one GCP per line:

<div class="code">

      x y z east north height status

</div>

with *x, y, z* as source coordinates and *east, north, height* as target coordinates. The *status* indicates whether to use a GCP (status is not zero) or not (status is zero). Entries must be separated by whitespace or tabs. Decimal delimiters must be points.

The georecitifictation method used is a 3D orthogonal rectification where angles are preserved. 3D objects are shifted, scaled and rotated, but no shear is introduced. Please read the output of the module, in particular the root mean square (RMS) errors.

*v.ply.rectify* optionally exports the georeferenced point cloud not only with real coordinates, but also with shifted coordinates (*-s* flag) for display in meshlab or similar software that can not deal with real coordinates. The exported PLY point clouds will be in the same folder like the input PLY point cloud.

## <span id="example">EXAMPLE</span>

With a point cloud file *pointcloud.ply* and associated control points in *pointcloud.txt*,

<div class="code">

    v.ply.rectify -s input=pointcloud.ply

</div>

will generate three files: *pointcloud_georef.ply* with the georeferenced point cloud, *pointcloud_georef_shifted.ply* with the georeferenced point cloud shifted to the coordinates' center, and *pointcloud_rms.csv* with the RMS errors of the control points.

## <span id="see-also">SEE ALSO</span>

*[v.in.ply](v.in.ply.html), [v.out.ply](v.out.ply.html), [v.rectify](https://grass.osgeo.org/grass-stable/manuals/v.rectify.html), [v.transform](https://grass.osgeo.org/grass-stable/manuals/v.transform.html)*

## <span id="author">AUTHOR</span>

Markus Metz

## SOURCE CODE

Available at: [v.ply.rectify source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.ply.rectify) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.ply.rectify))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
