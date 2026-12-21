# i.sentinel.import.worker

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/temporal/t.sentinel`
> **Language**: make, python. Entry point: `i.sentinel.import.worker/i.sentinel.import.worker.py`.
> **Status**: local source; also in grass-addons (online).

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

- `i.sentinel.import.worker/i.sentinel.import.worker.py`: `cleanup@153`, `freeRAM@168`, `main@195`
- `i.sentinel.mask.worker/i.sentinel.mask.worker.py`: `main@186`
- `t.sentinel.import/t.sentinel.import.py`: `cleanup@250`, `test_nprocs_memory@267`, `freeRAM@291`, `main@318`
- `t.sentinel.mask/t.sentinel.mask.py`: `cleanup@122`, `test_nprocs@137`, `main@149`

