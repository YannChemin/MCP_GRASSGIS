# r.dop.import.worker

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/r.dop.import/r.dop.import.worker.sh`
> **Language**: make, python. Entry point: `r.dop.import.worker.sh.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports single Digital Orthophotos (DOPs) in Schleswig-Holstein

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep downloaded data in the download directory

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| aoi |  | no |  |  | Vector map to restrict DOP import to |
| download_dir |  | no | no |  | Path to download folder |
| tile_key |  | yes |  |  | Key of tile-DOP to import |
| tile_url |  | yes |  |  | URL of tile-DOP to import |
| name | string | yes | no |  | Name for new mapset |
| orig_region |  | yes |  |  | Original region |
| resolution_to_import |  | no |  |  | Resolution of region, for which DOP will be imported |
| raster_name |  |  |  |  | Name of raster output |

## Source map

- `r.dop.import.worker.sh.py`: `cleanup@120`, `main@139`

