# r.incora.change

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/raster/r.incora`
> **Language**: make, python. Entry point: `r.incora.change/r.incora.change.py`.
> **Status**: local source; also in grass-addons (online).

Runs r.change.stats and does post processing for incora.

## Interface (from parser directives / C definitions)

Flags:

- `-f` Filter change detection product using a mode filter of size window_size

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  |  |  |  | It is assumed that the second raster is the later one |
| output_cd |  | no | no |  | Name of total output change detection map |
| output_water |  | no | no |  | Name of output change detection map of water areas |
| output_bu |  | no | no |  | Name of output change detection map of built-up areas |
| output_forest |  | no | no |  | Name of output change detection map of forest areas |
| output_lowveg |  | no | no |  | Name of output change detection map of low vegetation areas |
| output_bare |  | no | no |  | Name of output change detection map of bare soil areas |
| output_agr |  | no | no |  | Name of output change detection map of agriculture areas |
| minsize | string | no | no | 1.0 | Smaller areas will be deleted from the output raster(s) |
| mode_winsize | integer | no | no | 3 | -f flag must be set |
| gain_winsize | integer | no | no | 4 | Window size of information gain filter in r.change.info |
| gain_thresh | string | no | no | 0.5 | All areas < gain_thresh are omitted from the output maps |

## Source map

- `r.incora.change/r.incora.change.py`: `cleanup@137`, `main@149`
- `r.incora.postproc/r.incora.postproc.py`: `cleanup@69`, `main@77`
- `v.incora.training_data/v.incora.training_data.py`: `cleanup@134`, `get_percentile@154`, `main@168`

