# r.to.vect.tiled

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.to.vect.tiled`
> **Language**: make, python. Entry point: `r.to.vect.tiled.py`.
> **Status**: local source; not necessarily published online.

Converts a raster map into vector tiles.

## Interface (from parser directives / C definitions)

Flags:

- `-s` Smooth corners of linear features
- `-v` Use raster values as categories instead of unique sequence (CELL only)
- `-z` Table is not created. Currently supported only for points.
- `-b` Recommended for massive point conversion
- `-t` Do not create attribute table
- `-p` Patch the tiles

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| output | string | yes | no |  | Output base name |
| type | string | yes | no |  | Feature type |
| name | string | no | no | value | Name must be SQL compliant |
| x | integer | no | no | 2 | Number of tiles in x direction |
| y | integer | no | no | 2 | Number of tiles in y direction |

## Source map

- `r.to.vect.tiled.py`: `main@111`

## Documentation found in the project

<!-- source: r.to.vect.tiled.html -->

## DESCRIPTION

*r.to.vect.tiled* vectorizes the **input** raster map and produces several tiled vector maps covering the current region.

Vectorizing a large raster map with *r.to.vect* can require a lot of memory. In these cases, *r.to.vect.tiled* can reduce memory usage by vectorizing each tile separately.

The tiles are optionally patched together with the *-p* flag.

## SEE ALSO

*[r.to.vect](https://grass.osgeo.org/grass-stable/manuals/r.to.vect.html), [g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [v.patch](https://grass.osgeo.org/grass-stable/manuals/v.patch.html), [r.thin](https://grass.osgeo.org/grass-stable/manuals/r.thin.html), [v.clean](https://grass.osgeo.org/grass-stable/manuals/v.clean.html)*

## AUTHOR

Markus Metz

<!-- source: r.to.vect.tiled.md -->

## DESCRIPTION

*r.to.vect.tiled* vectorizes the **input** raster map and produces
several tiled vector maps covering the current region.

Vectorizing a large raster map with *r.to.vect* can require a lot of
memory. In these cases, *r.to.vect.tiled* can reduce memory usage by
vectorizing each tile separately.

The tiles are optionally patched together with the *-p* flag.

## SEE ALSO

*[r.to.vect](https://grass.osgeo.org/grass-stable/manuals/r.to.vect.html),
[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html),
[v.patch](https://grass.osgeo.org/grass-stable/manuals/v.patch.html),
[r.thin](https://grass.osgeo.org/grass-stable/manuals/r.thin.html),
[v.clean](https://grass.osgeo.org/grass-stable/manuals/v.clean.html)*

## AUTHOR

Markus Metz

