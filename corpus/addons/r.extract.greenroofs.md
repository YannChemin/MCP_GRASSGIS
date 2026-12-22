# r.extract.greenroofs

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/rvr_interface/grass-gis-addons/m.analyse.buildings`
> **Language**: make, python. Entry point: `r.extract.greenroofs/r.extract.greenroofs.py`.
> **Status**: local source; not necessarily published online.

Extracts green roofs from nDSM, NDVI, GB-Ratio, FNK and building outlines.

## Interface (from parser directives / C definitions)

Flags:

- `-s` Segment image based on nDSM, NDVI and blue/green ratio before green roof extraction

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| ndsm |  |  |  | ndsm | Name of the nDSM raster |
| ndvi |  |  |  | dop_ndvi_05 | Name of the NDVI raster |
| red |  |  |  | dop_red_05 | Name of the red DOP raster |
| green |  |  |  | dop_green_05 | Name of the green DOP raster |
| blue |  |  |  | dop_blue_05 | Name of the blue DOP raster |
| fnk |  | no |  |  | Name of vector map containing the Flaechennutzungskartierung |
| fnk_column |  |  |  |  | Name of integer column containing FNK-code |
| buildings |  |  |  | building_outlines | Name of vector map containing outlines of buildings |
| trees |  | no |  |  | Vector map containing tree polygons |
| used_thresh |  | yes | no | gb_thresh | Set if the percentile or the threshold of the Green-Blue-Ratio should be used: gb_thresh or gb_perc |
| gb_thresh | integer | no | no | 145 | Fix Green-Blue-Ratio threshold (on a scale from 0-255) |
| gb_perc | integer | no | no | 25 | Green-Blue-Ratio percentile in green areas to use for thresholding |
| min_veg_size | integer | yes | no | 5 | Minimum size of roof vegetation in sqm |
| min_veg_proportion | integer | yes | no | 10 | Minimum percentage of vegetation cover on roof |
| output_buildings |  |  |  | buildings_with_green_roofs | Name for output buildings vector map |
| output_vegetation |  |  |  | green_roofs | Name for output roof vegetation vector map |
| tile_size | integer | yes | no | 1000 | Define edge length of grid tiles for parallel processing |

## Source map

- `analyse_buildings_lib/analyse_buildings_lib.py`: `build_raster_vrt@28`, `check_addon@50`, `clean_columns@66`, `create_grid@89`, `get_bins@186`, `get_percentile@200`, `get_free_ram@227`, `reset_region@254`, `set_nprocs@267`, `switch_to_new_mapset@305`, `test_memory@343`, `verify_mapsets@365`
- `r.extract.buildings.worker/r.extract.buildings.worker.py`: `cleanup@145`, `extract_buildings@181`, `main@517`
- `r.extract.buildings/r.extract.buildings.py`: `cleanup@183`, `main@233`
- `r.extract.greenroofs.worker/r.extract.greenroofs.worker.py`: `try_remove_mask@183`, `cleanup@197`, `prepare_buildings_of_area@220`, `main@236`
- `r.extract.greenroofs/r.extract.greenroofs.py`: `try_remove_mask@231`, `cleanup@245`, `calculate_auxiliary_datasets_and_brightness@301`, `calculate_gb_threshold@348`, `create_building_mask@386`, `main@424`
- `v.cd.areas.worker/v.cd.areas.worker.py`: `cleanup@88`, `detect_changes@102`, `main@338`
- `v.cd.areas/v.cd.areas.py`: `cleanup@124`, `main@141`

