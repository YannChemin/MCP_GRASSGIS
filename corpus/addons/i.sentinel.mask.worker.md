# i.sentinel.mask.worker

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/t.sentinel/i.sentinel.mask.worker`
> **Language**: make, python. Entry point: `i.sentinel.mask.worker.py`.
> **Status**: local source; not necessarily published online.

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

- `i.sentinel.mask.worker.py`: `main@186`

## Documentation found in the project

<!-- source: i.sentinel.mask.worker.html -->

## DESCRIPTION

*i.sentinel.mask.worker* is a worker module for the parallel execution of **i.sentinel.mask** by **t.sentinel.mask** in different mapsets.

## SEE ALSO

*[i.sentinel](i.sentinel.html) module set*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: i.sentinel.mask.worker.md -->

## DESCRIPTION

*i.sentinel.mask.worker* is a worker module for the parallel execution
of **i.sentinel.mask** by **t.sentinel.mask** in different mapsets.

## SEE ALSO

*[i.sentinel](i.sentinel.md) module set*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

