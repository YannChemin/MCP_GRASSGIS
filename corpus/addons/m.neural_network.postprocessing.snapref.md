# m.neural_network.postprocessing.snapref

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/misc/m.neural_network`
> **Language**: make, python, shell. Entry point: `m.neural_network.postprocessing.snapref/m.neural_network.postprocessing.snapref.py`.
> **Status**: local source; also in grass-addons (online).

Merges classification vector with reference data.

**Keywords**: raster](https://grass.osgeo.org/grass-stable/manuals/raster.html), vector](https://grass.osgeo.org/grass-stable/manuals/vector.html)

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| a_input_classification |  | yes |  |  | Input vector classification (a_<...> for attribute columns) |
| b_input_reference |  | yes |  |  | Reference data for merging (b_<...> for attribute columns) |
| output |  | yes |  |  | merged vector output |
| class_col |  | yes |  | class_number | Attribute column containing attribute of class number |
| merge_col |  | yes |  |  | Attribute column containing attribute of reference data, along which should be merged |
| merge_col_null_value | integer | no |  | -1 | Dummy value for null value areas of reference data (should be value, which is not contained within the not-null attributes) |
| rmarea_thres_inside | double | yes |  |  | Threshold for removing small areas, inside reference area |
| rmarea_where_inside |  | yes |  |  | User specific SQL query for cleaning up, inside reference area (Use a_ and b_ attributes) |
| rmarea_thres_outside | double | yes |  |  | Threshold for removing small areas, outside reference area |
| snap | double | no |  | 0.0001 | Snapping threshold in map units |
| rmarea_where_outside |  | yes |  |  | User specific SQL query for cleaning up, outside reference area (Use a_ and b_ attributes) |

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

