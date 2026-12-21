# m.neural_network.tindex

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/misc/m.neural_network`
> **Language**: make, python, shell. Entry point: `m.neural_network.tindex/m.neural_network.tindex.py`.
> **Status**: local source; also in grass-addons (online).

Create tile index for data preparation as first step for the process of creating a neural network

**Keywords**: raster](https://grass.osgeo.org/grass-stable/manuals/raster.html), vector](https://grass.osgeo.org/grass-stable/manuals/vector.html)

## Interface (from parser directives / C definitions)

Flags:

- `-t` Prepare data for training mode i.e. split into train, val and optional test
- `-s` Option for skipping the check for null cells in the training tiles (will lead to fail during training). This can be used if the user is sure that there are no null cells in the input data and wants to save time by skipping this step. If this flag is set, all tiles will be exported, even if they contain null cells. This speeds up processing.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | if not given, the current region is used |
| image_band |  |  |  |  | The raster defines the output resolution and will additionally be used for checking null-cells |
| tile_size | integer | yes |  | 512 | Creates tiles of size <tile_size>,<tile_size> |
| tile_overlap | integer | yes |  | 128 | Overlap of the created tiles in cells |
| suffix | string | no |  |  | Use the suffix to provide a unique ID for e.g. a specific flight campaign year |
| output_dir |  |  | no |  | Directory where the tile index should be stored |
| val_percentage | integer | yes |  | 20 | Percentage of training tiles to be used as validation during training |
| test_percentage | integer | no |  | 0 | Percentage of training tiles to be used as testing data during training |
| num_tiles_ind_group_row | integer | no |  |  | For two level tiling of training tiles: number of tiles in each row per independent group (level 1 tile) |
| num_tiles_ind_group_col | integer | no |  |  | For two level tiling of training tiles: number of tiles in each column per independent group (level 1 tile) |

## Source map

- `m.neural_network.apply/m.neural_network.apply.py`: `main@68`
- `m.neural_network.postprocessing.patch/m.neural_network.postprocessing.patch.py`: `cleanup@82`, `main@90`
- `m.neural_network.postprocessing.snapref/m.neural_network.postprocessing.snapref.py`: `cleanup@104`, `get_attributes@111`, `main@122`
- `m.neural_network.postprocessing.vectorize/m.neural_network.postprocessing.vectorize.py`: `cleanup@77`, `restore_corners@86`, `main@146`
- `m.neural_network.preparedata_part1.worker_export/m.neural_network.preparedata_part1.worker_export.py`: `cleanup@180`, `main@191`
- `m.neural_network.preparedata_part1/m.neural_network.preparedata_part1.py`: `cleanup@164`, `main@185`, `export_tile@418`
- `m.neural_network.preparedata_part2.worker_label/m.neural_network.preparedata_part2.worker_label.py`: `cleanup@99`, `main@107`
- `m.neural_network.preparedata_part2/m.neural_network.preparedata_part2.py`: `cleanup@126`, `get_tile_infos@141`, `vrt_relative_paths@192`, `build_vrts@207`, `main@247`
- `m.neural_network.test/m.neural_network.test.py`: `main@66`
- `m.neural_network.tindex/m.neural_network.tindex.py`: `cleanup@170`, `main@190`
- `m.neural_network.tindex/tindex_helper.py`: `make_grid@38`, `init_tindex@104`, `init_tindex_elements@122`, `add_tile_to_tindex@142`, `make_2level_grid@167`, `check_tile_intersection_with_aoi@247`, `remove_tiles_with_null_cells@282`, `split_train_val_test@358`, `export_tindex@420`
- `m.neural_network.train/m.neural_network.train.py`: `plot_curve@130`, `main@154`
- `m.neural_network.worker_nullcells/m.neural_network.worker_nullcells.py`: `cleanup@103`, `main@114`

