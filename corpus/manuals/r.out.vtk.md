<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.vtk*** - Converts raster maps into the VTK-ASCII format.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [output](keywords.html#output), [VTK](keywords.html#VTK)

## SYNOPSIS

<div id="name">

**r.out.vtk**  

</div>

**r.out.vtk --help**  

<div id="synopsis">

**r.out.vtk** \[-**pstvoc**\] \[**input**=*name*\[,*name*,...\]\] \[**output**=*name*\] \[**elevation**=*name*\] \[**null**=*float*\] \[**z**=*float*\] \[**rgbmaps**=*string*\[,*string*,...\]\] \[**vectormaps**=*string*\[,*string*,...\]\] \[**zscale**=*float*\] \[**precision**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Create VTK point data instead of VTK cell data (if no elevation map is given)

**-s**  
Use structured grid for elevation (not recommended)

**-t**  
Use polydata-trianglestrips for elevation grid creation

**-v**  
Use polydata-vertices for elevation grid creation (to use with vtkDelauny2D)

**-o**  
Scale factor affects the origin (if no elevation map is given)

**-c**  
Correct the coordinates to match the VTK-OpenGL precision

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

**input**=*name\[,*name*,...\]*  
Raster map(s) to be converted to VTK-ASCII data format

**output**=*name*  
Name for VTK-ASCII output file

**elevation**=*name*  
Name of input elevation raster map

**null**=*float*  
Value to represent no data cell

Default: *-99999.99*

**z**=*float*  
Constant elevation (if no elevation map is specified)

Default: *0.0*

**rgbmaps**=*string\[,*string*,...\]*  
Three (r,g,b) raster maps to create RGB values \[redmap,greenmap,bluemap\]

**vectormaps**=*string\[,*string*,...\]*  
Three (x,y,z) raster maps to create vector values \[xmap,ymap,zmap\]

**zscale**=*float*  
Scale factor for elevation

Default: *1.0*

**precision**=*integer*  
Number of significant digits (floating point only)

Options: *0-20*

Default: *12*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#difference-between-point--and-celldata" class="toc">Difference between point- and celldata</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#simple-spearfish-example" class="toc">Simple Spearfish example</a>
  - <a href="#north-carolina-sample-dataset-example-with-rgb-data" class="toc">North Carolina sample dataset example with RGB data</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

Outputs *raster* maps in *VTK-ASCII* format. *Map's* are valid raster map's in the current mapset. *output* is the name of an VTK-ASCII file which will be written in the current working directory. If *output* is not specified then **stdout** is used. The module is sensitive to region settings (set with g.region).

Elevation, scaling, point/celldata, vector and RGB Data are supported. If the map is in LL projection, the elevation values will automatically scaled to degrees. It is supposed that the elevation values are provided in meters. If the elevation values are in a different unit than meters, use the scale parameter to convert the units.

If no elevation map is given, the user can set the height of the map by one value. Point or cell data are available. Also scaling is supported for this elevation value. The elevation value must be provided in meters.

The RGB input requires three raster maps: red, green, blue - in this order. The maps must have values between 0 and 255, otherwise you will get lots of warnings and the values are set to 0. More than one RGB dataset (3 maps) is not supported.

The vector input requires three raster maps: x, y, z -- defining the vector coordinates - in this order. More than one vector dataset (3 maps) is not supported.

## <span id="notes">NOTES</span>

This filter generates:

- *structured points* with *celldata* or *pointdata* if no elevationfile is given
- *structured grid* (not recommended) with *pointdata* if an elevationfile is given
- *polydataset* with *pointdata* if an elevationfile is given (default)

and puts this in a simple VTK-ASCII file. Nor XML or binary output are supported. It is possible to choose more then one raster map to be written to the VTK-ASCII file. Each cell-/pointdata is named like the raster map it represents. You can visualize this file with the *[VTK Toolkit](https://vtk.org/)*, *[Paraview](https://www.paraview.org/)* and *[MayaVi](https://github.com/enthought/mayavi)* which are based on VTK. If you have a raster map with partly no data, use the threshold filter in paraview to visualize the valid data. Just filter all data which is greater/lesser than the chosen null value in the VTK-ASCII file.  
If elevation map is chosen, a polygonal grid is created with *quads*, but the user can choose also *triangle strips* or *vertices*. These dataformats a documented at *[VTK Toolkit](https://vtk.org/)*.

If the "-c" flag is used and the data should be visualised together with other data exported via \*.out.vtk modules, be sure the "-c" flag was also set in these modules. But this will only work with data from the SAME location (The reference point for the coordinates transformation is based on the center point of the default region).

### <span id="difference-between-point--and-celldata">Difference between point- and celldata</span>

r.out.vtk can export raster cells with different representations.

- *pointdata* -- the cells/values are represented by the center of the cell. Instead of cells, points are created. Each point can hold different values, but the user can only visualize one value at a time. These points can be connected in different ways.
- *celldata* -- is only provided if no elevation map is given. The cells are created with the same height and width as in GRASS. Each cell can hold different values, but the user can only visualize one value at a time.

## <span id="example">EXAMPLE</span>

### <span id="simple-spearfish-example">Simple Spearfish example</span>

<div class="code">

    # set region
    g.region n=4926970 s=4914857 w=591583 e=607793 res=50 -p

    # export the data
    r.out.vtk input=elevation.10m,slope,aspect elevation=elevation.10m output=/tmp/out.vtk

    # visualize in Paraview or other VTK viewer:
    paraview --data=/tmp/out.vtk

</div>

### <span id="north-carolina-sample-dataset-example-with-rgb-data">North Carolina sample dataset example with RGB data</span>

<div class="code">

    # set the region to the statewide North Carolina elevation map
    g.region raster=elev_state_500m -p

    # use r.in.wms with the -b flag to fetch RGB satellite imagery from
    # NASA GIBS as separate .red, .green and .blue rasters
    r.in.wms -b layers=BlueMarble_ShadedRelief_Bathymetry \
                url=https://gibs.earthdata.nasa.gov/wms/epsg4326/best/wms.cgi \
                output=wms_blue_marble

    # export the data to VTK
    r.out.vtk rgbmaps=wms_blue_marble.red,wms_blue_marble.green,wms_blue_marble.blue \
              elevation=elev_state_500m output=/tmp/out.vtk

    # visualize in Paraview or other VTK viewer:
    paraview --data=/tmp/out.vtk

</div>

**Paraview RGB visualization notes**

To achieve proper RGB overlay:

- In Paraview, click "Apply"
- Select the "Display" tab and choose "Color by" to switch from input scalars to rgb scalars
- Disable the "Map Scalars" check button in the display tab to avoid the use of a lookup table

## <span id="see-also">SEE ALSO</span>

*[r3.out.vtk](r3.out.vtk.html), [r.out.ascii](r.out.ascii.html), [g.region](g.region.html)*  
[GRASS and Paraview Wiki page](https://grasswiki.osgeo.org/wiki/GRASS_and_Paraview)

## <span id="author">AUTHOR</span>

Soeren Gebbert

## SOURCE CODE

Available at: [r.out.vtk source code](https://github.com/OSGeo/grass/tree/main/raster/r.out.vtk) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.out.vtk))

Latest change: Friday Oct 09 11:04:02 2026 in commit: 93a6e41e27d67b629245508e10f4f1158dcc70e3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
