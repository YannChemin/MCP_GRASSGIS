# i.rotate

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.rotate`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Rotates the image around the centre of the computational window

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| angle |  |  |  | 20.0 | Rotation angle |

## Source map

- `main.c`: `ad2d@28`, `main@38`

## Documentation found in the project

<!-- source: i.rotate.html -->

## DESCRIPTION

*i.rotate* rotates an input raster by a clockwise angle.

## NOTES

## TODO

Checking if all pixels in the output raster are populated; if not, apply an NN algorithm.

## SEE ALSO

*[r.flip](r.flip.html)*

## AUTHOR

Yann Chemin, CGIAR, Sri Lanka

<!-- source: i.rotate.md -->

## DESCRIPTION

*i.rotate* rotates an input raster by a clockwise angle.

## NOTES

## TODO

Checking if all pixels in the output raster are populated; if not, apply
an NN algorithm.

## SEE ALSO

*[r.flip](r.flip.md)*

## AUTHOR

Yann Chemin, CGIAR, Sri Lanka

