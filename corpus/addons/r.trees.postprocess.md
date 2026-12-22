# r.trees.postprocess

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/rvr_interface/grass-gis-addons/m.analyse.trees`
> **Language**: make, python. Entry point: `r.trees.postprocess/r.trees.postprocess.py`.
> **Status**: local source; not necessarily published online.

Combines tree pixels to single trees.

## Interface (from parser directives / C definitions)

Flags:

- `-n` Required if tree pixel given from neural network. No filtering with thresholds and adjustment of class numbers for NN approach

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| tree_pixels |  |  |  | tree_pixels | Non-tree pixels must be NULL |
| green_raster |  | no |  | top_green_02 | Name of the green raster |
| blue_raster |  | no |  | top_blue_02 | Name of the blue raster |
| nir_raster |  | no |  | top_nir_02 | Name of the NIR raster |
| ndvi_raster |  | no |  | top_ndvi_02 | Name of the NDVI raster |
| ndsm |  | no |  | ndsm | Name of the NDSM raster |
| slope |  | no |  | ndsm_slope | Name of the nDSM slope raster |
| nearest |  |  |  | nearest_tree | Name of raster with nearest peak IDs |
| peaks |  |  |  | tree_peaks | Name of raster with peaks and ridges |
| ndwi_raster |  | no |  |  | Name of the NDWI raster |
| ndgb_raster |  | no |  |  | Name of the normalized green-blue difference raster |
| ndvi_threshold | double | no |  | 130 | NDVI threshold for potential trees |
| nir_threshold | double | no |  | 130 | NIR threshold for potential trees |
| ndsm_threshold | double | no |  | 1 | nDSM threshold for potential trees |
| slopep75_threshold | double | no |  | 70 | Threshold for 75 percentile of slope for potential trees |
| area_threshold | double | yes |  | 5 | Area size threshold for potential trees |
| trees_raster |  |  |  | tree_objects | Name for output raster with single trees |
| trees_vector |  |  |  | tree_objects | Name for output vector with single trees |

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

