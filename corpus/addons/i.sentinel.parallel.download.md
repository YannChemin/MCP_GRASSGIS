# i.sentinel.parallel.download

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.sentinel`
> **Language**: make, python. Entry point: `i.sentinel.parallel.download/i.sentinel.parallel.download.py`.
> **Status**: local source; not necessarily published online.

Downloads Sentinel-2 images in parallel using i.sentinel.download.

## Interface (from parser directives / C definitions)

Flags:

- `-s` Use scenename/s instead of start/end/producttype to download specific S2 data (specify in the scene_name field)
- `-f` Download each Sentinel-2 datasat into an individual folder within the output folder
- `-e` Use ESA-style scenename/s to download from USGS

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| settings |  | no |  |  | Full path to settings file (user, password) |
| scene_name |  | no | yes |  | Names of the scenes to be downloaded |
| output |  | no |  |  | Name for output directory where to store downloaded Sentinel data |
| clouds | integer | no |  | 20 | Maximum cloud cover percentage for Sentinel scene |
| producttype | string | no |  | S2MSI2A | Sentinel product type to filter |
| start | string |  |  |  | Start date ('YYYY-MM-DD') |
| end | string |  |  |  | End date ('YYYY-MM-DD') |
| datasource |  |  |  | ESA_COAH | Data-Hub to download scenes from |
| limit | integer | no |  |  | Maximum number of scenes to filter/download |

## Source map

- `i.sentinel.coverage/i.sentinel.coverage.py`: `cleanup@117`, `scenename_split@131`, `get_size@183`, `main@209`
- `i.sentinel.download/i.sentinel.download.py`: `create_dir@197`, `normalize_time@211`, `parse_scene_size@226`, `main@283`
- `i.sentinel.import/i.sentinel.import.py`: `main@1028`
- `i.sentinel.mask/i.sentinel.mask.py`: `parse_input_file@213`, `get_sun_position@237`, `get_overlap@346`, `is_decreasing@385`, `cleanup@393`, `compute_shadow_shift@400`, `create_empty_maps@468`, `main@481`
- `i.sentinel.parallel.download/i.sentinel.parallel.download.py`: `scenename_split@126`, `main@170`
- `i.sentinel.preproc/i.sentinel.preproc.py`: `main@177`

