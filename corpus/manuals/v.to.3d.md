<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.to.3d*** - Performs transformation of 2D vector features to 3D.

## KEYWORDS

[vector](vector.html), [geometry](topic_geometry.html), [3D](keywords.html#3D)

## SYNOPSIS

<div id="name">

**v.to.3d**  

</div>

**v.to.3d --help**  

<div id="synopsis">

**v.to.3d** \[-**rt**\] **input**=*name* \[**layer**=*string*\] \[**type**=*string*\[,*string*,...\]\] **output**=*name* \[**column**=*name*\] \[**height**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Reverse transformation; 3D vector features to 2D

**-t**  
Do not copy attribute table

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

Default: *1*

**type**=*string\[,*string*,...\]*  
Input feature type

Options: *point, line, boundary, centroid*

Default: *point,line,boundary,centroid*

**output**=*name* **\[required\]**  
Name for output vector map

**column**=*name*  
Name of attribute column used for height

Can be used for reverse transformation, to store height of points

**height**=*float*  
Fixed height for 3D vector features

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#transform-2d-vector-features-to-3d" class="toc">Transform 2D vector features to 3D</a>
  - <a href="#transform-3d-vector-features-to-2d" class="toc">Transform 3D vector features to 2D</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *v.to.3d* module is used to transform 2D vector features to 3D. Height (z-coordinate) of 3D vector features can be specified by **height** parameter as fixed value or by **column** parameter.

The flag **-r** enables to perform reverse transformation, i.e., transform 3D vector to 2D by omitting z-coordinate. The height of input 3D features can be optionally stored in **column**.

## <span id="notes">NOTES</span>

When transforming 2D vector features to 3D based on attribute, all NULL values are silently converted to height 0.0.

The reverse transformation, 2D to 3D, is possible for points and lines. In the case of lines, the reverse transformation should be used only when all vertices of a line have the same z-coordinate (for example contours).

## <span id="examples">EXAMPLES</span>

### <span id="transform-2d-vector-features-to-3d">Transform 2D vector features to 3D</span>

<div class="code">

    # convert z-values from string to double
    v.db.addcolumn map=geodetic_pts columns="Z_VALUE_D double precision"
    v.db.update map=geodetic_pts column=Z_VALUE_D qcolumn=Z_VALUE
    v.db.select map=geodetic_pts columns=cat,Z_VALUE,Z_VALUE_D

    # convert 2D vector point map to 3D based on attribute
    v.to.3d input=geodetic_pts out=geodetic_pts_3d column=Z_VALUE_D

</div>

### <span id="transform-3d-vector-features-to-2d">Transform 3D vector features to 2D</span>

<div class="code">

    v.to.3d -rt input=elev_lid792_bepts output=elev_lid_2d

</div>

## <span id="see-also">SEE ALSO</span>

*[v.transform](v.transform.html), [v.extrude](v.extrude.html), [v.drape](v.drape.html)*

## <span id="author">AUTHOR</span>

Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.to.3d source code](https://github.com/OSGeo/grass/tree/main/vector/v.to.3d) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.to.3d))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
