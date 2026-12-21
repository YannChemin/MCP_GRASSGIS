# i.sentinel_1.water

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/temporal/t.sentinel_1.water`
> **Language**: make, python. Entry point: `i.sentinel_1.water/i.sentinel_1.water.py`.
> **Status**: local source; also in grass-addons (online).

Automatic thresholding and region growing to detect water areas in S1 GRD scenes.

## Interface (from parser directives / C definitions)

Flags:

- `-m` Don't run automatic threshold identification. Provide thresholds via water_boundary_thresh and water_core_thresh instead.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes | no |  | S-1 data must be calibrated and in logarithmic scale (dB). The second last part of the scene name split by '_' must contain the polarisation (VV or VH) |
| output | string | yes | no |  | Output binary water map |
| hand_rast | string | yes | no |  | Raster containing Height Above Nearest Drainage (HAND) values |
| water_core_thresh | string | no | no |  | All areas below water_core_thresh will be selected as core water areas |
| water_boundary_thresh | string | no | no |  | All areas below water_boundary_thresh will be selected as water boundary areas |
| iterations | integer | no | no | 50 | Iterations of region growing algorithm (i.segment) |
| segment_threshold | string | no | no | 0.1 | Must be between 0 and 1 |
| hand_max | string | no | no | 15.0 | Maximum HAND value (meters above drainage network) where water areas are assumed |
| polarization | string | yes | no |  | Must be VV or VH |

## Source map

- `i.sentinel_1.water.worker/i.sentinel_1.water.worker.py`: `main@98`
- `i.sentinel_1.water/i.sentinel_1.water.py`: `cleanup@139`, `raster2numpy@161`, `bimodalcheck@179`, `tiled_autothreshold@212`, `adapted_regiongrowing@314`, `main@410`
- `r.water.validate/r.water.validate.py`: `cleanup@57`, `main@70`
- `t.sentinel_1.watermasks/t.sentinel_1.watermasks.py`: `cleanup@104`, `test_nprocs_memory@112`, `freeRAM@131`, `main@158`

