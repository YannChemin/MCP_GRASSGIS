# i.sentinel_2.parallel.index

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/i.sentinel_2/i.sentinel_2.parallel.index`
> **Language**: make, python. Entry point: `i.sentinel_2.parallel.index.py`.
> **Status**: local source; not necessarily published online.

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

- `i.sentinel_2.parallel.index.py`: `cleanup@94`, `main@103`

## Documentation found in the project

<!-- source: i.sentinel_2.parallel.index.html -->

## DESCRIPTION

*i.sentinel_2.parallel.index* calculates different indices in parallel.

## SEE ALSO

*[i.sentinel](i.sentinel.html) module set [i.sentinel_2](https://github.com/mundialis/i.sentinel_2/blob/main/i.sentinel_2.html) module set for Sentinel-2*

## AUTHOR

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/), Germany

<!-- source: i.sentinel_2.parallel.index.md -->

## DESCRIPTION

*i.sentinel_2.parallel.index* calculates different indices in parallel.

## SEE ALSO

*[i.sentinel](i.sentinel.md) module set
[i.sentinel_2](https://github.com/mundialis/i.sentinel_2/blob/main/i.sentinel_2.html)
module set for Sentinel-2*

## AUTHOR

Guido Riembauer, [mundialis GmbH & Co. KG](https://www.mundialis.de/),
Germany

