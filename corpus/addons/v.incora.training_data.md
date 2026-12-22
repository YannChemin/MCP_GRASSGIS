# v.incora.training_data

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.incora/v.incora.training_data`
> **Language**: make, python. Entry point: `v.incora.training_data.py`.
> **Status**: local source; not necessarily published online.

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

- `v.incora.training_data.py`: `cleanup@134`, `get_percentile@154`, `main@168`

## Documentation found in the project

<!-- source: v.incora.training_data.html -->

## DESCRIPTION

*v.incora.training_data* creates a vector map containing training points from a set of rules. Output classes (incora) are:

- 10 (forest)
- 20 (low veg)
- 30 (water)
- 40 (builtup)
- 50 (bare soil)
- 60 (agriculture)

## EXAMPLE

<div class="code">

    v.incora.training_data imperviousness=HRL_Imperviousness_null \
    landcover=S2GLC_Europe_2017_v1.2 ndvi_max=maja_2019_NDVI_maximum_Mar_May_Jul_Sep \
    ndvi_min=maja_2019_NDVI_minimum_Mar_May_Jul_Sep \
    ndvi_range=maja_2019_NDVI_range_Mar_May_Jul_Sep \
    ndwi=July19_NDWI ndbi=July19_NDBI asm=July19_asm_ASM \
    buildings=NRW_OSM_buildings_rast_10m roads=NRW_OSM_roads_rast_10m \
    npoints=10000 output=incora_training_auto_2019

</div>

## SEE ALSO

*[r.sample.category](r.sample.category), [r.buffer](r.buffer), [r.mapcalc](r.mapcalc), [r.mask](r.mask), [r.quantile](r.quantile)*

## AUTHORS

Guido Riembauer, [mundialis](https://www.mundialis.de/) Anika Weinmann, [mundialis](https://www.mundialis.de/)

<!-- source: v.incora.training_data.md -->

## DESCRIPTION

*v.incora.training_data* creates a vector map containing training points
from a set of rules. Output classes (incora) are:

- 10 (forest)
- 20 (low veg)
- 30 (water)
- 40 (builtup)
- 50 (bare soil)
- 60 (agriculture)

## EXAMPLE

```sh
v.incora.training_data imperviousness=HRL_Imperviousness_null \
landcover=S2GLC_Europe_2017_v1.2 ndvi_max=maja_2019_NDVI_maximum_Mar_May_Jul_Sep \
ndvi_min=maja_2019_NDVI_minimum_Mar_May_Jul_Sep \
ndvi_range=maja_2019_NDVI_range_Mar_May_Jul_Sep \
ndwi=July19_NDWI ndbi=July19_NDBI asm=July19_asm_ASM \
buildings=NRW_OSM_buildings_rast_10m roads=NRW_OSM_roads_rast_10m \
npoints=10000 output=incora_training_auto_2019
```

## SEE ALSO

*[r.sample.category](r.sample.category), [r.buffer](r.buffer),
[r.mapcalc](r.mapcalc), [r.mask](r.mask), [r.quantile](r.quantile)*

## AUTHORS

Guido Riembauer, [mundialis](https://www.mundialis.de/) Anika Weinmann,
[mundialis](https://www.mundialis.de/)

