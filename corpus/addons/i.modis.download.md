# i.modis.download

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.modis`
> **Language**: make, python. Entry point: `i.modis.download/i.modis.download.py`.
> **Status**: local source; not necessarily published online.

Download single or multiple tiles of MODIS products using pyModis.

## Interface (from parser directives / C definitions)

Flags:

- `-d` Debug mode, writing more info into the log file
- `-g` Return the name of file containing the list of HDF tiles downloaded in shell script style
- `-c` Do not perform GDAL check on downloaded images
- `-l` List more info about the supported MODIS products

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| settings |  | no |  |  | Full path to settings file or '-' for standard input, empty for .netrc file |
| product | string | no | yes | lst_terra_daily_1000 | Name of MODIS product(s) |
| tiles | string | no |  |  | e.g.: h18v04 |
| startday | string | no |  |  | Format: YYYY-MM-DD. If not set the download starts from current date and goes back 10 days. If not endday is set, the download stops 10 days after the startday |
| endday | string | no |  |  | Format: YYYY-MM-DD. To use only with startday |
| folder | string | no |  |  | If not set, path to settings file is used |

## Source map

- `i.modis.download/i.modis.download.py`: `check_folder@101`, `checkdate@112`, `main@160`
- `i.modis.import/i.modis.import.py`: `list_files@139`, `spectral@183`, `confile@202`, `metadata@245`, `modis_prefix@279`, `import_tif@288`, `findfile@364`, `doy2date@372`, `single@380`, `mosaic@462`, `main@588`
- `libmodis/rmodislib.py`: `get_proj@23`

