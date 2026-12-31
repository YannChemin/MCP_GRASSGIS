# i.sentinel.preproc

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.sentinel`
> **Language**: make, python. Entry point: `i.sentinel.preproc/i.sentinel.preproc.py`.
> **Status**: local source; not necessarily published online.

Imports and performs atmospheric correction of Sentinel-2 images.

## Interface (from parser directives / C definitions)

Flags:

- `-a` Use AOD instead visibility
- `-t` Create the input text file for i.sentinel.mask
- `-r` Reproject raster data using r.import if needed
- `-i` Skip import of Sentinel bands
- `-c` Computes topographic correction of reflectance
- `-l` Link raster data instead of importing
- `-o` Override projection check (use current location's projection)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_dir |  | yes |  |  | Name of the directory where the image and metadata file are stored (*.SAFE) |
| visibility |  | no |  |  | Name of input visibility raster map (in m) |
| atmospheric_model | string | yes | no | Automatic | Select the proper Atmospheric model |
| aerosol_model | string | yes | no | Continental model | Select the proper Aerosol model |
| aod_value | string | no |  |  | AOD value at 550nm |
| aeronet_file |  | no |  |  | Name of the AERONET file for computing AOD at 550nm |
| suffix | string | yes |  |  | Suffix for output raster maps |
| min,max | string | no |  | 0,1 | Rescale output raster map |
| text_file |  | no |  |  | Name for output text file to be used as input in i.sentinel.mask |
| topo_method |  | no |  |  | Topographic correction method |
| topo_prefix |  | no |  | tcor | Prefix for topographic corrected images |
| memory | integer | no | no | 300 | Cache size for raster rows |

## Source map

- `i.sentinel.coverage/i.sentinel.coverage.py`: `cleanup@117`, `scenename_split@131`, `get_size@183`, `main@209`
- `i.sentinel.download/i.sentinel.download.py`: `create_dir@197`, `normalize_time@211`, `parse_scene_size@226`, `main@283`
- `i.sentinel.import/i.sentinel.import.py`: `main@1028`
- `i.sentinel.mask/i.sentinel.mask.py`: `parse_input_file@213`, `get_sun_position@237`, `get_overlap@346`, `is_decreasing@385`, `cleanup@393`, `compute_shadow_shift@400`, `create_empty_maps@468`, `main@481`
- `i.sentinel.parallel.download/i.sentinel.parallel.download.py`: `scenename_split@126`, `main@170`
- `i.sentinel.preproc/i.sentinel.preproc.py`: `main@177`

