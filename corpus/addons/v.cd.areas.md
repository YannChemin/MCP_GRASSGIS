# v.cd.areas

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/rvr_interface/grass-gis-addons/m.analyse.buildings`
> **Language**: make, python. Entry point: `v.cd.areas/v.cd.areas.py`.
> **Status**: local source; not necessarily published online.

Calculates difference between two vector layers (e.g. buildings).

## Interface (from parser directives / C definitions)

Flags:

- `-q` Calculate quality measures completeness and correctness

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| reference |  |  |  | reference_buildings | Name of the reference vector layer |
| min_size | integer | yes | no | 5 | Minimum size of identified change areas in sqm |
| max_fd | double | yes | no | 2.5 | Maximum value of fractal dimension of identified change areas (see v.to.db) |
| tile_size | integer | yes | no | 1000 | Define edge length of grid tiles for parallel processing |

## Source map

- `analyse_buildings_lib/analyse_buildings_lib.py`: `build_raster_vrt@28`, `check_addon@50`, `clean_columns@66`, `create_grid@89`, `get_bins@186`, `get_percentile@200`, `get_free_ram@227`, `reset_region@254`, `set_nprocs@267`, `switch_to_new_mapset@305`, `test_memory@343`, `verify_mapsets@365`
- `r.extract.buildings.worker/r.extract.buildings.worker.py`: `cleanup@145`, `extract_buildings@181`, `main@517`
- `r.extract.buildings/r.extract.buildings.py`: `cleanup@183`, `main@233`
- `r.extract.greenroofs.worker/r.extract.greenroofs.worker.py`: `try_remove_mask@183`, `cleanup@197`, `prepare_buildings_of_area@220`, `main@236`
- `r.extract.greenroofs/r.extract.greenroofs.py`: `try_remove_mask@231`, `cleanup@245`, `calculate_auxiliary_datasets_and_brightness@301`, `calculate_gb_threshold@348`, `create_building_mask@386`, `main@424`
- `v.cd.areas.worker/v.cd.areas.worker.py`: `cleanup@88`, `detect_changes@102`, `main@338`
- `v.cd.areas/v.cd.areas.py`: `cleanup@124`, `main@141`

