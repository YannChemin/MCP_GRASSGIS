# r.geoserver.style

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.geoserver/r.geoserver.style`
> **Language**: make, python. Entry point: `r.geoserver.style.py`.
> **Status**: local source; not necessarily published online.

Publishes a map style based on GRASS GIS map and attaches it to a layer in GeoServer.

## Interface (from parser directives / C definitions)

Flags:

- `-n` Prevent to set 0 as nodata value in SLD

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| host | string | yes | no |  | GeoServer host including URI scheme |
| port | string | yes | no |  | GeoServer port |
| user | string | yes | no |  | GeoServer user |
| password | string | yes | no |  | GeoServer password |
| workspace | string | yes | no |  | GeoServer workspace |
| layername | string | yes | no |  | Layername |
| grassmap | string | no | no |  | GRASS map to use style from (only required if grass gis raster datastore plugin is not used) |
| type | string | no | no | auto | Data set type of input |

## Source map

- `r.geoserver.style.py`: `main@110`
- `testsuite/test_r_geoserver_style.py`: `check_geoserver_connection@37`

## Documentation found in the project

<!-- source: r.geoserver.style.html -->

## DESCRIPTION

*r.geoserver.style* is a GRASS GIS addon Python script to publish a style based on GRASS GIS map and attach to layer with [geoserver-grass-datastore](https://mundialis.github.io/geoserver-grass-raster-datastore/) store. The module uses the GeoServer REST API.

For space time raster data sets the first map is taken to set the style for all raster maps in the space time raster data set.

## EXAMPLES

### Publish raster map to GeoServer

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

### Publish space time raster data set to GeoServer

Publish MODIS LST space time raster data to GeoServer and set style (a mapset with the example mapset of the MODIS data is available here: [nc_spm_mapset_modis2015_2016_lst.zip](https://grass.osgeo.org/sampledata/north_carolina/nc_spm_mapset_modis2015_2016_lst.zip)):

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

### Publish raster map to GeoServer **without geoserver-grass-datastore**

It is also possible to publish and style a raster map to a GeoSever without [geoserver-grass-datastore](https://mundialis.github.io/geoserver-grass-raster-datastore/). In this case, a GeoTIFF raster is exported by [r.out.geoserver](r.out.geoserver.html) and used to create a new GeoServer coveragestore. The **grassmap** parameter is then required in *r.geoserver.style* to export the style from a given map in the current GRASS GIS session.

<div class="code">

    # publish layer
    r.out.geoserver input=elevation \
      host=http://geoserver port=8080 user=admin password=geoserver \
      workspace=spieltag layername=elevation title=some_title \
      outputfolder=/mnt/geoserverdata geoserver_path=/opt/geoserver_data
      gs_file_path=/grassdb/nc_spm_08/PERMANENT

    # set style (applies current map color table)
    r.geoserver.style host=http://geoserver port=8080 user=admin password=geoserver \
      workspace=spieltag layername=elevation grassmap=elevation

</div>

## SEE ALSO

*[r.out.gdal](https://grass.osgeo.org/grass-stable/manuals/r.out.gdal.html), [r.out.geoserver](r.out.geoserver.html), [r.geoserver.publish](r.geoserver.publish.html), [r.out.geoserver](r.out.geoserver.html)*

## AUTHORS

Anika Weinmann and Carmen Tawalika, [mundialis](https://www.mundialis.de/)

<!-- source: r.geoserver.style.md -->

## DESCRIPTION

*r.geoserver.style* is a GRASS GIS addon Python script to publish a
style based on GRASS GIS map and attach to layer with
[geoserver-grass-datastore](https://mundialis.github.io/geoserver-grass-raster-datastore/)
store. The module uses the GeoServer REST API.

For space time raster data sets the first map is taken to set the style
for all raster maps in the space time raster data set.

## EXAMPLES

### Publish raster map to GeoServer

Publish elevation map to GeoServer and set the style:

```sh
# publish layer
r.geoserver.publish input=elevation \
  host=http://geoserver port=8080 user=admin password=geoserver \
  workspace=spieltag coveragestore=elevation layername=elevation \
  gs_file_path=/grassdb/nc_spm_08/PERMANENT
# set style (applies current map color table)
r.geoserver.style host=http://geoserver port=8080 user=admin password=geoserver \
  workspace=spieltag layername=elevation
```

### Publish space time raster data set to GeoServer

Publish MODIS LST space time raster data to GeoServer and set style (a
mapset with the example mapset of the MODIS data is available here:
[nc_spm_mapset_modis2015_2016_lst.zip](https://grass.osgeo.org/sampledata/north_carolina/nc_spm_mapset_modis2015_2016_lst.zip)):

```sh
# publish layer
r.geoserver.publish input=LST_Day_monthly \
  host=http://geoserver port=8080 user=admin password=geoserver \
  workspace=spieltag coveragestore=modis_lst_strds layername=LST_Day_monthly \
  gs_file_path=/grassdb/nc_spm_08_grass7/modis_lst
# set style (applies color table of first map)
r.colors MOD11B3.A2015001.h11v05.single_LST_Day_6km color=bcyr
r.geoserver.style host=http://geoserver port=8080 user=admin password=geoserver \
  workspace=spieltag layername=LST_Day_monthly
```

### Publish raster map to GeoServer **without geoserver-grass-datastore**

It is also possible to publish and style a raster map to a GeoSever
without
[geoserver-grass-datastore](https://mundialis.github.io/geoserver-grass-raster-datastore/).
In this case, a GeoTIFF raster is exported by
[r.out.geoserver](r.out.geoserver.md) and used to create a new GeoServer
coveragestore. The **grassmap** parameter is then required in
*r.geoserver.style* to export the style from a given map in the current
GRASS GIS session.

```sh
# publish layer
r.out.geoserver input=elevation \
  host=http://geoserver port=8080 user=admin password=geoserver \
  workspace=spieltag layername=elevation title=some_title \
  outputfolder=/mnt/geoserverdata geoserver_path=/opt/geoserver_data
  gs_file_path=/grassdb/nc_spm_08/PERMANENT

# set style (applies current map color table)
r.geoserver.style host=http://geoserver port=8080 user=admin password=geoserver \
  workspace=spieltag layername=elevation grassmap=elevation
```

## SEE ALSO

*[r.out.gdal](https://grass.osgeo.org/grass-stable/manuals/r.out.gdal.html),
[r.out.geoserver](r.out.geoserver.md),
[r.geoserver.publish](r.geoserver.publish.md),
[r.out.geoserver](r.out.geoserver.md)*

## AUTHORS

Anika Weinmann and Carmen Tawalika,
[mundialis](https://www.mundialis.de/)

