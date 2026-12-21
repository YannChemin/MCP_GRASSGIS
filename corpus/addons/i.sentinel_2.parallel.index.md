# i.sentinel_2.parallel.index

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/imagery/i.sentinel_2`
> **Language**: make, python. Entry point: `i.sentinel_2.parallel.index/i.sentinel_2.parallel.index.py`.
> **Status**: local source; also in grass-addons (online).

Calculates different indices and texture measures in parallel.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| red |  | no |  |  | Name of red band |
| nir |  | no |  |  | Name of NIR band |
| green |  | no |  |  | Name of green band |
| blue |  | no |  |  | Name of blue band |
| swir |  | no |  |  | Name of swir band |
| output |  | yes |  |  | Name for output index name |
| index | string | yes | no |  | Index to be calculated |

## Source map

- `i.sentinel_2.autotraining/i.sentinel_2.autotraining.py`: `cleanup@154`, `test_percentage@169`, `get_percentile@178`, `get_or_string@194`, `main@199`
- `i.sentinel_2.ndvidiff/i.sentinel_2.ndvidiff.py`: `cleanup@174`, `main@189`
- `i.sentinel_2.parallel.index/i.sentinel_2.parallel.index.py`: `cleanup@94`, `main@103`
- `i.sentinel_2.sen2cor/i.sentinel_2.sen2cor.py`: `cleanup@111`, `main@139`

