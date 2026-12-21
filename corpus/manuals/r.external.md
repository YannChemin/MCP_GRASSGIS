<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.external*** - Links GDAL supported raster data as a pseudo GRASS raster map.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [external](keywords.html#external)

## SYNOPSIS

<div id="name">

**r.external**  

</div>

**r.external --help**  

<div id="synopsis">

**r.external** \[-**fojeahvtmr**\] \[**input**=*name*\] \[**source**=*name*\] **output**=*name* \[**band**=*integer*\] \[**title**=*phrase*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
List supported formats and exit

**-o**  
Override projection check (use current project's CRS)

Assume that the dataset has the same coordinate reference system as the current project

**-j**  
Perform projection check only and exit

**-e**  
Extend region extents based on new dataset

Also updates the default region if in the PERMANENT mapset

**-a**  
Auto-adjustment for lat/lon

Attempt to fix small precision errors in resolution and extents

**-h**  
Flip horizontally

**-v**  
Flip vertically

**-t**  
List available bands including band type in dataset and exit

Format: band number,type,projection check

**-m**  
Read data range from metadata

WARNING: metadata are sometimes approximations with wrong data range

**-r**  
Create fast link without data range

WARNING: some modules do not work correctly without known data range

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

**input**=*name*  
Name of raster file to be linked

**source**=*name*  
Name of non-file GDAL data source

**output**=*name* **\[required\]**  
Name for output raster map

**band**=*integer*  
Band to select (default is all bands)

**title**=*phrase*  
Title for resultant raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#null-data-handling" class="toc">NULL data handling</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#rgb-orthophoto-from-geotiff" class="toc">RGB Orthophoto from GeoTIFF</a>
  - <a href="#processing-workflow-without-data-import-and-export" class="toc">Processing workflow without data import and export</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.external* allows a user to link a GDAL supported raster file to a binary raster map layer, from any GDAL supported raster map format, with an optional title. The file is not imported but just registered as GRASS raster map.

## <span id="notes">NOTES</span>

In essence, *r.external* creates a read-only link to the original dataset which is only valid if the original dataset remains at the originally indicated directory and filename.

## <span id="null-data-handling">NULL data handling</span>

GDAL-linked (*r.external*) maps do not have or use a NULL bitmap, hence *r.null* cannot manipulate them directly. Here NULL cells are those whose value matches the value reported by the GDALGetRasterNoDataValue() function.

To introduce additional NULL values to a computation based on a GDAL-linked raster, the user needs to either create a mask with with *r.mask* and then "apply" it using e.g. *r.resample* or *r.mapcalc*, or use *r.mapcalc* to create a copy with the appropriate categories changed to NULL (`if()` condition).

## <span id="examples">EXAMPLES</span>

### <span id="rgb-orthophoto-from-geotiff">RGB Orthophoto from GeoTIFF</span>

<div class="code">

    # import of all channels (each channel will become a GRASS raster map):
    r.external input=/home/user/data/maps/059100.tif output=ortho
    g.region raster=ortho.3 -p
    d.rgb r=ortho.1 g=ortho.2 b=ortho.3
    r.composite r=ortho.1 g=ortho.2 b=ortho.3 output=ortho.rgb

</div>

### <span id="processing-workflow-without-data-import-and-export">Processing workflow without data import and export</span>

External raster maps to be processed can be directly linked using *r.external*; likewise, results can be written out to standard raster formats with *r.external.out* (GDAL supported formats):

<div class="code">

    # register GeoTIFF file to be used in current mapset:
    r.external input=terra_lst1km20030314.LST_Day.tif output=modis_celsius

    # define output directory for files resulting from GRASS calculation:
    r.external.out directory=$HOME/gisoutput/ format="GTiff"

    # perform GRASS calculation (here: extract pixels > 20 deg C)
    # this stores the output map directly as GeoTIFF:
    r.mapcalc "warm.tif = if(modis_celsius > 20.0, modis_celsius, null() )"

    # cease GDAL output connection and turn back to write GRASS raster files:
    r.external.out -r

    # now use the resulting file elsewhere
    gdalinfo $HOME/gisoutput/warm.tif

</div>

## <span id="references">REFERENCES</span>

GDAL Pages: [https://gdal.org/](https://gdal.org)  

## <span id="see-also">SEE ALSO</span>

*[r.import](r.import.html), [r.in.gdal](r.in.gdal.html), [r.external.out](r.external.out.html)*

*[v.import](v.import.html), [v.in.ogr](v.in.ogr.html), [v.external](v.external.html), [v.external.out](v.external.out.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.external source code](https://github.com/OSGeo/grass/tree/main/raster/r.external) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.external))

Latest change: Thursday Sep 24 14:40:44 2026 in commit: d24a5e09d7cf9fa7c888aa5f1b9e03c4a92e88d1

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
