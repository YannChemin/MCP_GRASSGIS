<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.in.probav*** - Imports PROBA-V NDVI data in netCDF format into a raster map with real NDVI data range.

## KEYWORDS

[imagery](imagery.html), [import](topic_import.html), [NDVI](keywords.html#NDVI), [PROBA-V](keywords.html#PROBA-V)

## SYNOPSIS

<div id="name">

**i.in.probav**  

</div>

**i.in.probav --help**  

<div id="synopsis">

**i.in.probav** **input**=*name* **output**=*name* \[**scale**=*float*\] \[**shift**=*float*\] \[**memory**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Name of input PROBA-V NDVI .nc file

**output**=*name* **\[required\]**  
Name for output raster map

**scale**=*float*  
Scale factor for input

Default: *0.004*

**shift**=*float*  
Shift factor for input

Offset factor for input

Default: *-0.08*

**memory**=*integer*  
Maximum memory to be used in MB

Options: *0-2047*

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#before-import" class="toc">Before Import</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.in.probav* imports Proba-V NDVI data sets. After the import the digital numbers (DN) are remapped to VEGETATION NDVI values and the NDVI color table is applied. The imported DN map is removed after remapping. It is also possible to change the scale and offset factor (default is scale: 0.004, offset: -0.08 for Proba-V) and to improve the memory usage (default is 300 MB).

Important for the Proba-V Data sets, is a user registration at [the VITO portal](https://www.vito-eodata.be/PDF/portal/Application.html#Home) necessary (Register Button in the Upper Right Corner).

## <span id="notes">NOTES</span>

The Proba-V files are delivered in NetCDF (Network Common Data Form) format. It is required to have the GDAL libraries installed with NetCDF support. Also to check the necessary scale and offset factor with **gdalinfo**.

### <span id="before-import">Before Import</span>

When working with Proba-V NDVI, it it necessary to fix the range of the map because it exceeds the -180°..+180° range with entire world extent. You can shift the map slightly into the right position using [gdal_translate](https://gdal.org/en/latest/programs/gdal_translate.html). This example in [Global datasets](https://grasswiki.osgeo.org/wiki/Global_datasets#ESA_Globcover_dataset) may help you.

## <span id="example">EXAMPLE</span>

<div class="code">

    # import of 300m NDVI
    i.in.probav input=c_gls_NDVI300_201611010000_GLOBE_PROBAV_V1.0.1.nc \
                output=c_gls_NDVI300_201611010000_GLOBE_PROBAV_V1.0.1 memory=500

</div>

## <span id="see-also">SEE ALSO</span>

*[i.in.spotvgt](https://grass.osgeo.org/grass-stable/manuals/i.in.spotvgt.html), [r.in.gdal](https://grass.osgeo.org/grass-stable/manuals/r.in.gdal.html)*

## <span id="references">REFERENCES</span>

- [VITO Product Distribution Portal](https://www.vito-eodata.be/PDF/portal/Application.html#Home)
- [PROBA-V FAQ](https://www.vito-eodata.be/PDF/image/faq_help/Faq.html)
- [VITO Collections help](https://www.vito-eodata.be/PDF/image/faq_help/Help.html#COLLECTION)

## <span id="author">AUTHOR</span>

Jonas Strobel

## SOURCE CODE

Available at: [i.in.probav source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.in.probav) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.in.probav))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
