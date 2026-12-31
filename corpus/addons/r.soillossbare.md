# r.soillossbare

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.soillossbare`
> **Language**: make, python. Entry point: `r.soillossbare.py`.
> **Status**: local source; not necessarily published online.

Calculates annual soil loss [t/(ha*a)] for bare soil. Use r.soillosscropland.py afterwards for grown soil.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Remove intermediate results

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | Output map (soilloss for ungrown soil) |
| name |  | yes | no | r.terraflow | Module for flowaccumulation calculation |
| name | string | yes |  |  | Digital Elevation Model |
| float | string | yes |  | 2 | Resolution of Digital Elevation Model (x y) |
| name | string | yes |  |  | K-Factor (soil erodibility factor) |
| name | string | yes |  |  | R-Factor (rain erosivity factor) |
| name | string | no |  |  | Fieldblock raster map with NULL/0-values as barrier |
| name | string | no |  |  | Fieldblock vector map |
| name | string | no |  |  | Flowaccumulation raster map (instead of calculation) |
| float | string | no |  | 0.4 | RUSLE3D exponential m (0.2..0.6) |
| float | string | no |  | 1.3 | RUSLE3D exponential n (1.2..1.6) |

## Source map

- `r.soillossbare.py`: `main@480`

## Documentation found in the project

<!-- source: r.soillossbare.html -->

## DESCRIPTION

*r.soillossbare* calculates the annual soil loss \[t/(ha\*a)\] for bare soil. Generates a "out_soillossbare" raster map and intermediate results.

Also use *r.soillosscropland* afterwards for grown soil.

## REFERENCES

Mitasova H, Mitas L, 1999. Modeling soil detachment with RUSLE 3d using GIS. <http://fatra.cnr.ncsu.edu/~hmitaso/gmslab/erosion/usle.html>

## SEE ALSO

*[r.soillosscropland](r.soillosscropland.html)*

## AUTHOR

Martin Zbinden

<!-- source: r.soillossbare.md -->

## DESCRIPTION

*r.soillossbare* calculates the annual soil loss \[t/(ha\*a)\] for bare
soil. Generates a "out\_soillossbare" raster map and intermediate
results.

Also use *r.soillosscropland* afterwards for grown soil.

## REFERENCES

Mitasova H, Mitas L, 1999. Modeling soil detachment with RUSLE 3d using
GIS. <http://fatra.cnr.ncsu.edu/~hmitaso/gmslab/erosion/usle.html>

## SEE ALSO

*[r.soillosscropland](r.soillosscropland.md)*

## AUTHOR

Martin Zbinden

