<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.geoserver.publish*** - Publishes a raster map or STRDS set through the geoserver-grass-raster-datastore.

## KEYWORDS

[geoserver-grass-datastore](geoserver-grass-datastore.html), [raster](topic_raster.html), [temporal](keywords.html#temporal), [geoserver](keywords.html#geoserver)

## SYNOPSIS

<div id="name">

**r.geoserver.publish**  

</div>

**r.geoserver.publish --help**  

<div id="synopsis">

**r.geoserver.publish** **input**=*string* **host**=*string* **port**=*string* **user**=*string* **password**=*string* **workspace**=*string* **coveragestore**=*string* **layername**=*string* \[**title**=*string*\] **gs_file_path**=*string* \[**type**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**input**=*string* **\[required\]**  
Name of raster map or space time raster dataset

**host**=*string* **\[required\]**  
GeoServer host including URI scheme

**port**=*string* **\[required\]**  
GeoServer port

**user**=*string* **\[required\]**  
GeoServer user

**password**=*string* **\[required\]**  
GeoServer password

**workspace**=*string* **\[required\]**  
GeoServer workspace

**coveragestore**=*string* **\[required\]**  
GeoServer coveragestore

**layername**=*string* **\[required\]**  
Layername

**title**=*string*  
Layer title

**gs_file_path**=*string* **\[required\]**  
GeoServer filepath to GRASS mapset

**type**=*string*  
Data set type of input

Options: *raster, strds, auto*

Default: *auto*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#publish-raster-map-to-geoserver" class="toc">Publish raster map to GeoServer</a>
  - <a href="#publish-space-time-raster-data-set-to-geoserver" class="toc">Publish space time raster data set to geoserver</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.geoserver.publish* is a GRASS GIS addon Python script to publish raster maps as well as space time raster data sets with [geoserver-grass-datastore](https://mundialis.github.io/geoserver-grass-raster-datastore/) and creates a GeoServer layer for it. The module uses the GeoServer REST API.

It is important that you are in the mapset in which the raster map or space time raster data set is stored.

If you have a raster map and a space time raster map with the same name, which you use as **input**, then you have to set the **type** to "raster" or "strds".

## <span id="examples">EXAMPLES</span>

### <span id="publish-raster-map-to-geoserver">Publish raster map to GeoServer</span>

Publish elevation map to GeoServer and set the style:

<div class="code">

    # publish layer
    r.geoserver.publish input=elevation \
      host=http://geoserver port=8080 user=admin password=geoserver \
      workspace=spieltag coveragestore=elevation layername=elevation \
      gs_file_path=/grassdb/nc_spm_08/PERMANENT
    # set style (applies current map color table)
    r.geoserver.style host=http://geoserver port=8080 user=admin password=geoserver \
      workspace=spieltag layername=elevation

</div>

### <span id="publish-space-time-raster-data-set-to-geoserver">Publish space time raster data set to geoserver</span>

Publish MODIS LST space time raster data to geoserver and set style (a mapset with the example mapset of the MODIS data is available here: [nc_spm_mapset_modis2015_2016_lst.zip](https://grass.osgeo.org/sampledata/north_carolina/nc_spm_mapset_modis2015_2016_lst.zip)):

<div class="code">

    # publish layer
    r.geoserver.publish input=LST_Day_monthly \
      host=http://geoserver port=8080 user=admin password=geoserver \
      workspace=spieltag coveragestore=modis_lst_strds layername=LST_Day_monthly \
      gs_file_path=/grassdb/nc_spm_08_grass7/modis_lst
    # set style (applies color table of first map)
    r.colors MOD11B3.A2015001.h11v05.single_LST_Day_6km color=bcyr
    r.geoserver.style host=http://geoserver port=8080 user=admin password=geoserver \
      workspace=spieltag layername=LST_Day_monthly

</div>

## <span id="see-also">SEE ALSO</span>

*[r.out.gdal](r.out.gdal.html), [r.out.geoserver](r.out.geoserver.html), [r.geoserver.style](r.geoserver.style.html)*

## <span id="authors">AUTHORS</span>

Anika Weinmann and Carmen Tawalika, [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [r.geoserver.publish source code](https://github.com/OSGeo/grass-addons/tree/mundialis/r.geoserver/r.geoserver.publish) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/r.geoserver/r.geoserver.publish))

Latest change: Wednesday Oct 28 17:40:35 2026 in commit: 2fcca6bf56e4867ca5b7714a66a328e99f235778

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
