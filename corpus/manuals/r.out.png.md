<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.out.png*** - Export a GRASS raster map as a non-georeferenced PNG image.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [output](keywords.html#output), [PNG](keywords.html#PNG)

## SYNOPSIS

<div id="name">

**r.out.png**  

</div>

**r.out.png --help**  

<div id="synopsis">

**r.out.png** \[-**tw**\] **input**=*name* **output**=*name* \[**compression**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Make NULL cells transparent

**-w**  
Output world file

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for new PNG file (use '-' for stdout)

**compression**=*integer*  
Compression level of PNG file

(0 = none, 1 = fastest, 9 = best)

Options: *0-9*

Default: *6*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.out.png* exports a GRASS raster map in non-georeferenced Portable Network Graphics (PNG) image format, respecting the current region resolution and bounds.

Optionally the user can choose to export a World File (.wld) to provide basic georeferencing support. When used with the transparency flag this can create images useful for KML, TMS, or WMS overlays. (e.g. for use in Google Earth or as OpenLayers tiles) If output is redirected to stdout, the world file will be called `png_map.wld`.

## <span id="example">EXAMPLE</span>

The example is based on the North Carolina sample data.

Export of the soil map to PNG format with world file:

<div class="code">

    g.region raster=soils_Kfactor -p
    # export PNG file with additional world file
    r.out.png input=soils_Kfactor output=soils_Kfactor -w
    # verify
    gdalinfo soils_Kfactor.png

</div>

## <span id="see-also">SEE ALSO</span>

*[r.out.gdal](r.out.gdal.html), [r.out.ppm](r.out.ppm.html), [r.out.ascii](r.out.ascii.html), [r.import](r.import.html)*

## <span id="authors">AUTHORS</span>

Alex Shevlakov  
Hamish Bowman

## SOURCE CODE

Available at: [r.out.png source code](https://github.com/OSGeo/grass/tree/main/raster/r.out.png) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.out.png))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
