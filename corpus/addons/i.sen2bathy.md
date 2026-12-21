# i.sen2bathy

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.sen2bathy.opencl`
> **Language**: make, python. Entry point: `i.sen2bathy.py`.
> **Status**: local source; not necessarily published online.

Generates satellite-derived bathymetry from Sentinel-2 imagery using Stumpf and Lyzenga methods (Saeed et al. 2026).

## Interface (from parser directives / C definitions)

Flags:

- `-c` Use cloud masking
- `-f` Force re-download/import even if data exists

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| start | string | yes |  |  | Start date (YYYY-MM-DD) |
| end | string | yes |  |  | End date (YYYY-MM-DD) |
| clouds | integer | no |  | 20 | Maximum cloud cover percentage |
| method | string | no |  | stumpf | Bathymetry method |
| name | string | no |  |  | Vector points map with known depths for calibration |
| column |  | no |  |  | Column with depth values (positive depth or depth below surface; sign handled) |
| name | string | yes | no |  | Output bathymetry raster name |
| prefix | string | no |  | s2bathy | Prefix for temporary/imported raster maps |
| resolution | integer | no |  | 10 | Output resolution in meters |

## Source map

- `i.sen2bathy.py`: `cleanup@123`, `main@136`

