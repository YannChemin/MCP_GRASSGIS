# r.water.validate

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/t.sentinel_1.water/r.water.validate`
> **Language**: make, python. Entry point: `r.water.validate.py`.
> **Status**: local source; not necessarily published online.

Compares estimated watermap with raster reference.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input_reference | string | yes | no |  | Non-water areas must be 0, water areas must be 1 |
| input_watermap | string | yes | no |  | Non-water areas must be 0, water areas must be 1 |

## Source map

- `r.water.validate.py`: `cleanup@57`, `main@70`

## Documentation found in the project

<!-- source: r.water.validate.html -->

## DESCRIPTION

*r.water.validate* compares the estimated watermap with a raster map reference.

## NOTES

## SEE ALSO

*[Overview of t.sentinel_1.water toolset](t.sentinel_1.water.html)*

*[i.sentinel_1.import](i.sentinel_1.import.html) (addon), [i.segment](https://grass.osgeo.org/grass-stable/manuals/i.segment.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

<!-- source: r.water.validate.md -->

## DESCRIPTION

*r.water.validate* compares the estimated watermap with a raster map
reference.

## NOTES

## SEE ALSO

*[Overview of t.sentinel_1.water toolset](t.sentinel_1.water.md)*

*[i.sentinel_1.import](i.sentinel_1.import.md) (addon),
[i.segment](https://grass.osgeo.org/grass-stable/manuals/i.segment.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

