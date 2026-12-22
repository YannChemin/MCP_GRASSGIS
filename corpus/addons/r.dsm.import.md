# r.dsm.import

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dem.import/r.dsm.import`
> **Language**: make, python. Entry point: `r.dsm.import.py`.
> **Status**: local source; not necessarily published online.

Downloads DSM for specified federal state and aoi.

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep downloaded data in the download directory
- `-r` Use native data resolution
- `-o` For local data import: if no matching local data found, try to access via open data portal
- `-n` For local data import: no federal state folder in local_data_dir needed (works only if not for another federal state data should be downloaded)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Polygon of the area of interest to set region |
| federal_state | string | no | yes |  | Federal state(s) related to the area of interest e.g.:"Nordrhein-Westfalen" |
| federal_state_file |  | no |  |  | Path to text file containing the federal state(s) related to the area of interest |
| local_data_dir |  | no |  |  | Directory with raster map of DSMs to import (e.g. VRT) |
| download_dir |  | no | no |  | Path to download folder |
| alignment_raster |  | no |  |  | Name of raster map, used for raster alignment (if not given, dem extent and region resolution is used) |
| nprocs | integer | no | no | -2 | Number of cores for multiprocessing, -2 is the number of available cores - 1 |
| metadata | string | no | no |  | Path to metadata output file (markdown format) |
| metadata_file | string | no |  |  | Temporary file for metadata URLs (used by r.ndsm.import) |

## Source map

- `r.dsm.import.py`: `cleanup@168`, `get_addon_name@176`, `main@181`

