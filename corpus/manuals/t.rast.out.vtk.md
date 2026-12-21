<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.out.vtk*** - Exports space time raster dataset as VTK time series.

## KEYWORDS

[temporal](temporal.html), [export](topic_export.html), [output](keywords.html#output), [raster](keywords.html#raster), [VTK](keywords.html#VTK), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rast.out.vtk**  

</div>

**t.rast.out.vtk --help**  

<div id="synopsis">

**t.rast.out.vtk** \[-**pcg**\] **input**=*name* **directory**=*string* \[**elevation**=*name*\] \[**where**=*sql_query*\] \[**null**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Create VTK point data instead of VTK cell data (if no elevation map is given)

**-c**  
Correct the coordinates to fit the VTK-OpenGL precision

**-g**  
Export files using the space time dataset granularity for equidistant time between maps, where statement will be ignored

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
Name of the input space time raster dataset

**directory**=*string* **\[required\]**  
Path to the export directory

**elevation**=*name*  
Name of input elevation raster map

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**null**=*float*  
Value to represent no data cell

Default: *-99999.99*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.rast.out.vtk* exports all maps registered in a space time raster datasets as VTK legacy files using a numerical numbering scheme. The VTK files can be visualized with any VTK based visualize. Our preferred tool is ParaView. The VTK legacy files are created using **r.out.vtk**.

## <span id="example">EXAMPLE</span>

In this simple example we create several raster maps with random values and one elevation map. The random value raster maps are registered in a space time raster dataset. All maps of this space time raster dataset are exported using **t.rast.out.vtk** into the directory **/tmp/export**.

<div class="code">

    mkdir /tmp/export
    t.rast.out.vtk input=precip_abs directory=/tmp/export/ elevation=elevation

    ls -1 /tmp/export
    000000_tempmean_monthly.vtk
    000001_tempmean_monthly.vtk
    000002_tempmean_monthly.vtk
    000003_tempmean_monthly.vtk
    000004_tempmean_monthly.vtk
    000005_tempmean_monthly.vtk
    000006_tempmean_monthly.vtk
    000007_tempmean_monthly.vtk
    000008_tempmean_monthly.vtk
    000009_tempmean_monthly.vtk
    000010_tempmean_monthly.vtk
    000011_tempmean_monthly.vtk

</div>

## <span id="see-also">SEE ALSO</span>

*[r.out.vtk](r.out.vtk.html), [ParaView](https://www.paraview.org)*

## <span id="author">AUTHOR</span>

Sören Gebbert, Thünen Institute of Climate-Smart Agriculture

## SOURCE CODE

Available at: [t.rast.out.vtk source code](https://github.com/OSGeo/grass/tree/main/temporal/t.rast.out.vtk) ([history](https://github.com/OSGeo/grass/commits/main/temporal/t.rast.out.vtk))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
