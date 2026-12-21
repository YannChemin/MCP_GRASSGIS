# v.incora.training_data

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/raster/r.incora`
> **Language**: make, python. Entry point: `v.incora.training_data/v.incora.training_data.py`.
> **Status**: local source; also in grass-addons (online).

Creates a vector map containing training points from a set of rules.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| imperviousness |  |  |  |  | From here: https://land.copernicus.eu/pan-european/high-resolution-layers/imperviousness/status-maps/2015 |
| landcover |  |  |  |  | From here: http://s2glc.cbk.waw.pl/extension |
| elevation |  |  |  |  | Used to remove builtup training data in high altitudes |
| ndvi_max |  |  |  |  | Input NDVI_maximum raster map from NDVI timeseries |
| ndvi_min |  |  |  |  | Input NDVI_minimum raster map from NDVI timeseries |
| ndvi_range |  |  |  |  | Input NDVI_range raster map from NDVI timeseries |
| ndwi |  |  |  |  | Input NDWI raster map |
| coastline |  |  |  |  | Input coastline raster map |
| buildings |  |  |  |  | Downloaded from Geofabrik, reprojected using ogr2ogr, rasterized using gdal_rasterize |
| roads |  |  |  |  | Downloaded from Geofabrik, reprojected using ogr2ogr, rasterized using gdal_rasterize |
| water |  |  |  |  | Downloaded from Geofabrik, reprojected using ogr2ogr, rasterized using gdal_rasterize |
| blue |  |  |  |  | Blue band of input satellite image |
| green |  |  |  |  | Green band of input satellite image |
| red |  |  |  |  | Red band of input satellite image |
| npoints | integer | yes |  |  | Number of sampling points per class in the output vector map |
| output |  |  |  |  | Name of output vector map containing training points |

## Source map

- `r.incora.change/r.incora.change.py`: `cleanup@137`, `main@149`
- `r.incora.postproc/r.incora.postproc.py`: `cleanup@69`, `main@77`
- `v.incora.training_data/v.incora.training_data.py`: `cleanup@134`, `get_percentile@154`, `main@168`

