# i.sar.speckle

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.sar.speckle`
> **Language**: make, python. Entry point: `i.sar.speckle.py`.
> **Status**: local source; not necessarily published online.

Remove speckle from SAR image

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Name of input image |
| output |  | yes |  |  | Name of output image |
| method |  | yes |  | lee | Method for speckle removal |
| size | integer | yes |  | 11 | Size of neighborhood |

## Source map

- `i.sar.speckle.py`: `lee_filter@64`, `main@105`

## Documentation found in the project

<!-- source: i.sar.speckle.html -->

## DESCRIPTION

A simple procedure to reduce speckle noise in SAR images.

So far, the only algorithm implemented is the Lee filter. So, the *method* parameter is set to *lee* by default.

The *size* parameter is the one used in [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html) and is used to calculate local mean and local square mean. It must be odd.

## REFERENCES

Lee, J. S. (1986). Speckle suppression and analysis for synthetic aperture radar images. Optical engineering, 25(5), 255636.

## SEE ALSO

[r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html)

## AUTHOR

Margherita Di Leo

<!-- source: i.sar.speckle.md -->

## DESCRIPTION

A simple procedure to reduce speckle noise in SAR images.

So far, the only algorithm implemented is the Lee filter. So, the
*method* parameter is set to *lee* by default.

The *size* parameter is the one used in
[r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html)
and is used to calculate local mean and local square mean. It must be
odd.

## REFERENCES

Lee, J. S. (1986). Speckle suppression and analysis for synthetic
aperture radar images. Optical engineering, 25(5), 255636.

## SEE ALSO

[r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html)

## AUTHOR

Margherita Di Leo

