# i.sentinel_1.water.worker

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/t.sentinel_1.water/i.sentinel_1.water.worker`
> **Language**: make, python. Entry point: `i.sentinel_1.water.worker.py`.
> **Status**: local source; not necessarily published online.

i.sentinel_1.water.worker is a worker addon for the parallel processing of i.sentinel_1.water.

## Interface (from parser directives / C definitions)

Flags:

- `-m` Copy and apply MASK from original mapset

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes | no |  | S-1 data must be calibrated and in logarithmic scale (dB). The second last part of the scene name split by '_' must contain the polarisation (VV or VH) |
| output | string | yes | no |  | Output binary water map |
| name | string | yes | no |  | Name of new mapset to run i.sentinel_1.water |
| hand_rast | string | yes | no |  | Raster containing Height Above Nearest Drainage (HAND) values |
| hand_max | string | no | no | 15.0 | Maximum HAND value (meters above drainage network) where water areas are assumed |
| polarisation | string | yes | no |  | Polarisation: VV or VH |

## Source map

- `i.sentinel_1.water.worker.py`: `main@98`

## Documentation found in the project

<!-- source: i.sentinel_1.water.worker.html -->

## DESCRIPTION

*i.sentinel_1.water.worker* is a worker Addon to run *i.sentinel_1.water* in parallel in a dedicated mapset.

## NOTES

## SEE ALSO

*[Overview of t.sentinel_1.water toolset](t.sentinel_1.water.html)*

*[i.sentinel_1.water](i.sentinel_1.water.html) (addon)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

<!-- source: i.sentinel_1.water.worker.md -->

## DESCRIPTION

*i.sentinel_1.water.worker* is a worker Addon to run
*i.sentinel_1.water* in parallel in a dedicated mapset.

## NOTES

## SEE ALSO

*[Overview of t.sentinel_1.water toolset](t.sentinel_1.water.md)*

*[i.sentinel_1.water](i.sentinel_1.water.md) (addon)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

