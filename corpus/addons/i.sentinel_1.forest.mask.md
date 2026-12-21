# i.sentinel_1.forest.mask

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/imagery/i.sentinel_1`
> **Language**: make, python. Entry point: `i.sentinel_1.forest.mask/i.sentinel_1.forest.mask.py`.
> **Status**: local source; also in grass-addons (online).

Creates Sentinel-1 monthly mosaic based forest mask

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Polygon of the area of interest to set computational region |
| sar_img_vv |  | yes |  |  | Raster map containing VV gamma0 SAR image (db) |
| sar_img_vh |  | yes |  |  | Raster map containing VH gamma0 SAR image (db) |
| vh_thresh |  | no |  | -28.0 | Threshold marking lower border of forest-representing VH backscatter values to create core forest mask |
| vv_vh_ratio_thresh |  | no |  | 10.0,20.0 | Thresholds of forest-representing VV/VH ratio interval to create core forest mask |
| rvi_thresh |  | no |  | 0.2 | Threshold marking lower border of forest-representing RVI values to create core forest mask |
| seg_threshold |  | no |  | 0.017 | Distinction threshold used for image segmentation |
| seg_iterations |  | no |  | 30 | Maximum number of iteratons used for image segmentation |
| seg_minsize |  | no |  |  | Minimum cell number in a segment used for image segmentation |
| forest_mask |  | yes |  |  | Name of output raster map containing the forest mask |
| forest_mask_vect |  | no |  |  | Name of output vector map containing the forest mask |

## Source map

- `i.sentinel_1.change/i.sentinel_1.change.py`: `cleanup@78`, `main@86`
- `i.sentinel_1.download_asf/i.sentinel_1.download_asf.py`: `cleanup@150`, `main@164`
- `i.sentinel_1.forest.mask/i.sentinel_1.forest.mask.py`: `cleanup@116`, `calc_vv_vh_ratio_and_rvi@125`, `create_forest_segments@180`, `smooth_forest_mask@247`, `main@292`
- `i.sentinel_1.import/SnappyFunctions.py`: `AutoDetectUtmZone@33`, `SceneExtent@50`, `GeoJson2WKT@72`, `ApplyOrbitFile@81`, `ThermalNoiseRemoval@93`, `RCalibration@105`, `TerrainCorrection@128`, `ImSubset@180`, `ApplyBandMath@199`, `CreateLayerStack@212`, `SpeckleFilter@223`, `TerrainFlattening@243`, `BorderNoiseRemoval@263`
- `i.sentinel_1.import/i.sentinel_1.import.py`: `cleanup@116`, `main@129`
- `i.sentinel_1.mosaic/i.sentinel_1.mosaic.py`: `cleanup@127`, `freeRAM@153`, `test_memory@180`, `transform_coord@190`, `move_pointa_towards_pointb@198`, `shrink_footprint@206`, `main@352`

