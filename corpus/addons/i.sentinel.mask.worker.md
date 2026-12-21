# i.sentinel.mask.worker

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/temporal/t.sentinel`
> **Language**: make, python. Entry point: `i.sentinel.mask.worker/i.sentinel.mask.worker.py`.
> **Status**: local source; also in grass-addons (online).

Runs i.sentinel.mask as a worker in different mapsets usually called by t.sentinel.mask.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Set computational region to maximum image extent
- `-t` Do not delete temporary files
- `-s` Rescale input bands
- `-c` Compute only the cloud mask

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes | no |  | Name of new mapset to run i.sentinel.mask |
| input_file |  | no |  |  | Name of the .txt file containing the list of input bands |
| blue |  | no |  |  | Blue input band |
| green |  | no |  |  | Green input band |
| red |  | no |  |  | Red input band |
| nir |  | no |  |  | NIR input band |
| nir8a |  | no |  |  | NIR8a input band |
| swir11 |  | no |  |  | SWIR11 input band |
| swir12 |  | no |  |  | SWIR12 input band |
| cloud_mask |  | no |  |  | Name of output vector cloud mask |
| cloud_raster |  | no |  |  | Name of output raster cloud mask |
| shadow_mask |  | no |  |  | Name of output vector shadow mask |
| shadow_raster |  | no |  |  | Name of output vector shadow mask |
| cloud_threshold | integer | yes |  | 50000 | Threshold for cleaning small areas from cloud mask (in square meters) |
| shadow_threshold | integer | yes |  | 10000 | Threshold for cleaning small areas from shadow mask (in square meters) |
| mtd_file |  | no |  |  | Name of the image metadata file (MTD_TL.xml) |
| metadata |  | no |  |  | Name of Sentinel metadata json dump |
| scale_fac | integer | no |  | 10000 | Rescale factor |

## Source map

- `i.sentinel.import.worker/i.sentinel.import.worker.py`: `cleanup@153`, `freeRAM@168`, `main@195`
- `i.sentinel.mask.worker/i.sentinel.mask.worker.py`: `main@186`
- `t.sentinel.import/t.sentinel.import.py`: `cleanup@250`, `test_nprocs_memory@267`, `freeRAM@291`, `main@318`
- `t.sentinel.mask/t.sentinel.mask.py`: `cleanup@122`, `test_nprocs@137`, `main@149`

