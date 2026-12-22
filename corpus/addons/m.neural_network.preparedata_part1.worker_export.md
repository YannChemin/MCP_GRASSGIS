# m.neural_network.preparedata_part1.worker_export

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.preparedata_part1.worker_export`
> **Language**: make, python. Entry point: `m.neural_network.preparedata_part1.worker_export.py`.
> **Status**: local source; not necessarily published online.

Worker module for m.neural_network.preparedata_part1 to export data.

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

- `m.neural_network.preparedata_part1.worker_export.py`: `cleanup@180`, `main@191`

