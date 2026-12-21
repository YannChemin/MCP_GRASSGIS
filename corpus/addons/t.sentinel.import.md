# t.sentinel.import

> **Provenance**: grass-addons mirror (online: github.com/OSGeo/grass-addons) - `/home/yann/dev/grass-addons/src/temporal/t.sentinel`
> **Language**: make, python. Entry point: `t.sentinel.import/t.sentinel.import.py`.
> **Status**: local source; also in grass-addons (online).

Downloads and imports multiple Sentinel-2 scenes in parallel and creates a STRDS.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Import cloud masks as raster maps
- `-i` Resample 20/60m bands to 10m using r.resamp.interp
- `-f` Use footprint to set null values TODO!!!
- `-e` Use ESA-style scenename/s to download from USGS
- `-a` Run atmospheric correction with sen2cor before importing

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| settings |  | no |  |  | Full path to settings file (user, password) |
| clouds | integer | no |  | 100 | Maximum cloud cover percentage for Sentinel-2 scene |
| producttype | string | no |  | S2MSI2A | Sentinel-2 product type to filter |
| start | string | no |  |  | Start date ('YYYY-MM-DD') |
| end | string | no |  |  | End date ('YYYY-MM-DD') |
| datasource |  | no |  | ESA_COAH | Data-Hub to download scenes from |
| limit | integer | no |  |  | Maximum number of scenes to filter/download |
| s2names | string | no | yes |  | List of Sentinel-2 names or file with this list |
| sen2cor_path | string | no |  |  | e.g. /home/user/sen2cor |
| pattern | string | no | no |  | Band name pattern to import |
| name | string | no | no |  | Name of the output space time dataset |
| stvds_clouds | string | no | no |  | Name of the output cloudmask space time vector dataset. If not provided, it will be <strds_output>_clouds |
| strds_clouds | string | no | no |  | Name of the output cloudmask space time raster dataset. If not provided, it will be <strds_output>_clouds |
| directory | string | no | no |  | Directory to hold temporary files (they can be large) |
| extent | string | no | no | region | Data extent to use with i.sentinel.import |
| input_dir | string | no | no |  | If this option is used, no downloading will be performed. |
| nprocs | integer | no | no | 1 | Number of parallel processes to use |
| offset | integer | no |  |  | Offset to add to the Sentinel-2 bands to due to specific processing baseline (e.g. -1000) |

## Source map

- `i.sentinel.import.worker/i.sentinel.import.worker.py`: `cleanup@153`, `freeRAM@168`, `main@195`
- `i.sentinel.mask.worker/i.sentinel.mask.worker.py`: `main@186`
- `t.sentinel.import/t.sentinel.import.py`: `cleanup@250`, `test_nprocs_memory@267`, `freeRAM@291`, `main@318`
- `t.sentinel.mask/t.sentinel.mask.py`: `cleanup@122`, `test_nprocs@137`, `main@149`

