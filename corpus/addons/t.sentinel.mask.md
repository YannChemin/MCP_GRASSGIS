# t.sentinel.mask

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/temporal/t.sentinel`
> **Language**: make, python. Entry point: `t.sentinel.mask/t.sentinel.mask.py`.
> **Status**: local source; also in grass-addons (online).

Creates a space time raster data set of cloud masks and shadow masks by running i.sentinel.mask parallelized.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes | no |  | STRDS with Sentinel-2 scenes (with bands B02,B03,B04,B08,B8A,B11,B12) |
| threshold | double | no | no | 0 | Minimum ESA cloud percentage to trigger cloud and shadow detection. |
| output_clouds | string | yes | no |  | STRDS with cloud masks of Sentinel-2 scenes |
| min_size_clouds | double | no | no |  | Value option that sets the minimal area size limit (in hectares) of the clouds |
| output_shadows | string | no | no |  | STRDS with shodow masks of Sentinel-2 scenes |
| min_size_shadows | double | no | no |  | Value option that sets the minimal area size limit (in hectares) of the cloud shadows |
| name | string | no | no | default | Default is LOCATION/MAPSET/cell_misc/ |
| nprocs | integer | no | no | 1 | Number of parallel processes to use |

## Source map

- `i.sentinel.import.worker/i.sentinel.import.worker.py`: `cleanup@153`, `freeRAM@168`, `main@195`
- `i.sentinel.mask.worker/i.sentinel.mask.worker.py`: `main@186`
- `t.sentinel.import/t.sentinel.import.py`: `cleanup@250`, `test_nprocs_memory@267`, `freeRAM@291`, `main@318`
- `t.sentinel.mask/t.sentinel.mask.py`: `cleanup@122`, `test_nprocs@137`, `main@149`

