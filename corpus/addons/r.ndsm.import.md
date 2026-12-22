# r.ndsm.import

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dem.import/r.ndsm.import`
> **Language**: make, python. Entry point: `r.ndsm.import.py`.
> **Status**: local source; not necessarily published online.

Downloads DSM and DTM for specified federal state and aoi and creates a single file of a normalised DSM.

## Interface (from parser directives / C definitions)

Flags:

- `-k` keep downloaded data in the downloaddirectory
- `-r` Use native data resolution
- `-o` For local data import: if no matching local data found, try to access via open data portal
- `-n` For local data import: no federal state folder in local_data_dir needed (works only if not for another federal state data should be downloaded)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Polygon of the area of interest to set region |
| federal_state | string | no | yes |  | Federal state(s) related to the area of interest e.g.:"Nordrhein-Westfalen" |
| federal_state_file |  | no |  |  | Path to text file containing the federal state(s) related to the area of interest |
| local_data_dir_ndsm |  | no |  |  | Directory with raster map of nDSMs to import (e.g. VRT) |
| local_data_dir_idsm |  | no |  |  | Directory with raster map of iDSMs to import (e.g. VRT) |
| local_data_dir_dsm |  | no |  |  | Directory with raster map of DSMs to import (e.g. VRT) |
| local_data_dir_dtm |  | no |  |  | Directory with raster map of DTMs to import (e.g. VRT) |
| download_dir |  | no | no |  | path of download folder |
| alignment_raster |  | no |  |  | Name of raster map, used for raster alignment (if not given, dem extent and region resolution is used) |
| metadata | string | no | no |  | Path to metadata output file (markdown format) |

## Source map

- `r.ndsm.import.py`: `cleanup@177`, `compute_ndsm@186`, `check_completeness_of_ndsm@213`, `get_addon_name@251`, `main@256`

