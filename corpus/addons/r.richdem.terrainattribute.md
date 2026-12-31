# r.richdem.terrainattribute

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.richdem.terrainattribute`
> **Language**: make, python. Entry point: `r.richdem.terrainattribute.py`.
> **Status**: local source; not necessarily published online.

Calculates local terrain attributes.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input DEM |
| attribute | string | yes | no |  | Terrain attribute to calculate. |
| zscale | double | no |  | 1.0 | Scalar multiplier for elevation (vertical exaggeration) |
| output |  | yes |  |  | Output DEM with depressions filled |

## Source map

- `r.richdem.terrainattribute.py`: `main@74`

## Documentation found in the project

<!-- source: r.richdem.terrainattribute.html -->

## DESCRIPTION

PLACEHOLDER

## REFERENCES

PLACEHOLDER

## SEE ALSO

[r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir)  

## AUTHORS

Richard Barnes (algorithm and codebase), Andrew D. Wickert (GRASS frontend)

<!-- source: r.richdem.terrainattribute.md -->

## DESCRIPTION

PLACEHOLDER

## REFERENCES

PLACEHOLDER

## SEE ALSO

[r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir)  

## AUTHORS

Richard Barnes (algorithm and codebase), Andrew D. Wickert (GRASS
frontend)

