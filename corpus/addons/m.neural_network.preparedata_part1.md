# m.neural_network.preparedata_part1

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.preparedata_part1`
> **Language**: make, python. Entry point: `m.neural_network.preparedata_part1.py`.
> **Status**: local source; not necessarily published online.

Prepare data for creating a neuronal network or applying a neuronal network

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

- `m.neural_network.preparedata_part1.py`: `cleanup@164`, `main@185`, `export_tile@418`

