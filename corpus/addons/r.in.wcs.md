# r.in.wcs

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.in.wcs`
> **Language**: make, python. Entry point: `r.in.wcs.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports coverage from WCS server.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Get the server capabilities then exit
- `-r` Reproject raster data using r.import if needed

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| url | string | yes |  | http://...? | Service URL (typically http://.../mapserv? ) |
| coverage | string | no | no |  | Coverage name to request |
| urlparams | string |  |  |  | Additional query parameters to pass to the server |
| username | string |  |  |  | Username for server connection |
| password | string |  |  |  | Password for server connection |
| output | string | no |  |  | Name for output raster map (default: coveragename) |
| location | string | no |  |  | Name for new location to create |
| region | string | no |  |  | Name for region instead of current region |
| crs | string | no |  |  | A valid CRS string to pass at WCS request |

## Source map

- `r.in.wcs.py`: `main@502`

## Documentation found in the project

<!-- source: r.in.wcs.html -->

## DESCRIPTION

*r.in.wcs.py* downloads and imports coverage from WCS server.

## SEE ALSO

*[r.in.wms](https://grass.osgeo.org/grass-stable/manuals/r.in.wms.html)*

## AUTHOR

Martin Zbinden

<!-- source: r.in.wcs.md -->

## DESCRIPTION

*r.in.wcs.py* downloads and imports coverage from WCS server.

## SEE ALSO

*[r.in.wms](https://grass.osgeo.org/grass-stable/manuals/r.in.wms.html)*

## AUTHOR

Martin Zbinden

