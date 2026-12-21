# i.sentinel_1.change

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/imagery/i.sentinel_1`
> **Language**: make, python. Entry point: `i.sentinel_1.change/i.sentinel_1.change.py`.
> **Status**: local source; also in grass-addons (online).

Extracts changes from Sentinel-1 Scenes from two dates.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| date1_vv |  |  |  |  | Input raster map of first date in VV polarization (dB) |
| date1_vh |  |  |  |  | Input raster map of first date in VH polarization (dB) |
| date2_vv |  |  |  |  | Input raster map of second date in VV polarization (dB) |
| date2_vh |  |  |  |  | Input raster map of second date in VH polarization (dB) |
| change_threshold | double |  |  | 0.75 | Minimum change in ratio (date2/date1) map to be considered (all areas with values from (1-<change_threshold>) to (1+<change_threshold>) will be considered unchanged) |
| min_size | double |  |  | 1.0 | Minimum size of identified changed areas in ha |
| output |  |  |  |  | Output raster map containing areas of change |

## Source map

- `i.sentinel_1.change/i.sentinel_1.change.py`: `cleanup@78`, `main@86`
- `i.sentinel_1.download_asf/i.sentinel_1.download_asf.py`: `cleanup@150`, `main@164`
- `i.sentinel_1.forest.mask/i.sentinel_1.forest.mask.py`: `cleanup@116`, `calc_vv_vh_ratio_and_rvi@125`, `create_forest_segments@180`, `smooth_forest_mask@247`, `main@292`
- `i.sentinel_1.import/SnappyFunctions.py`: `AutoDetectUtmZone@33`, `SceneExtent@50`, `GeoJson2WKT@72`, `ApplyOrbitFile@81`, `ThermalNoiseRemoval@93`, `RCalibration@105`, `TerrainCorrection@128`, `ImSubset@180`, `ApplyBandMath@199`, `CreateLayerStack@212`, `SpeckleFilter@223`, `TerrainFlattening@243`, `BorderNoiseRemoval@263`
- `i.sentinel_1.import/i.sentinel_1.import.py`: `cleanup@116`, `main@129`
- `i.sentinel_1.mosaic/i.sentinel_1.mosaic.py`: `cleanup@127`, `freeRAM@153`, `test_memory@180`, `transform_coord@190`, `move_pointa_towards_pointb@198`, `shrink_footprint@206`, `main@352`

