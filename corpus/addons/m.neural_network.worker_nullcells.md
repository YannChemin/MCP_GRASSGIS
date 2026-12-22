# m.neural_network.worker_nullcells

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/m.neural_network/m.neural_network.worker_nullcells`
> **Language**: make, python. Entry point: `m.neural_network.worker_nullcells.py`.
> **Status**: local source; not necessarily published online.

Worker module for m.neural_network.preparedata_part1 to check null cells.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| value | string | no | no |  | Value for the northern edge |
| value | string | no | no |  | Value for the southern edge |
| value | string | no | no |  | Value for the eastern edge |
| value | string | no | no |  | Value for the western edge |
| value | string | no | no |  | 2D grid resolution (north-south and east-west) |
| map |  |  |  |  | The name of input raster map |
| name | string | yes | no |  | Unique Name of the tile |
| orig_mapset | string | yes | no |  | Name of original mapset |

## Source map

- `m.neural_network.worker_nullcells.py`: `cleanup@103`, `main@114`

