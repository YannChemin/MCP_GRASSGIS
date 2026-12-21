<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.buildvrt*** - Build a VRT (Virtual Raster) from the list of input raster maps.

## KEYWORDS

[raster](raster.html), [mosaic](topic_mosaic.html), [virtual raster](keywords.html#virtual%20raster)

## SYNOPSIS

<div id="name">

**r.buildvrt**  

</div>

**r.buildvrt --help**  

<div id="synopsis">

**r.buildvrt** \[**input**=*name*\[,*name*,...\]\] \[**file**=*name*\] **output**=*name* \[**title**=*phrase*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name\[,*name*,...\]*  
Name of input raster files

**file**=*name*  
Input file with one raster map name per line

**output**=*name* **\[required\]**  
Name for output raster map

**title**=*phrase*  
Title for resultant raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#vrt-from-a-dem-in-the-north-carolina-sample-dataset" class="toc">VRT from a DEM in the North Carolina sample dataset</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.buildvrt* builds a virtual raster (VRT) that is a mosaic of the list of input raster maps. The purpose of such a VRT is to provide fast access to small subsets of the VRT, also with multiple simultaneous read requests.

## <span id="notes">NOTES</span>

*r.buildvrt* creates a list of raster maps that can be located in different mapsets. The output is a read-only link to the original raster maps which is only valid if the original raster maps remain in the originally indicated mapset. A VRT can also be built from raster maps registered with *[r.external](r.external.html)*. However, GRASS VRTs built from external registered data (see below) are known to have performance issues.

Reading the whole VRT is slower than reading the equivalent single raster map. Only reading small parts of the VRT provides a performance benefit.

A GRASS virtual raster can be regarded as a simplified version of GDAL's [virtual raster format](https://gdal.org/en/stable/drivers/raster/vrt.html). The GRASS equivalent is simpler because issues like nodata, projection, resolution, resampling, masking are already handled by native GRASS raster routines.

## <span id="examples">EXAMPLES</span>

### <span id="vrt-from-a-dem-in-the-north-carolina-sample-dataset">VRT from a DEM in the North Carolina sample dataset</span>

In this exercise a low resolution DEM is resampled to a high resolution DEM. This is subsequently cut into small tiles and from that a virtual tile mosaik is created:

<div class="code">

    # set the computational region to elevation map
    g.region raster=elev_state_500m -p
    # enforce higher resolution
    g.region res=50 -p
    # resample the 500 meter DEM to 50 meter resolution
    r.resamp.interp input=elev_state_500m output=elev_state_50m method=bilinear
    # create tiles from resulting large 50 m elevation map
    r.tile input=elev_state_50m output=elev_state_50m_tile_ width=1000 height=1000 overlap=0
    # for convenience, dump list of tile names to a file
    g.list type=raster pattern=elev_state_50m_tile_* output=tilelist.csv
    # build a mosaik as VRT from tile list
    r.buildvrt file=tilelist.csv output=elev_state_50m_vrt

</div>

## <span id="known-issues">KNOWN ISSUES</span>

Users may experience significant performance degradation with virtual rasters built with *r.buildvrt* over GDAL-linked (*r.external*) raster maps, especially on slower file systems with latency like NFS. Performance degradation may also occur on local file systems, but is usually less severe. For such use cases consider using the GRASS addon [r.buildvrt.gdal](https://grass.osgeo.org/grass-stable/manuals/addons/r.buildvrt.gdal.html) or building GDAL VRTs, e.g. with *gdalbuildvrt*.

## <span id="see-also">SEE ALSO</span>

*[r.tile](r.tile.html), [r.patch](r.patch.html), [r.external](r.external.html) [r.buildvrt.gdal](https://grass.osgeo.org/grass-stable/manuals/addons/r.buildvrt.gdal.html)*

The equivalent GDAL utility *[gdalbuildvrt](https://gdal.org/en/stable/programs/gdalbuildvrt.html)*

## <span id="author">AUTHOR</span>

Markus Metz  
Sponsored by [mundialis](https://www.mundialis.de)

## SOURCE CODE

Available at: [r.buildvrt source code](https://github.com/OSGeo/grass/tree/main/raster/r.buildvrt) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.buildvrt))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
