# m.neural_network.test

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.test`
> **Language**: make, python. Entry point: `m.neural_network.test.py`.
> **Status**: local source; not necessarily published online.

Tests a U-Net for a binary tree/ no-tree classification and provides statistical validation parameters.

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

- `m.neural_network.test.py`: `main@66`

