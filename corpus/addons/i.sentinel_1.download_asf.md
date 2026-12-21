# i.sentinel_1.download_asf

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/imagery/i.sentinel_1`
> **Language**: make, python. Entry point: `i.sentinel_1.download_asf/i.sentinel_1.download_asf.py`.
> **Status**: local source; also in grass-addons (online).

Searches and downloads SAR data from the Alaska Satellite Facility.

## Interface (from parser directives / C definitions)

Flags:

- `-l` Only list available products and exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| output | string | no |  |  | Name for output directory where to store downloaded Sentinel data |
| credentials | string | yes | no |  | Path to NASA EARTHDATA credentials file |
| start | string | no |  |  | Start date ('YYYY-MM-DD') |
| end | string | no |  |  | End date ('YYYY-MM-DD') |
| platform | string | yes |  | Sentinel-1 | Satellite platform |
| processinglevel | string | no |  | GRD | SAR processing level |
| polarization | string | no |  | VV+VH | SAR polarization |
| flight_dir | string | no |  |  | Satellite orbit direction during data acquisition |
| limit | integer | no |  |  | Maximum results to display/download |
| granules | string | no | yes |  | Downloads granules regardless of computational region and time |

## Source map

- `i.sentinel_1.change/i.sentinel_1.change.py`: `cleanup@78`, `main@86`
- `i.sentinel_1.download_asf/i.sentinel_1.download_asf.py`: `cleanup@150`, `main@164`
- `i.sentinel_1.forest.mask/i.sentinel_1.forest.mask.py`: `cleanup@116`, `calc_vv_vh_ratio_and_rvi@125`, `create_forest_segments@180`, `smooth_forest_mask@247`, `main@292`
- `i.sentinel_1.import/SnappyFunctions.py`: `AutoDetectUtmZone@33`, `SceneExtent@50`, `GeoJson2WKT@72`, `ApplyOrbitFile@81`, `ThermalNoiseRemoval@93`, `RCalibration@105`, `TerrainCorrection@128`, `ImSubset@180`, `ApplyBandMath@199`, `CreateLayerStack@212`, `SpeckleFilter@223`, `TerrainFlattening@243`, `BorderNoiseRemoval@263`
- `i.sentinel_1.import/i.sentinel_1.import.py`: `cleanup@116`, `main@129`
- `i.sentinel_1.mosaic/i.sentinel_1.mosaic.py`: `cleanup@127`, `freeRAM@153`, `test_memory@180`, `transform_coord@190`, `move_pointa_towards_pointb@198`, `shrink_footprint@206`, `main@352`

