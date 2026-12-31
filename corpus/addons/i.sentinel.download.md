# i.sentinel.download

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.sentinel`
> **Language**: make, python. Entry point: `i.sentinel.download/i.sentinel.download.py`.
> **Status**: local source; not necessarily published online.

Downloads Sentinel satellite data from Copernicus Open Access Hub, USGS Earth Explorer, or Google Cloud Storage.

## Interface (from parser directives / C definitions)

Flags:

- `-p` Print compiled query string and exit (only supported for ESA_COAH)
- `-l` List filtered products and exit
- `-s` Skip scenes that have already been downloaded after ingestiondate
- `-b` Use the borders of the AOI polygon and not the region of the AOI

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| settings |  | no |  |  | '-' for standard input |
| output |  | no |  |  | Name for output directory where to store downloaded Sentinel data |
| footprints |  | no |  |  | Name for output vector map with footprints |
| area_relation | string | no |  | Intersects | Spatial relation of footprint to AOI |
| clouds | integer | no |  |  | Maximum cloud cover percentage for Sentinel scene |
| producttype | string | no |  | S2MSI2A | Sentinel product type to filter |
| start | string |  |  |  | Start date ('YYYY-MM-DD') |
| end | string |  |  |  | End date ('YYYY-MM-DD') |
| limit | integer |  |  |  | Limit number of Sentinel products |
| query | string |  |  |  | Extra search keywords to use in the query |
| id | string |  | yes |  | List of ID to download |
| relativeorbitnumber | integer |  | yes |  | Relative orbit number to download (Sentinel-1: from 1 to 175; Sentinel-2: from 1 to 143; Sentinel-3: from 1 to 385) |
| sleep |  |  |  | 1 | Sleep time in minutes before retrying to download data from ESA LTA |
| retry |  |  |  | 5 | Maximum number of retries before skipping to the next scene at ESA LTA |
| datasource |  |  |  | ESA_CDSE | Data-Hub to download scenes from. |
| sort |  |  | yes | cloudcoverpercentage,ingestiondate,footprint | Sort by values in given order |
| order | string |  |  | asc | Sort order (see sort parameter) |

## Source map

- `i.sentinel.coverage/i.sentinel.coverage.py`: `cleanup@117`, `scenename_split@131`, `get_size@183`, `main@209`
- `i.sentinel.download/i.sentinel.download.py`: `create_dir@197`, `normalize_time@211`, `parse_scene_size@226`, `main@283`
- `i.sentinel.import/i.sentinel.import.py`: `main@1028`
- `i.sentinel.mask/i.sentinel.mask.py`: `parse_input_file@213`, `get_sun_position@237`, `get_overlap@346`, `is_decreasing@385`, `cleanup@393`, `compute_shadow_shift@400`, `create_empty_maps@468`, `main@481`
- `i.sentinel.parallel.download/i.sentinel.parallel.download.py`: `scenename_split@126`, `main@170`
- `i.sentinel.preproc/i.sentinel.preproc.py`: `main@177`

