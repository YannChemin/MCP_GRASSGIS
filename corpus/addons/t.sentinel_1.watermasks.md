# t.sentinel_1.watermasks

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/temporal/t.sentinel_1.water`
> **Language**: make, python. Entry point: `t.sentinel_1.watermasks/t.sentinel_1.watermasks.py`.
> **Status**: local source; also in grass-addons (online).

Calculates water masks from Sentinel-1 scenes and registers them in a space time dataset.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes | yes |  | List of Sentinel-1 scenes to process |
| output | string | yes | no |  | Name of output STRDS |
| output_title | string | no | no |  | Title of output STRDS |
| output_desc | string | no | no |  | Description of output STRDS |
| hand_rast | string | yes | no |  | Raster containing Height Above Nearest Drainage (HAND) values |
| hand_max | string | no | no | 15.0 | Maximum HAND value (meters above drainage network) where water areas are assumed |

## Source map

- `i.sentinel_1.water.worker/i.sentinel_1.water.worker.py`: `main@98`
- `i.sentinel_1.water/i.sentinel_1.water.py`: `cleanup@139`, `raster2numpy@161`, `bimodalcheck@179`, `tiled_autothreshold@212`, `adapted_regiongrowing@314`, `main@410`
- `r.water.validate/r.water.validate.py`: `cleanup@57`, `main@70`
- `t.sentinel_1.watermasks/t.sentinel_1.watermasks.py`: `cleanup@104`, `test_nprocs_memory@112`, `freeRAM@131`, `main@158`

