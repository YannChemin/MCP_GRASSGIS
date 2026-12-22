# m.neural_network.tindex

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.tindex`
> **Language**: make, python. Entry point: `m.neural_network.tindex.py`.
> **Status**: local source; not necessarily published online.

Create tile index for data preparation as first step for the process of creating a neural network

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

- `m.neural_network.tindex.py`: `cleanup@170`, `main@190`
- `tindex_helper.py`: `make_grid@38`, `init_tindex@104`, `init_tindex_elements@122`, `add_tile_to_tindex@142`, `make_2level_grid@167`, `check_tile_intersection_with_aoi@247`, `remove_tiles_with_null_cells@282`, `split_train_val_test@358`, `export_tindex@420`

