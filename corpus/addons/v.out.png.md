# v.out.png

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.out.png`
> **Language**: make, python. Entry point: `v.out.png.py`.
> **Status**: local source; not necessarily published online.

Export vector map as PNG

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| rgb_column | string |  |  |  | Name of color definition column |
| compression | integer |  |  | 6 | (0 = none, 1 = fastest, 9 = best) |
| width | integer |  |  | 640 | Width of PNG file |
| height | integer |  |  | 480 | Height of PNG file |

## Source map

- `v.out.png.py`: `main@67`

## Documentation found in the project

<!-- source: v.out.png.html -->

## DESCRIPTION

*v.out.png* exports a GRASS vector map in non-georeferenced Portable Network Graphics (PNG) image format, respecting the current region resolution and bounds. By default it look for a color table, set using [v.colors](https://grass.osgeo.org/grass-stable/manuals/v.colors.html) you can also set the attribute table where read the feature color.

Optionally the user can choose to export a World File (.wld) to provide basic georeferencing support using the **-w** flag.

## SEE ALSO

*[r.out.png](https://grass.osgeo.org/grass-stable/manuals/r.out.png.html), [r.out.gdal](https://grass.osgeo.org/grass-stable/manuals/r.out.gdal.html), [r.in.png](https://grass.osgeo.org/grass-stable/manuals/r.in.png.html), [v.colors.png](https://grass.osgeo.org/grass-stable/manuals/v.colors.html)*

## AUTHORS

Luca Delucchi  
World file support by Anika Bettge and Markus Neteler

<!-- source: v.out.png.md -->

## DESCRIPTION

*v.out.png* exports a GRASS vector map in non-georeferenced Portable
Network Graphics (PNG) image format, respecting the current region
resolution and bounds. By default it look for a color table, set using
[v.colors](https://grass.osgeo.org/grass-stable/manuals/v.colors.html)
you can also set the attribute table where read the feature color.

Optionally the user can choose to export a World File (.wld) to provide
basic georeferencing support using the **-w** flag.

## SEE ALSO

*[r.out.png](https://grass.osgeo.org/grass-stable/manuals/r.out.png.html),
[r.out.gdal](https://grass.osgeo.org/grass-stable/manuals/r.out.gdal.html),
[r.in.png](https://grass.osgeo.org/grass-stable/manuals/r.in.png.html),
[v.colors.png](https://grass.osgeo.org/grass-stable/manuals/v.colors.html)*

## AUTHORS

Luca Delucchi  
World file support by Anika Bettge and Markus Neteler

