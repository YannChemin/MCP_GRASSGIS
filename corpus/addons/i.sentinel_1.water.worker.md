# i.sentinel_1.water.worker

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/temporal/t.sentinel_1.water`
> **Language**: make, python. Entry point: `i.sentinel_1.water.worker/i.sentinel_1.water.worker.py`.
> **Status**: local source; also in grass-addons (online).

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

- `i.sentinel_1.water.worker/i.sentinel_1.water.worker.py`: `main@98`
- `i.sentinel_1.water/i.sentinel_1.water.py`: `cleanup@139`, `raster2numpy@161`, `bimodalcheck@179`, `tiled_autothreshold@212`, `adapted_regiongrowing@314`, `main@410`
- `r.water.validate/r.water.validate.py`: `cleanup@57`, `main@70`
- `t.sentinel_1.watermasks/t.sentinel_1.watermasks.py`: `cleanup@104`, `test_nprocs_memory@112`, `freeRAM@131`, `main@158`

