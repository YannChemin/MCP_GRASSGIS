# i.sentinel_1.mosaic

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/imagery/i.sentinel_1`
> **Language**: make, python. Entry point: `i.sentinel_1.mosaic/i.sentinel_1.mosaic.py`.
> **Status**: local source; also in grass-addons (online).

Searches for Sentinel-1 scenes based on current region, downloads, preprocesses, imports and patches.

## Interface (from parser directives / C definitions)

Flags:

- `-s` Apply speckle filter

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| settings |  |  |  |  | Full path to ESA scihub settings file (user, password) |
| asf_credentials |  |  |  |  | Full path to asf-credentials file |
| start | string |  |  |  | Time difference between start and end date must be within 60 days |
| end | string |  |  |  | Time difference between start and end date must be within 60 days |
| output |  | yes |  |  | Bandname suffix (e.g. Sigma0_VV_log/Sigma0_VH_log) will be added to output raster |
| outpath | string | no | no |  | Path to temporarily save downloaded files |
| bandname | string | yes | yes | Sigma0_VV,Sigma0_VH | Bands to be processed |
| external_dem | string | no | no |  | Path to locally stored DEM to perform terrain correction |

## Source map

- `i.sentinel_1.change/i.sentinel_1.change.py`: `cleanup@78`, `main@86`
- `i.sentinel_1.download_asf/i.sentinel_1.download_asf.py`: `cleanup@150`, `main@164`
- `i.sentinel_1.forest.mask/i.sentinel_1.forest.mask.py`: `cleanup@116`, `calc_vv_vh_ratio_and_rvi@125`, `create_forest_segments@180`, `smooth_forest_mask@247`, `main@292`
- `i.sentinel_1.import/SnappyFunctions.py`: `AutoDetectUtmZone@33`, `SceneExtent@50`, `GeoJson2WKT@72`, `ApplyOrbitFile@81`, `ThermalNoiseRemoval@93`, `RCalibration@105`, `TerrainCorrection@128`, `ImSubset@180`, `ApplyBandMath@199`, `CreateLayerStack@212`, `SpeckleFilter@223`, `TerrainFlattening@243`, `BorderNoiseRemoval@263`
- `i.sentinel_1.import/i.sentinel_1.import.py`: `cleanup@116`, `main@129`
- `i.sentinel_1.mosaic/i.sentinel_1.mosaic.py`: `cleanup@127`, `freeRAM@153`, `test_memory@180`, `transform_coord@190`, `move_pointa_towards_pointb@198`, `shrink_footprint@206`, `main@352`

