# m.neural_network.test

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/misc/m.neural_network`
> **Language**: make, python, shell. Entry point: `m.neural_network.test/m.neural_network.test.py`.
> **Status**: local source; also in grass-addons (online).

Tests a U-Net for a binary tree/ no-tree classification and provides statistical validation parameters.

**Keywords**: raster](https://grass.osgeo.org/grass-stable/manuals/raster.html), vector](https://grass.osgeo.org/grass-stable/manuals/vector.html)

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| data_dir |  |  |  |  | Name of the input data directory containing subfolders with test images and masks |
| input_model_path | string | yes |  |  | Name of the input model directory |
| num_classes | integer | no |  | 2 | Number of classes for classification (default 2) |
| class_names | string | no |  | tree,no tree | Class names (default tree/ no-tree) |
| output_path | string | yes |  |  | Name of the output directory |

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

