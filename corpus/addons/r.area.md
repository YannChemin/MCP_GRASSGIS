# r.area

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.area`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Name of output raster with categories 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| lesser |  |  |  | 0 | Remove areas with number of cells lower than  |
| greater |  |  |  | -1 | Remove areas with number of cells greater than  |

## Source map

- `main.c`: `main@24`

## Documentation found in the project

<!-- source: r.area.html -->

## DESCRIPTION

Module r.area reclassifies raster areas (created typically with [r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html)) to values representing their size (in cells). Additionally, it can be used to remove areas smaller or greater than a threshold.

## NOTE

If areas belonging to a certain category are not continuous every area belonging to the same category has the same area value.

## SEE ALSO

*[r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r.reclass.area](https://grass.osgeo.org/grass-stable/manuals/r.reclass.area.html)*

## AUTHOR

Jarek Jasiewicz

<!-- source: r.area.md -->

## DESCRIPTION

Module r.area reclassifies raster areas (created typically with
[r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html)) to
values representing their size (in cells). Additionally, it can be used
to remove areas smaller or greater than a threshold.

## NOTE

If areas belonging to a certain category are not continuous every area
belonging to the same category has the same area value.

## SEE ALSO

*[r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html),
[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),
[r.reclass.area](https://grass.osgeo.org/grass-stable/manuals/r.reclass.area.html)*

## AUTHOR

Jarek Jasiewicz

