# i.landsat.download

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.landsat`
> **Language**: make, python. Entry point: `i.landsat.download/i.landsat.download.py`.
> **Status**: local source; not necessarily published online.

Downloads Landsat TM, ETM and OLI data from EarthExplorer using landsatxplore library

## Interface (from parser directives / C definitions)

Flags:

- `-l` List filtered products and exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| settings |  | no |  |  | '-' for standard input |
| output |  | no |  |  | Name for output directory where to store downloaded Landsat data |
| datasource | string | no |  | planetary_computer | Data source to use for searching and downloading landsat scenes |
| clouds | integer | no |  | 100 | Maximum cloud cover percentage for Landsat scene |
| dataset | string | no |  | landsat_9_ot_c2_l2 | Landsat dataset to search for |
| start | string |  |  |  | Start date ('YYYY-MM-DD') |
| end | string |  |  |  | End date ('YYYY-MM-DD') |
| id | string |  | yes |  | List of scenes IDs to download |
| tier | string |  | yes |  | Tiers |
| sort | string |  | yes | cloud_cover,acquisition_date | Sort by values in given order |
| order | string |  |  | asc | Sort order (see sort parameter) |
| timeout | integer |  |  | 300 | Download timeout in seconds |
| limit | integer |  |  | 50 | maximum number of Landsat scenes |

## Source map

- `i.landsat.download/i.landsat.download.py`: `normalize_time@164`, `get_custom_eodag_config@179`, `main@299`
- `i.landsat.import/i.landsat.import.py`: `_untar@131`, `_check_projection@184`, `_raster_resolution@196`, `_raster_epsg@210`, `_map_name@226`, `import_raster@230`, `write_register_file@263`, `print_products@294`, `main@303`
- `i.landsat.qa/i.landsat.qa.py`: `check_user_input@160`, `main@195`

