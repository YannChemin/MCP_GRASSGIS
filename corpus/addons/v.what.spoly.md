# v.what.spoly

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.what.spoly`
> **Language**: make, python. Entry point: `v.what.spoly.py`.
> **Status**: local source; not necessarily published online.

Queries vector map with overlapping "spaghetti" polygons (e.g. Landsat footprints) at given location. Polygons must have not intersected boundaries.

## Interface (from parser directives / C definitions)

Flags:

- `-p` Only print selected polygons

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes | no |  | Name of input polygon vector map |
| name | string | no | no |  | Name of output vector map |
| name | string | yes | no |  | Coordinates to query |

## Source map

- `v.what.spoly.py`: `cleanup@77`, `main@93`

## Documentation found in the project

<!-- source: v.what.spoly.html -->

## DESCRIPTION

*v.what.spoly* queries vector map with overlaping "spaghetti" polygons (e.g. Landsat footprints) at given location. Polygons must have not intersected boundaries (not cleaned).

## NOTES

Module only runs in locations with Cartesian coordinates. Module needs GDAL utilities and GDAL-Python to be installed.

## EXAMPLES

<div class="code">

        v.what.spoly.py input=poly out=poly_select coor=465113.204082,5436513.2449

</div>

## SEE ALSO

*[v.what](https://grass.osgeo.org/grass-stable/manuals/v.what.html)*

## AUTHOR

Alexander Muriy (IEG RAS, Moscow)

<!-- source: v.what.spoly.md -->

## DESCRIPTION

*v.what.spoly* queries vector map with overlaping "spaghetti" polygons
(e.g. Landsat footprints) at given location. Polygons must have not
intersected boundaries (not cleaned).

## NOTES

Module only runs in locations with Cartesian coordinates. Module needs
GDAL utilities and GDAL-Python to be installed.

## EXAMPLES

```sh
    v.what.spoly.py input=poly out=poly_select coor=465113.204082,5436513.2449
```

## SEE ALSO

*[v.what](https://grass.osgeo.org/grass-stable/manuals/v.what.html)*

## AUTHOR

Alexander Muriy (IEG RAS, Moscow)

