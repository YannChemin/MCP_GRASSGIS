# i.sentinel.coverage

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.sentinel`
> **Language**: make, python. Entry point: `i.sentinel.coverage/i.sentinel.coverage.py`.
> **Status**: local source; not necessarily published online.

Checks the area coverage of Sentinel-1 or Sentinel-2 scenes selected by filters.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| settings |  |  |  |  | Full path to settings file (user, password) |
| area |  |  |  |  | Area input vector maps |
| start | string |  |  |  | Start date ('YYYY-MM-DD') |
| end | string |  |  |  | End date ('YYYY-MM-DD') |
| producttype | string | no |  | S2MSI2A | Sentinel product type to filter |
| clouds | integer | no | no |  | Maximum cloud cover percentage for Sentinel scene |
| minpercent | integer | no | no |  | Minimal percentage of coverage for Sentinel scene; error otherwise |
| names | string | no | yes |  | Sentinel-1 or Sentinel-2 names |
| output |  | no |  |  | Output file with a list of Sentinel-1 or Sentinel-2 scene names |

## Source map

- `i.sentinel.coverage/i.sentinel.coverage.py`: `cleanup@117`, `scenename_split@131`, `get_size@183`, `main@209`
- `i.sentinel.download/i.sentinel.download.py`: `create_dir@197`, `normalize_time@211`, `parse_scene_size@226`, `main@283`
- `i.sentinel.import/i.sentinel.import.py`: `main@1028`
- `i.sentinel.mask/i.sentinel.mask.py`: `parse_input_file@213`, `get_sun_position@237`, `get_overlap@346`, `is_decreasing@385`, `cleanup@393`, `compute_shadow_shift@400`, `create_empty_maps@468`, `main@481`
- `i.sentinel.parallel.download/i.sentinel.parallel.download.py`: `scenename_split@126`, `main@170`
- `i.sentinel.preproc/i.sentinel.preproc.py`: `main@177`

