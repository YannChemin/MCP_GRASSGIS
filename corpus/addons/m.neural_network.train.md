# m.neural_network.train

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.train`
> **Language**: make, python. Entry point: `m.neural_network.train.py`.
> **Status**: local source; not necessarily published online.

Trains a neural network for semantic segmentation including the steps for initial training and finetuning.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| data_dir |  |  |  |  | Name of the input data directory containing subfolders with training data |
| img_size | integer | yes |  | 512 | Image size in pixels |
| in_channels | integer | yes |  | 5 | Number of channels used as input for classification: R-G-B-I-ndsm (default 5) |
| out_classes | integer | no |  | 2 | Number of classes for classification: tree/ no-tree (default 2) |
| model_arch | string | no | no | Unet | Model architecture for classification (default Unet) |
| encoder_name | string | no |  | resnet34 | Encoder for the classification (default resnet34) |
| encoder_weights | string | no |  | imagenet | Weights for encoder (default imagenet) |
| epochs | integer | no |  | 50 | Number of training epochs (default 50) |
| batch_size | integer | no |  | 8 | Number of tiles used per training unit (default 8) |
| input_model_path | string | no |  |  | Name of the input model directory for finetuning. |
| output_model_path | string | yes |  |  | Name of the output model directory. |
| output_train_metrics_path | string | yes |  |  | Name of the output directory containing the metrics of the training. |

## Source map

- `m.neural_network.train.py`: `plot_curve@130`, `main@154`

