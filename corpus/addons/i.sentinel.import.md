# i.sentinel.import

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.sentinel`
> **Language**: make, python. Entry point: `i.sentinel.import/i.sentinel.import.py`.
> **Status**: local source; not necessarily published online.

Imports Sentinel satellite data downloaded from Copernicus Open Access Hub using i.sentinel.download.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Reproject raster data using r.import if needed
- `-l` Link raster data instead of importing
- `-o` Override projection check (use current location's projection)
- `-c` Import cloud masks
- `-s` Import cloud shadow masks
- `-n` Do not unzip SAFE-files if they are already extracted
- `-p` Print raster data to be imported and exit
- `-j` Write meta data json for each band to LOCATION/MAPSET/cell_misc/BAND/description.json

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Name of input directory with downloaded Sentinel data |
| unzip_dir |  | no |  |  | Name of directory into which Sentinel zip-files are extracted (default=input) |
| pattern |  |  |  |  | Band name pattern to import |
| pattern_file |  |  |  |  | File name pattern to import |
| extent | string | no | no | input | Output raster map extent |
| memory | integer | no | no | 300 | Cache size for raster rows |
| register_output |  | no |  |  | Name for output file to use with t.register |
| metadata |  | no |  |  | Name of directory into which Sentinel metadata json dumps are saved |
| cloud_area_threshold | double | no |  | 1 | Threshold above which areas of clouds and/or cloud shadows will be masked (in hectares) |
| cloud_probability_threshold | integer | no |  | 65 | Minimum cloud probability for pixels to be masked |
| cloud_output | string | no | no | vector | Create cloud mask as raster or vector map |

## Source map

- `i.sentinel.coverage/i.sentinel.coverage.py`: `cleanup@117`, `scenename_split@131`, `get_size@183`, `main@209`
- `i.sentinel.download/i.sentinel.download.py`: `create_dir@197`, `normalize_time@211`, `parse_scene_size@226`, `main@283`
- `i.sentinel.import/i.sentinel.import.py`: `main@1028`
- `i.sentinel.mask/i.sentinel.mask.py`: `parse_input_file@213`, `get_sun_position@237`, `get_overlap@346`, `is_decreasing@385`, `cleanup@393`, `compute_shadow_shift@400`, `create_empty_maps@468`, `main@481`
- `i.sentinel.parallel.download/i.sentinel.parallel.download.py`: `scenename_split@126`, `main@170`
- `i.sentinel.preproc/i.sentinel.preproc.py`: `main@177`

