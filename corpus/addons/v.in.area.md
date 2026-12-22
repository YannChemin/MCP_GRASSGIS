# v.in.area

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/v.in.area`
> **Language**: make, python, shell. Entry point: `v.in.area.py`.
> **Status**: local source; not necessarily published online.

Checks if the input vector map (geometry type is points or polygons) is partly located inside a given area.

## Interface (from parser directives / C definitions)

Flags:

- `-e` Throw error, if input map does not overlap with area

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| map |  |  |  |  | Input vector map to check |
| area |  |  |  |  | Input area vector map |
| type | string | no | yes | auto | Feature type of input vector map |

## Source map

- `v.in.area.py`: `cleanup@67`, `test_requiered_data@81`, `main@91`

## Documentation found in the project

<!-- source: v.in.area.html -->

## DESCRIPTION

*v.in.area* checks if the input vector map is partly inside a given area.

## SEE ALSO

*[v.what.vect](https://grass.osgeo.org/grass-stable/manuals/v.what.vect.html), [v.overlay](https://grass.osgeo.org/grass-stable/manuals/v.overlay.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: v.in.area.md -->

## DESCRIPTION

*v.in.area* checks if the input vector map is partly inside a given
area.

## SEE ALSO

*[v.what.vect](https://grass.osgeo.org/grass-stable/manuals/v.what.vect.html),
[v.overlay](https://grass.osgeo.org/grass-stable/manuals/v.overlay.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

