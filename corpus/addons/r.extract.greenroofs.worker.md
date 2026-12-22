# r.extract.greenroofs.worker

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/rvr_interface/grass-gis-addons/m.analyse.buildings`
> **Language**: make, python. Entry point: `r.extract.greenroofs.worker/r.extract.greenroofs.worker.py`.
> **Status**: local source; not necessarily published online.

Worker GRASS GIS addon to extract greenroofs.

## Interface (from parser directives / C definitions)

Flags:

- `-s` Segment image based on nDSM, NDVI and blue/green ratio before green roof extraction
- `-t` Use trees for the selection

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| area |  |  |  |  | Vector map containing area |
| new_mapset | string | yes | no |  | Name of new mapset where to compute the building MASK |
| building_outlines |  |  |  |  | Name of vector map containing outlines of buildings |
| buildings |  |  |  |  | Name of raster map containing buildings |
| ndsm |  |  |  |  | Name of the nDSM raster |
| gb_ratio |  |  |  |  | Name of the GB-ratio raster |
| rg_ratio |  |  |  |  | Name of the RG-ratio raster |
| brightness |  |  |  |  | Name of the brightness raster |
| ndvi |  |  |  |  | Name of the NDVI raster |
| gb_thresh | integer | yes | no |  | Fix value for green-blue-ratio threshold (on a scale from 0-255) |
| ndsm_med | integer | no | no |  | Value for nDSM median |
| ndsm_p_low | integer | no | no |  | Fix value for nDSM low percentile |
| ndsm_p_high | integer | no | no |  | Fix value for nDSM high percentile |
| min_veg_size | integer | yes | no | 5 | Minimum size of roof vegetation in sqm |
| min_veg_proportion | integer | yes | no | 10 | Minimum percentage of vegetation cover on roof |
| output_vegetation |  |  |  |  | Name for output roof vegetation vector map |

## Source map

- `analyse_buildings_lib/analyse_buildings_lib.py`: `build_raster_vrt@28`, `check_addon@50`, `clean_columns@66`, `create_grid@89`, `get_bins@186`, `get_percentile@200`, `get_free_ram@227`, `reset_region@254`, `set_nprocs@267`, `switch_to_new_mapset@305`, `test_memory@343`, `verify_mapsets@365`
- `r.extract.buildings.worker/r.extract.buildings.worker.py`: `cleanup@145`, `extract_buildings@181`, `main@517`
- `r.extract.buildings/r.extract.buildings.py`: `cleanup@183`, `main@233`
- `r.extract.greenroofs.worker/r.extract.greenroofs.worker.py`: `try_remove_mask@183`, `cleanup@197`, `prepare_buildings_of_area@220`, `main@236`
- `r.extract.greenroofs/r.extract.greenroofs.py`: `try_remove_mask@231`, `cleanup@245`, `calculate_auxiliary_datasets_and_brightness@301`, `calculate_gb_threshold@348`, `create_building_mask@386`, `main@424`
- `v.cd.areas.worker/v.cd.areas.worker.py`: `cleanup@88`, `detect_changes@102`, `main@338`
- `v.cd.areas/v.cd.areas.py`: `cleanup@124`, `main@141`

