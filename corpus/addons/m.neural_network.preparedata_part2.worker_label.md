# m.neural_network.preparedata_part2.worker_label

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.preparedata_part2.worker_label`
> **Language**: make, python. Entry point: `m.neural_network.preparedata_part2.worker_label.py`.
> **Status**: local source; not necessarily published online.

Worker module for m.neural_network.preparedata_part2 to check and rasterize label data

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| img_path |  | yes | no |  | Path to the corresponding imagery raster file |
| class_column | string | yes | no | class_number | Column of the label vector that holds the class number |
| class_values | integer | yes | yes | 2 | Expected and output values for the class/es of interest |
| no_class_value | integer | yes | no | 1 | Can be understood as a "rest" class for a multiclass system and a "no-class" for a binary classification |
| reclassify_rules |  | no | no |  | If desired, file with rules for reclassification of input class values |
| num_null_cells_label | integer |  |  | 0 | This can be used to account for small acceptable gaps in the vector data, which would lead to null cells in the rasterized label. |

## Source map

- `m.neural_network.preparedata_part2.worker_label.py`: `cleanup@99`, `main@107`

