# i.sentinel.mask

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.sentinel`
> **Language**: make, python. Entry point: `i.sentinel.mask/i.sentinel.mask.py`.
> **Status**: local source; not necessarily published online.

Creates clouds and shadows masks for Sentinel-2 images.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Set computational region to maximum image extent
- `-t` Do not delete temporary files
- `-s` Rescale input bands
- `-c` Compute only the cloud mask

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_file |  | no |  |  | Name of the .txt file with listed input bands |
| blue |  | no |  |  | Input bands |
| green |  | no |  |  | Input bands |
| red |  | no |  |  | Input bands |
| nir |  | no |  |  | Input bands |
| nir8a |  | no |  |  | Input bands |
| swir11 |  | no |  |  | Input bands |
| swir12 |  | no |  |  | Input bands |
| cloud_mask |  | no |  |  | Name of output vector cloud mask |
| cloud_raster |  | no |  |  | Name of output raster cloud mask |
| shadow_mask |  | no |  |  | Name of output vector shadow mask |
| shadow_raster |  | no |  |  | Name of output raster shadow mask |
| cloud_threshold | integer | yes |  | 50000 | Threshold for cleaning small areas from cloud mask (in square meters) |
| shadow_threshold | integer | yes |  | 10000 | Threshold for cleaning small areas from shadow mask (in square meters) |
| sun_position | string | no |  |  | Comma separted pair of values for mean sun zenith and mean sun azimuth as reported in metadata |
| mtd_file |  | no |  |  | Name of the image metadata file (MTD_TL.xml) |
| metadata |  | no |  | default | Default is LOCATION/MAPSET/cell_misc/BAND/description.json |
| scale_fac | integer | no |  | 10000 | Rescale factor |

## Source map

- `i.sentinel.coverage/i.sentinel.coverage.py`: `cleanup@117`, `scenename_split@131`, `get_size@183`, `main@209`
- `i.sentinel.download/i.sentinel.download.py`: `create_dir@197`, `normalize_time@211`, `parse_scene_size@226`, `main@283`
- `i.sentinel.import/i.sentinel.import.py`: `main@1028`
- `i.sentinel.mask/i.sentinel.mask.py`: `parse_input_file@213`, `get_sun_position@237`, `get_overlap@346`, `is_decreasing@385`, `cleanup@393`, `compute_shadow_shift@400`, `create_empty_maps@468`, `main@481`
- `i.sentinel.parallel.download/i.sentinel.parallel.download.py`: `scenename_split@126`, `main@170`
- `i.sentinel.preproc/i.sentinel.preproc.py`: `main@177`

