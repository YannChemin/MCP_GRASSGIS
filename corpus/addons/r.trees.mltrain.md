# r.trees.mltrain

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/rvr_interface/grass-gis-addons/m.analyse.trees`
> **Language**: make, python. Entry point: `r.trees.mltrain/r.trees.mltrain.py`.
> **Status**: local source; not necessarily published online.

Trains a random forest model for tree detection.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| red_raster |  |  |  | top_red_02 | Name of the red raster |
| green_raster |  |  |  | top_green_02 | Name of the green raster |
| blue_raster |  |  |  | top_blue_02 | Name of the blue raster |
| nir_raster |  |  |  | top_nir_02 | Name of the NIR raster |
| nearest_pixel_ndvi |  | no |  | nearest_pixel_ndvi | raster with trees identified by NDVI value |
| nearest |  | no |  | nearest_tree | Name of raster with nearest peak IDs |
| ndvi_threshold | double | no |  | 130 | NDVI threshold for potential trees |
| ndvi_raster |  |  |  | top_ndvi_02 | Name of the NDVI raster |
| ndsm |  |  |  | ndsm | Name of the nDSM raster |
| slope |  |  |  | ndsm_slope | Name of the nDSM slope raster |
| ndwi_raster |  | no |  |  | Name of the NDWI raster |
| ndgb_raster |  | no |  |  | Name of the normalized green-blue difference raster |
| trees_raw_r |  | no |  |  | Name of the preliminary tree map raster |
| trees_raw_v |  | no |  |  | Name of the preliminary tree map vector |
| num_samples | integer | no |  |  | Number of sample points for each class in training |
| group | string | yes |  | ml_input | Name of output imagery group |
| save_model |  |  |  | ml_trees_randomforest.gz | Name of file to store model results using python joblib |

## Source map

- `analyse_trees_lib/analyse_trees_lib.py`: `freeRAM@28`, `get_free_ram@58`, `switch_to_new_mapset@85`, `test_memory@123`, `verify_mapsets@145`, `set_nprocs@164`, `reset_region@202`, `create_grid@215`, `create_grid_cd@312`, `create_nearest_pixel_ndvi@424`, `compute_ndvi_neighbors@456`, `calculate_nd@518`
- `r.trees.mlapply.worker/r.trees.mlapply.worker.py`: `main@84`
- `r.trees.mlapply/r.trees.mlapply.py`: `cleanup@113`, `main@146`
- `r.trees.mltrain/r.trees.mltrain.py`: `cleanup@201`, `numsamplecheck@216`, `main@241`
- `r.trees.peaks/r.trees.peaks.py`: `cleanup@122`, `main@153`
- `r.trees.postprocess/r.trees.postprocess.py`: `cleanup@221`, `main@255`
- `r.trees.thresholds/r.trees.thresholds.py`: `cleanup@121`, `get_percentiles@144`, `main@165`
- `r.trees.traindata/r.trees.traindata.py`: `cleanup@210`, `main@233`
- `v.trees.cd.worker/v.trees.cd.worker.py`: `cleanup@87`, `same_trees@101`, `diff_trees@188`, `main@240`
- `v.trees.cd/v.trees.cd.py`: `cleanup@113`, `patch_tiles@131`, `filter_congruent@194`, `filter_difmaps@255`, `main@312`
- `v.trees.param.worker/v.trees.param.worker.py`: `cleanup@133`, `treeheight@149`, `crownarea@211`, `crowndiameter@247`, `ndvi_singletree@299`, `crownvolume@376`, `treetrunk@424`, `dist_to_parcel@544`, `dist_center_to_building@634`, `dist_to_building@728`, `dist_to_tree@791`, `main@972`
- `v.trees.param/v.trees.param.py`: `cleanup@147`, `main@169`
- `v.trees.species/v.trees.species.py`: `cleanup@187`, `main@226`

