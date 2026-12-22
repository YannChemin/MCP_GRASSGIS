# i.ortho.position

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/grass-keyhole/grass_addons/i.ortho.position`
> **Language**: make, python. Entry point: `i.ortho.position.py`.
> **Status**: local source; not necessarily published online.

Estimate sensor position from scene center and angles

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| nw |  | yes |  |  | must be decimal degrees |
| ne |  | yes |  |  | must be decimal degrees |
| sw |  | yes |  |  | must be decimal degrees |
| se |  | yes |  |  | must be decimal degrees |
| proj | string | yes |  |  | e.g. +proj=utm +zone=32 +datum=WGS84 +units=m |
| omega | double | no |  |  | Omega (pitch): Raising or lowering of the aircraft's front (turning around the wings' axis) |
| height | double | yes |  |  | Flight height |

## Source map

- `i.ortho.position.py`: `main@101`

## Documentation found in the project

<!-- source: i.ortho.position.html -->

## DESCRIPTION

*i.ortho.position* estimates the camera postion from the corner coordinates of the scene in longitudes and latitudes, omega and flight height.

The estimated parameters are kappa and the coordinates of the camera at the time of exposure. These values can be used for *i.ortho.init*

## SEE ALSO

*[i.ortho.photo](i.ortho.photo.html), [i.ortho.init](i.ortho.init.html)*

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/)

<!-- source: i.ortho.position.md -->

## DESCRIPTION

*i.ortho.position* estimates the camera postion from the corner
coordinates of the scene in longitudes and latitudes, omega and flight
height.

The estimated parameters are kappa and the coordinates of the camera at
the time of exposure. These values can be used for *i.ortho.init*

## SEE ALSO

*[i.ortho.photo](i.ortho.photo.md), [i.ortho.init](i.ortho.init.md)*

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/)

