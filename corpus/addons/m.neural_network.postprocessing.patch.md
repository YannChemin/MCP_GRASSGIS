# m.neural_network.postprocessing.patch

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.postprocessing.patch`
> **Language**: make, python. Entry point: `m.neural_network.postprocessing.patch.py`.
> **Status**: local source; not necessarily published online.

Patches tiles resulting from neural network inference.

## Interface (from parser directives / C definitions)

Flags:

- `-b` No cutting of edges at border tiles

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| tiles_filelist |  | no |  |  | list of tiles, which should be patched (filename) (if not all files within tiles_path should be used) |
| tiles_path |  | yes |  |  | general path to tiles |
| edge_cut | integer | no |  | 64 | edge width of tiles in cells, which will be cut of before patching (tile_overlap of grid) |
| dest_res | double | no |  |  | default is the resolution of the input tiles |
| area_threshold | double | no |  | 0.0005 | remove small areas before patching |
| output |  | yes |  | classification_patch | patched tiles output |

## Source map

- `m.neural_network.postprocessing.patch.py`: `cleanup@82`, `main@90`

