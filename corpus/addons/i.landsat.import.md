# i.landsat.import

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.landsat`
> **Language**: make, python. Entry point: `i.landsat.import/i.landsat.import.py`.
> **Status**: local source; not necessarily published online.

Imports Landsat satellite data downloaded using i.landsat.download.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Reproject raster data using r.import if needed
- `-l` Link raster data instead of importing
- `-o` Override projection check (use current location's projection)
- `-p` Print raster data to be imported and exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Name of input directory with downloaded Landsat data |
| unzip_dir |  | no |  |  | Name of directory into which Landsat zip-files are extracted (default=input) |
| pattern |  |  |  |  | Band name pattern to import |
| pattern_file |  |  |  |  | File name pattern to import |
| extent | string | no | no | input | Output raster map extent |
| resample | string | no | no | nearest | Resampling method to use for reprojection |
| memory | integer | no | no | 300 | Cache size for raster rows |
| register_output |  | no |  |  | Name for output file to use with t.register |

## Source map

- `i.landsat.download/i.landsat.download.py`: `normalize_time@164`, `get_custom_eodag_config@179`, `main@299`
- `i.landsat.import/i.landsat.import.py`: `_untar@131`, `_check_projection@184`, `_raster_resolution@196`, `_raster_epsg@210`, `_map_name@226`, `import_raster@230`, `write_register_file@263`, `print_products@294`, `main@303`
- `i.landsat.qa/i.landsat.qa.py`: `check_user_input@160`, `main@195`

