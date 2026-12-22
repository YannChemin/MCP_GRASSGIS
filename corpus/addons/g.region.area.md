# g.region.area

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/g.region.area`
> **Language**: make, python, shell. Entry point: `g.region.area.py`.
> **Status**: local source; not necessarily published online.

Computes the current region extent or the size of the map in square meters and compares it with the user defined maximum.

## Interface (from parser directives / C definitions)

Flags:

- `-t` Do not throw error, if region area is greater than the maximum

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| map |  | no |  |  | Input vector map to compute the area, if not set the current region is used |
| maximum | double | no | no |  | Maximum area in sqm for comparison |

## Source map

- `g.region.area.py`: `cleanup@60`, `main@69`

## Documentation found in the project

<!-- source: g.region.area.html -->

## DESCRIPTION

*g.region.area* converts the current region extent or the size of the map to a vector area and computes the area in sqm. If **maximum** is set, the script checks if the region area is less than the given maximum.

## SEE ALSO

*[v.in.region](v.in.region.html), [v.to.db](v.to.db.html)*

## AUTHORS

Anika Weinmann and Guido Riembauer, [mundialis](https://www.mundialis.de/)

<!-- source: g.region.area.md -->

## DESCRIPTION

*g.region.area* converts the current region extent or the size of the
map to a vector area and computes the area in sqm. If **maximum** is
set, the script checks if the region area is less than the given
maximum.

## SEE ALSO

*[v.in.region](v.in.region.md), [v.to.db](v.to.db.md)*

## AUTHORS

Anika Weinmann and Guido Riembauer,
[mundialis](https://www.mundialis.de/)

