# m.neural_network.preparedata_part1

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/misc/m.neural_network`
> **Language**: make, python, shell. Entry point: `m.neural_network.preparedata_part1/m.neural_network.preparedata_part1.py`.
> **Status**: local source; also in grass-addons (online).

Prepare data for creating a neuronal network or applying a neuronal network

**Keywords**: raster](https://grass.osgeo.org/grass-stable/manuals/raster.html), vector](https://grass.osgeo.org/grass-stable/manuals/vector.html)

## Interface (from parser directives / C definitions)

Flags:

- `-l` Option for preparing labels for training data. If not set, only the tiles for the image bands and nDSM are exported, but no segmentation and labeling is performed.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| tindex |  | yes |  |  | must be created with m.neural_network.tindex |
| image_bands |  |  |  |  | The first raster defines the output resolution |
| ndsm |  | no |  |  | Name of the nDSM raster |
| dsm |  | no |  |  | Name of the DSM raster |
| dtm |  | no |  |  | Name of the DTM raster |
| ndsm_out |  | no |  |  | Name for the computed nDSM raster |
| reference |  | no |  |  | Name of the reference vector map |
| segmentation_minsize | integer | no |  | 80 | Minimum number of cells in a segment |
| segmentation_threshold | double | no |  | 0.3 | Threshold = 0 merges only identical segments; threshold = 1 merges all |
| imagery_scale_min | integer | no |  | 1 | minimum scaling value for imagery |
| imagery_scale_max | integer | no |  | 255 | maximum scaling value for imagery |
| label_qml |  | no |  |  | Optional qml file, for training data or rather exported label files. If not given, the label.qml within this repo is used for a binary tree classification. |
| output_dir |  |  | no |  | The directory will be split into train and apply |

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

