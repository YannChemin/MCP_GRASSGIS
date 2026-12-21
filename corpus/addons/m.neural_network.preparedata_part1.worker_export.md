# m.neural_network.preparedata_part1.worker_export

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/misc/m.neural_network`
> **Language**: make, python, shell. Entry point: `m.neural_network.preparedata_part1.worker_export/m.neural_network.preparedata_part1.worker_export.py`.
> **Status**: local source; also in grass-addons (online).

Worker module for m.neural_network.preparedata_part1 to export data.

**Keywords**: raster](https://grass.osgeo.org/grass-stable/manuals/raster.html), vector](https://grass.osgeo.org/grass-stable/manuals/vector.html)

## Interface (from parser directives / C definitions)

Flags:

- `-l` Export reference or segmentation data as training data suggestion (additionally the unscaled nDSM as helper map for labelling)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| value | string | no | no |  | Value for the northern edge |
| value | string | no | no |  | Value for the southern edge |
| value | string | no | no |  | Value for the eastern edge |
| value | string | no | no |  | Value for the western edge |
| value | string | no | no |  | 2D grid resolution (north-south and east-west) |
| image_bands_group |  |  |  |  | The imagery group with all imagery raster bands, e.g. for DOPs RGBI raster bands |
| ndsm |  | no |  |  | Name of the nDSM raster |
| ndsm_scaled |  | no |  |  | Name of the scaled nDSM raster |
| reference |  | no |  |  | Name of the reference vector map |
| segmentation_minsize | integer | no |  | 80 | Minimum number of cells in a segment |
| segmentation_threshold | double | no |  | 0.3 | Threshold = 0 merges only identical segments; threshold = 1 merges all |
| label_qml |  | no |  |  | Optional qml file, for training data or rather exported label files |
| imagery_export_type | string | yes |  | Byte | Export type for imagery (default: Byte) |
| output_dir |  |  | no |  | The directory will be split into train and apply |
| name | string | yes | no |  | Unique Name of the tile |
| orig_mapset | string | yes | no |  | Name of original mapset |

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

