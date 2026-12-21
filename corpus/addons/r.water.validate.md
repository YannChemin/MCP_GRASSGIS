# r.water.validate

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/temporal/t.sentinel_1.water`
> **Language**: make, python. Entry point: `r.water.validate/r.water.validate.py`.
> **Status**: local source; also in grass-addons (online).

Compares estimated watermap with raster reference.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_reference | string | yes | no |  | Non-water areas must be 0, water areas must be 1 |
| input_watermap | string | yes | no |  | Non-water areas must be 0, water areas must be 1 |

## Source map

- `i.sentinel_1.water.worker/i.sentinel_1.water.worker.py`: `main@98`
- `i.sentinel_1.water/i.sentinel_1.water.py`: `cleanup@139`, `raster2numpy@161`, `bimodalcheck@179`, `tiled_autothreshold@212`, `adapted_regiongrowing@314`, `main@410`
- `r.water.validate/r.water.validate.py`: `cleanup@57`, `main@70`
- `t.sentinel_1.watermasks/t.sentinel_1.watermasks.py`: `cleanup@104`, `test_nprocs_memory@112`, `freeRAM@131`, `main@158`

