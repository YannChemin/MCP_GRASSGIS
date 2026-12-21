<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.transform*** - Performs an affine transformation (shift, scale and rotate) on vector map.

## KEYWORDS

[vector](vector.html), [transformation](topic_transformation.html), [geometry](keywords.html#geometry), [GCP](keywords.html#GCP)

## SYNOPSIS

<div id="name">

**v.transform**  

</div>

**v.transform --help**  

<div id="synopsis">

**v.transform** \[-**twxyab**\] **input**=*name* \[**layer**=*string*\] **output**=*name* \[**xshift**=*float*\] \[**yshift**=*float*\] \[**zshift**=*float*\] \[**xscale**=*float*\] \[**yscale**=*float*\] \[**zscale**=*float*\] \[**zrotation**=*float*\] \[**columns**=*name*\[,*name*,...\]\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Shift all z values to bottom=0

**-w**  
Swap coordinates x, y and then apply other parameters

**-x**  
Swap coordinates x, z and then apply other parameters

**-y**  
Swap coordinates y, z and then apply other parameters

**-a**  
Swap coordinates after the other transformations

**-b**  
Do not build topology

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

**xshift**=*float*  
Shifting value for x coordinates

Default: *0.0*

**yshift**=*float*  
Shifting value for y coordinates

Default: *0.0*

**zshift**=*float*  
Shifting value for z coordinates

Default: *0.0*

**xscale**=*float*  
Scaling factor for x coordinates

Default: *1.0*

**yscale**=*float*  
Scaling factor for y coordinates

Default: *1.0*

**zscale**=*float*  
Scaling factor for z coordinates

Default: *1.0*

**zrotation**=*float*  
Rotation around z axis in degrees (counter-clockwise)

Default: *0.0*

**columns**=*name\[,*name*,...\]*  
Name of attribute column(s) used as transformation parameters

Format: parameter:column, e.g. xshift:xs,yshift:ys,zrot:zr

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#dxf/dwg-drawings" class="toc">DXF/DWG drawings</a>
  - <a href="#extrude-2d-vector-points-to-3d-based-on-attribute-column-values" class="toc">Extrude 2D vector points to 3D based on attribute column values</a>
  - <a href="#extrude-2d-vector-points-to-3d-based-on-attribute-column-values" class="toc">Extrude 2D vector points to 3D based on attribute column values</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.transform* performs an affine transformation (translate and rotate) of a vector map. An affine transform includes one or several linear transformations (scaling, rotation) and translation (shifting). Several linear transformations can be combined in a single operation. The command can be used to georeference unreferenced vector maps or to modify existing geocoded maps.

## <span id="notes">NOTES</span>

Coordinate transformation based on Ground Control Points (GCPs) is done by *[v.rectify](v.rectify.html)* and not supported by *v.transform*.

Transformation parameters (i.e. *xshift*, *yshift*, etc.) can be fetched from attribute table connected to the vector map. In this case vector objects can be transformed with different parameters based on their category number. If the parameter cannot be fetched from the table, default value is used instead.

Note that the transformation matrix can be printed by *[m.transform](m.transform.html)*.

## <span id="example">EXAMPLE</span>

### <span id="dxf/dwg-drawings">DXF/DWG drawings</span>

Most DXF/DWG drawings are done within XY coordinate space. To transform them to a national grid, we can use *v.transform* together with *v.rectify* and a first-order transformation.

<div class="code">

    v.transform -t in=watertowerXY out=watertower_z zscale=0.04 zshift=1320
    v.rectify in=watertower_z out=watertowerUTM points=wt.points order=1

</div>

### <span id="extrude-2d-vector-points-to-3d-based-on-attribute-column-values">Extrude 2D vector points to 3D based on attribute column values</span>

Spearfish example with manual table editing for vertical shift:

<div class="code">

    # work on own map copy:
    g.copy vect=archsites@PERMANENT,myarchsites
    # add new 'zs' column to later store height of each site:
    v.db.addcolumn myarchsites col="zs double precision"
    v.db.update myarchsites layer=1 column=zs value="cat * 1000"

    # perform z transformation:
    v.transform -t input=archsites output=myarchsites3d column="zshift:zs" table="archsites_t"
    # drop table containing transformation parameters:
    echo "drop table archsites_t" | db.execute

</div>

The resulting map is a 3D vector map.

### <span id="extrude-2d-vector-points-to-3d-based-on-attribute-column-values">Extrude 2D vector points to 3D based on attribute column values</span>

Spearfish example with automated elevation extraction for vertical shift:

<div class="code">

    # work on own map copy:
    g.copy vect=archsites@PERMANENT,myarchsites
    # add new 'zs' column to later store height of each site:
    v.db.addcolumn myarchsites col="zs double precision"

    # set region to elevation map and fetch individual heights:
    g.region raster=elevation.10m -p
    v.what.rast myarchsites rast=elevation.10m col=zs
    # verify:
    v.db.select myarchsites

    # perform transformation to 3D
    v.transform -t myarchsites output=myarchsites3d column="zshift:zs" layer=1
    # drop table containing transformation parameters
    v.db.dropcolumn myarchsites3d col=zs

</div>

The resulting map is a 3D vector map.

## <span id="see-also">SEE ALSO</span>

*[m.transform](m.transform.html), [i.rectify](i.rectify.html), [v.rectify](v.rectify.html), [r.region](r.region.html)*

## <span id="authors">AUTHORS</span>

Radim Blazek, ITC-irst, Trento, Italy,  
Column support added by Martin Landa, FBK-irst (formerly ITC-irst), Trento, Italy (2007/09)

## SOURCE CODE

Available at: [v.transform source code](https://github.com/OSGeo/grass/tree/main/vector/v.transform) ([history](https://github.com/OSGeo/grass/commits/main/vector/v.transform))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
