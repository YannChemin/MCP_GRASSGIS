# r.incora.postproc

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/raster/r.incora`
> **Language**: make, python. Entry point: `r.incora.postproc/r.incora.postproc.py`.
> **Status**: local source; also in grass-addons (online).

Postprocesses classification maps containing a mixed pixels class.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| classification |  |  |  |  | Name of classification map with 7 classes |
| elevation |  |  |  |  | Name of digital elevation model |
| coastline |  |  |  |  | Name of binary land/sea raster |
| water |  |  |  |  | Name of water/non-water raster |
| roads |  |  |  |  | Name of roads raster |
| output |  |  |  |  | Name of output classification map with 6 classes |

## Source map

- `r.incora.change/r.incora.change.py`: `cleanup@137`, `main@149`
- `r.incora.postproc/r.incora.postproc.py`: `cleanup@69`, `main@77`
- `v.incora.training_data/v.incora.training_data.py`: `cleanup@134`, `get_percentile@154`, `main@168`

