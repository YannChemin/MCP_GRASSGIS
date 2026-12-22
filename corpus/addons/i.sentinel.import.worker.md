# i.sentinel.import.worker

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/t.sentinel/i.sentinel.import.worker`
> **Language**: make, python. Entry point: `i.sentinel.import.worker.py`.
> **Status**: local source; not necessarily published online.

Imports Sentinel-2 data into a new mapset, and optionally resamples bands to 10m.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Reproject raster data using r.import if needed
- `-i` Resample 20/60m bands to 10m using r.resamp.interp
- `-c` Import cloud masks as raster maps
- `-j` Write metadata json for each band to LOCATION/MAPSET/json folder
- `-n` reclassify pixels with value 0 to null() using i.zero2null

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes | no |  | Name of input directory with downloaded Sentinel data |
| pattern | string | no | no |  | Band name pattern to import |
| pattern_file | string | no | no |  | File name pattern to import |
| mapsetid | string | yes | no |  | ID for mapset |
| name | string | no | no |  | Set current region from named region |
| directory | string | no | no |  | Directory to hold temporary files (they can be large) |
| metadata |  | no |  |  | Name of directory into which Sentinel metadata json dumps are saved |
| cloud_output | string | no | no | vector | Create cloud mask as raster or vector map |

## Source map

- `i.sentinel.import.worker.py`: `cleanup@153`, `freeRAM@168`, `main@195`

## Documentation found in the project

<!-- source: i.sentinel.import.worker.html -->

## DESCRIPTION

*i.sentinel.import.worker* Imports Sentinel-2 data in a new mapset, and optionally resamples to 10m.

## SEE ALSO

*[i.sentinel](i.sentinel.html) module set*

## AUTHOR

Guido Riembauer and Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: i.sentinel.import.worker.md -->

## DESCRIPTION

*i.sentinel.import.worker* Imports Sentinel-2 data in a new mapset, and
optionally resamples to 10m.

## SEE ALSO

*[i.sentinel](i.sentinel.md) module set*

## AUTHOR

Guido Riembauer and Anika Weinmann,
[mundialis](https://www.mundialis.de/), Germany

