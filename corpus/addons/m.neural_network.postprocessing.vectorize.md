# m.neural_network.postprocessing.vectorize

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.postprocessing.vectorize`
> **Language**: make, python. Entry point: `m.neural_network.postprocessing.vectorize.py`.
> **Status**: local source; not necessarily published online.

Vectorizes classification raster output and clean up results.

## Interface (from parser directives / C definitions)

Flags:

- `-s` This smoothes corners which is sometimes not desired
- `-c` Keep corners after the generalization this is only meaningful for single tiles as the training tiles

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input raster classification |
| output |  | yes |  |  | Output vector classification |
| rmarea_thres | double | no |  | 5 | Threshold for cleaning up small areas in square meters |
| generalize_thres | double | no |  |  | Default: input raster resolution |

## Source map

- `m.neural_network.postprocessing.vectorize.py`: `cleanup@77`, `restore_corners@86`, `main@146`

