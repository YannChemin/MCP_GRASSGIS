# i.modis.import

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.modis`
> **Language**: make, python. Entry point: `i.modis.import/i.modis.import.py`.
> **Status**: local source; not necessarily published online.

Import single or multiple tiles of MODIS products using pyModis.

## Interface (from parser directives / C definitions)

Flags:

- `-m` Create a mosaic for each date
- `-t` Preserve temporary files (TIF and HDF mosaic)
- `-q` Ignore the QA map layer
- `-w` Create a text file to use with t.register
- `-a` Append new file to existing file to use with t.register
- `-l` List more info about the supported MODIS products
- `-g` Print output message in shell script style

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| files |  | no |  |  | Full path to file with list of HDF files |
| resampling | string | no |  | nearest | Name of spatial resampling method |
| mrtpath |  | no |  |  | Full path to MRT directory |
| spectral subset | string | no |  |  | String of the form "( 1 0 1 0 )" to choose a subset of HDF layers to import |
| outfile |  | no |  |  | Full path to output file to use with t.register |

## Source map

- `i.modis.download/i.modis.download.py`: `check_folder@101`, `checkdate@112`, `main@160`
- `i.modis.import/i.modis.import.py`: `list_files@139`, `spectral@183`, `confile@202`, `metadata@245`, `modis_prefix@279`, `import_tif@288`, `findfile@364`, `doy2date@372`, `single@380`, `mosaic@462`, `main@588`
- `libmodis/rmodislib.py`: `get_proj@23`

