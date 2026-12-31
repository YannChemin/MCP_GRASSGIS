# r.richdem.flowaccumulation

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.richdem.flowaccumulation`
> **Language**: make, python. Entry point: `r.richdem.flowaccumulation.py`.
> **Status**: local source; not necessarily published online.

Calculates flow accumulation via one of a variety of methods.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input DEM |
| weights |  | no |  |  | Raster defining the amount of runoff per cell |
| method | string | yes | no |  | Method to compute the flow routing. |
| exponent | double | no | no |  | Exponent required for Holmgren and Freeman methods |
| output |  | yes |  |  | Output DEM with depressions filled |

## Source map

- `r.richdem.flowaccumulation.py`: `main@80`

## Documentation found in the project

<!-- source: r.richdem.flowaccumulation.html -->

## DESCRIPTION

PLACEHOLDER

## REFERENCES

PLACEHOLDER

## SEE ALSO

[r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir)  

## AUTHORS

Richard Barnes (algorithm and codebase), Andrew D. Wickert (GRASS frontend)

<!-- source: r.richdem.flowaccumulation.md -->

## DESCRIPTION

PLACEHOLDER

## REFERENCES

PLACEHOLDER

## SEE ALSO

[r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir)  

## AUTHORS

Richard Barnes (algorithm and codebase), Andrew D. Wickert (GRASS
frontend)

