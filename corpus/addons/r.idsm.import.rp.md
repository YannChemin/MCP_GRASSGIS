# r.idsm.import.rp

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dem.import/r.idsm.import.rp`
> **Language**: make, python. Entry point: `r.idsm.import.rp.py`.
> **Status**: local source; not necessarily published online.

Downloads iDSM for Rheinland-Pfalz and aoi.

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep downloaded data in the download directory
- `-r` Use native data resolution

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Polygon of the area of interest to set region |
| download_dir |  | no | no |  | Path to download folder |
| alignment_raster |  | no |  |  | Name of raster map, used for raster alignment (if not given, dem extent and region resolution is used) |
| metadata_file | string | no |  |  | Temporary file for metadata URLs |

## Source map

- `r.idsm.import.rp.py`: `cleanup@109`, `main@123`

