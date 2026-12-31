# i.landsat.qa

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.landsat`
> **Language**: make, python. Entry point: `i.landsat.qa/i.landsat.qa.py`.
> **Status**: local source; not necessarily published online.

Reclassifies Landsat QA band according to acceptable pixel quality as defined by the user.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| dataset | string | no |  | landsat_ot_c2_l2 | Landsat dataset to search for |
| designated_fill |  | no | No |  | Unacceptable conditions for Designated Fill |
| cloud |  | no | No |  | Unacceptable conditions for Clouds |
| cloud_confidence |  | no | yes |  | Unacceptable conditions for Cloud confidence |
| cloud_shadow_confidence |  | no | yes |  | Unacceptable conditions for Cloud Shaddow Confidence |
| snow_ice_confidence |  | no | yes |  | Unacceptable conditions for Snow/Ice Confidence |
| cirrus_confidence |  | no | yes |  | Unacceptable conditions for Cirrus Confidence |
| dilated_cloud |  | no | No |  | Unacceptable conditions for Pixels with Dilated Clouds (only collection 2) |
| snow |  | no | No |  | Unacceptable conditions for Snow Pixels (only collection 2) |
| clear |  | no | No |  | Unacceptable conditions for Clear Pixels (only collection 2) |
| water |  | no |  |  | Unacceptable conditions for Water Pixels (only collection 2) |
| terrain_occlusion |  | no | No |  | Unacceptable conditions for Terrain Occlusion / Dropped Pixels (only collection 1) |
| radiometric_saturation |  | no | yes |  | Unacceptable conditions for Radiometric Saturation (only collection 1) |

## Source map

- `i.landsat.download/i.landsat.download.py`: `normalize_time@164`, `get_custom_eodag_config@179`, `main@299`
- `i.landsat.import/i.landsat.import.py`: `_untar@131`, `_check_projection@184`, `_raster_resolution@196`, `_raster_epsg@210`, `_map_name@226`, `import_raster@230`, `write_register_file@263`, `print_products@294`, `main@303`
- `i.landsat.qa/i.landsat.qa.py`: `check_user_input@160`, `main@195`

