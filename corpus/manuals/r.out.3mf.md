<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.3mf*** - Exports a raster DEM to 3MF or STL format for 3D printing, with optional hollow mold and multi-color output.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [3D printing](keywords.html#3D%20printing), [3MF](keywords.html#3MF), [STL](keywords.html#STL)

## SYNOPSIS

<div id="name">

**r.out.3mf**  

</div>

**r.out.3mf --help**  

<div id="synopsis">

**r.out.3mf** \[-**nmr**\] **input**=*name* **output**=*name* \[**zscale**=*float*\] \[**base_height**=*float*\] \[**wall_thickness**=*float*\] \[**resolution**=*integer*\] \[**size**=*float*\] \[**units**=*string*\] \[**colors**=*string*\] \[**format**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Normalize Z to 0-1 before applying zscale (useful for non-metric DEMs)

**-m**  
Hollow mold mode (open-bottom shell for kinetic sand or casting molds)

**-r**  
Export the full input raster extent instead of the current region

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
Name of input raster DEM

**output**=*name* **\[required\]**  
Name of output file (extension follows the format option)

Default: *output.3mf*

**zscale**=*float*  
Vertical exaggeration factor; with -n flag, interpreted as mm of relief

Options: *0.01-100.0*

Default: *1.0*

**base_height**=*float*  
Base thickness in mm (solid) or wall height below terrain (mold)

Default: *3.0*

**wall_thickness**=*float*  
Shell wall thickness in mm (mold mode only, -m flag)

Options: *1.0-20.0*

Default: *3.0*

**resolution**=*integer*  
Resampling factor (1 = native, 2 = half resolution, etc.)

Options: *1-16*

Default: *1*

**size**=*float*  
Longest model axis in mm

Default: *100.0*

**units**=*string*  
Units declaration embedded in the 3MF file

Options: *millimeter, centimeter, inch, foot, meter*

Default: *millimeter*

**colors**=*string*  
Color scheme for multi-color 3MF (requires multi-material slicer)

Options: *none, elevation*

Default: *elevation*

**format**=*string*  
Output file format (3mf includes color metadata; stl is geometry-only but universally supported)

Options: *3mf, stl*

Default: *3mf*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.out.3mf* exports an input raster DEM to **3MF** or **STL** format for 3D printing. By default the module creates a watertight solid composed of a terrain top surface, a flat base, and side walls between the top and base.

The model extent in XY is scaled so the longest axis matches **size** (in mm), preserving the geographic aspect ratio of the input region. The terrain is lifted so it starts at **base_height** mm above the base.

By default, Z differences from the input raster are preserved and scaled by **zscale**. With the **-n** flag, Z values are normalized to the 0 to 1 range before **zscale** is applied, in which case **zscale** is interpreted directly as the millimeters of relief. This is useful for non-metric or unitless DEMs.

By default the current computational region (extent and resolution) is respected, so the export covers exactly the area set with *g.region*. Use the **-r** flag to export the full extent of the input raster instead. Any region change, including the **resolution** coarsening, is made within a temporary region, so the user's region is restored when the tool finishes.

## <span id="notes">NOTES</span>

Null cells are filled with *r.fillnulls* spline interpolation into a temporary raster (removed on exit) before meshing, so the resulting mesh is watertight.

The **resolution** parameter coarsens the computational region resolution for export. A value of `1` uses the native resolution; larger values reduce the triangle count and output file size.

With **format=stl** the output is a binary STL, which is geometry-only and universally supported by slicers but carries no color. With **format=3mf** the output is a 3MF package that can embed per-triangle color when **colors** is set to `elevation`; rendering those colors requires a multi-material slicer. When **colors=elevation** is combined with **format=stl**, the color request is ignored and a warning is issued.

The **-m** flag produces a hollow mold: an open-bottom shell with outer walls, inner walls offset inward by **wall_thickness**, and a sealed bottom rim. This is intended for kinetic-sand impressions or casting molds rather than a solid display model.

The output file extension is forced to match **format** regardless of the name supplied in **output**.

## <span id="examples">EXAMPLES</span>

Export a DEM as a solid 3MF model at native resolution:

<div class="code">

    r.out.3mf input=elevation output=terrain.3mf size=100

</div>

Export with reduced resolution for faster slicing:

<div class="code">

    r.out.3mf input=elevation output=terrain_lowres.3mf resolution=4 size=150

</div>

Export the full input raster extent regardless of the current region:

<div class="code">

    r.out.3mf input=elevation output=terrain.3mf -r size=120

</div>

Normalize Z and set 10 mm of relief:

<div class="code">

    r.out.3mf input=elevation output=terrain_norm.3mf -n zscale=10

</div>

Export a hollow mold for kinetic sand:

<div class="code">

    r.out.3mf input=elevation output=mold.3mf -m wall_thickness=4 base_height=5

</div>

Export a geometry-only STL:

<div class="code">

    r.out.3mf input=elevation output=terrain.stl format=stl size=120

</div>

## <span id="see-also">SEE ALSO</span>

*[r.fillnulls](https://grass.osgeo.org/grass-stable/manuals/r.fillnulls.html), [r.out.gdal](https://grass.osgeo.org/grass-stable/manuals/r.out.gdal.html), [r.out.vtk](https://grass.osgeo.org/grass-stable/manuals/r.out.vtk.html)*

## <span id="authors">AUTHORS</span>

Corey T. White, Center for Geospatial Analytics, NC State University

## SOURCE CODE

Available at: [r.out.3mf source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.out.3mf) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.out.3mf))

Latest change: Wednesday Aug 05 21:29:18 2026 in commit: 5b5bcbfc74e25d9f86f1fb57d49703a069b0a491

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
