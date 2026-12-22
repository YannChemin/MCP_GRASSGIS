# m.neural_network.preparedata_part2

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.preparedata_part2`
> **Language**: make, python. Entry point: `m.neural_network.preparedata_part2.py`.
> **Status**: local source; not necessarily published online.

Prepares tiled imagery and labelled data for training and application in a Neural Network (NN).

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| tindex |  | yes |  |  | must be created with m.neural_network.tindex |
| input_dir |  | yes |  |  | Name of the input directory with data prepared from part1 containing subfolders with imagery and optional ndom and/or labels per tile |
| class_column | string | yes | no | class_number | Column of the label vector that holds the class number |
| class_values | integer | yes | yes | 2 | Expected and output value for the class/es of interest |
| no_class_value | integer | yes | no | 1 | Can be understood as a "rest" class for a multiclass system and a "no-class" for a binary classification |
| reclassify_rules |  | no | no |  | If desired, file with rules for reclassification of input class values |
| num_null_cells_label | integer |  |  | 0 | This can be used to account for small acceptable gaps in the vector data, which would lead to null cells in the rasterized label. |
| output | string | yes | no |  | Name of the output directory |

## Source map

- `m.neural_network.preparedata_part2.py`: `cleanup@126`, `get_tile_infos@141`, `vrt_relative_paths@192`, `build_vrts@207`, `main@247`

