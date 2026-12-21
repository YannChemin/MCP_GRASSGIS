<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.external.out*** - Redirects raster output to file utilizing GDAL library rather than storing in GRASS raster format.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [output](keywords.html#output), [external](keywords.html#external)

## SYNOPSIS

<div id="name">

**r.external.out**  

</div>

**r.external.out --help**  

<div id="synopsis">

**r.external.out** \[-**frp**\] **directory**=*path* \[**extension**=*string*\] **format**=*string* \[**options**=*string*\[,*string*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
List supported formats and exit

**-r**  
Cease using GDAL and revert to native output

**-p**  
Print current status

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

**directory**=*path* **\[required\]**  
Name of output directory

**extension**=*string*  
Extension for output files

**format**=*string* **\[required\]**  
Format of output files

Options: *VRT, GTiff, COG, NITF, HFA, ELAS, AAIGrid, DTED, PNG, JPEG, MEM, GIF, FITS, XPM, BMP, PCIDSK, PCRaster, ILWIS, SGI, SRTMHGT, Leveller, Terragen, netCDF, HDF4Image, ISIS3, ISIS2, PDS4, VICAR, ERS, JP2OpenJPEG, FIT, GRIB, RMF, WMS, RST, GSAG, GSBG, GS7BG, R, KMLSUPEROVERLAY, WEBP, PDF, Rasterlite, MBTiles, CALS, WMTS, MRF, PNM, PAux, MFF, MFF2, BT, LAN, LCP, GTX, NTv2, CTable2, KRO, ROI_PAC, RRASTER, BYN, USGSDEM, BAG, NWT_GRD, ADRG, BLX, PostGISRaster, SAGA, XYZ, HF2, ZMap, SIGDEM, AVIF, GPKG, OpenFileGDB, NGW, ENVI, EHdr, ISCE, Zarr*

**options**=*string\[,*string*,...\]*  
Creation options

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#storing-results-from-raster-data-analysis-directly-as-geotiff" class="toc">Storing results from raster data analysis directly as GeoTIFF</a>
  - <a href="#complete-workflow-using-only-external-geodata-while-processing-in-grass" class="toc">Complete workflow using only external geodata while processing in GRASS</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.external.out* instructs GRASS to write subsequently generated raster maps as data files (e.g. GeoTIFF) using GDAL instead of storing them in GRASS raster format in the current mapset.

Any new raster map is immediately written out through GDAL as a file.

## <span id="notes">NOTES</span>

A relative directory path (parameter *directory*) is interpreted relative to the current mapset directory, not the current directory where the command was launched. An unspecified or empty directory (which will occur if the user passes a simple filename for *output*) results in the output file being placed in the "gdal/" subdirectory of the current mapset directory.

## <span id="examples">EXAMPLES</span>

### <span id="storing-results-from-raster-data-analysis-directly-as-geotiff">Storing results from raster data analysis directly as GeoTIFF</span>

The module *r.external.out* is used to write out processing results directly in GeoTIFF format (any GDAL supported format can be used here):

<div class="code">

    # define output directory for files resulting from GRASS calculation(s)
    # and target format:
    mkdir $HOME/gisoutput/
    # hint: the create options are not mandatory
    r.external.out directory=$HOME/gisoutput/ format="GTiff" option="BIGTIFF=YES,COMPRESS=DEFLATE"
    # prepare sample analysis
    g.region raster=elevation -p

    # perform GRASS calculation (here: filter by height, write > 120m, NULL otherwise)
    # this will store the output map directly as GeoTIFF, so we use .tif extension:
    r.mapcalc "elev_filt.tif = if(elevation > 120.0, elevation, null() )"

    # ...the "elev_filt.tif" is immediately written.

    # cease GDAL output connection and turn back to write out GRASS raster files:
    r.external.out -r

    # verify resulting file
    gdalinfo $HOME/gisoutput/elev_filt.tif

</div>

### <span id="complete-workflow-using-only-external-geodata-while-processing-in-grass">Complete workflow using only external geodata while processing in GRASS</span>

The module *r.external.out* can be used along with *r.external* to process external geodata in GRASS while writing out the results directly in GeoTIFF:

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

*[r.in.gdal](r.in.gdal.html), [r.out.gdal](r.out.gdal.html), [r.external](r.external.html)*

## <span id="author">AUTHOR</span>

Glynn Clements

## SOURCE CODE

Available at: [r.external.out source code](https://github.com/OSGeo/grass/tree/main/raster/r.external.out) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.external.out))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
