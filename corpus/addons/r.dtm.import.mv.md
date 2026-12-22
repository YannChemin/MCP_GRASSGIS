# r.dtm.import.mv

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dem.import/r.dtm.import.mv`
> **Language**: make, python. Entry point: `r.dtm.import.mv.py`.
> **Status**: local source; not necessarily published online.

Downloads DTM for Mecklenburg-Vorpommern and aoi.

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

- `r.dtm.import.mv.py`: `cleanup@116`, `main@133`

