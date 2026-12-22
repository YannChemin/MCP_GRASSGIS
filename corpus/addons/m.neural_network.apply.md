# m.neural_network.apply

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.apply`
> **Language**: make, python. Entry point: `m.neural_network.apply.py`.
> **Status**: local source; not necessarily published online.

Applies a neural network for semantic segmentation.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| data_dir |  |  |  |  | Name of the input data directory containing subfolder with unlabled images |
| input_model_path |  | yes |  |  | Name of the input model directory |
| num_classes | integer | no |  | 2 | Number of classes for classification (default 2) |
| output_path | string | yes |  |  | Name of the output directory for discrete classification |
| output_path_prob | string | no |  |  | Name of the output directory for class probabilities |

## Source map

- `m.neural_network.apply.py`: `main@68`

