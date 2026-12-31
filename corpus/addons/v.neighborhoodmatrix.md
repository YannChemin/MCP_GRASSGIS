# v.neighborhoodmatrix

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.neighborhoodmatrix`
> **Language**: make, python. Entry point: `v.neighborhoodmatrix.py`.
> **Status**: local source; not necessarily published online.

Exports the neighborhood matrix of polygons in a vector map

## Interface (from parser directives / C definitions)

Flags:

- `-b` create bidirectional matrix (same neighborhood relation repeated twice)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| player | integer | no |  | 1 | Layer in map where polygons are to be found |
| idcolumn |  | no |  |  | Name of column containing polygon ids |

## Source map

- `v.neighborhoodmatrix.py`: `cleanup@52`, `main@56`

## Documentation found in the project

<!-- source: v.neighborhoodmatrix.html -->

## DESCRIPTION

*v.neighborhoodmatrix* identifies all adjacency relations between polygons in a vector map and exports these as a 2xn matrix where n is the number of neighborhood relations with each relation only listed in one direction (i.e. if a is neighbor of b, the list will contain a,b, but not b,a) unless the *b* flag is specified. By default, neighbors are identified by the category numbers. Using the *idcolumn* parameter the user can define a column to use as identifier of the polygons. If a path to an output file is specified, the matrix will be written to that file, otherwise it will be sent to standard output.

## NOTES

Currently the module assumes that the layer above the layer containing the polygons is empty and available for adding categories to boundaries. The module uses *v.to.db* to determine neighborhood relations.

## EXAMPLE

Send the neighborhood matrix of the census tracts of the North Carolina dataset to standard output identifying each tract by its category value:

<div class="code">

    v.neighborhoodmatrix in=census_wake2000

</div>

Idem, but identifying each tract by its STFID code and sending the output to a file:

<div class="code">

    v.neighborhoodmatrix in=census_wake2000 idcolumn=STFID output=census_neighbors.csv

</div>

## SEE ALSO

*[v.to.db](https://grass.osgeo.org/grass-stable/manuals/v.to.db.html)*

## AUTHOR

Moritz Lennert

<!-- source: v.neighborhoodmatrix.md -->

## DESCRIPTION

*v.neighborhoodmatrix* identifies all adjacency relations between
polygons in a vector map and exports these as a 2xn matrix where n is
the number of neighborhood relations with each relation only listed in
one direction (i.e. if a is neighbor of b, the list will contain a,b,
but not b,a) unless the *b* flag is specified. By default, neighbors are
identified by the category numbers. Using the *idcolumn* parameter the
user can define a column to use as identifier of the polygons. If a path
to an output file is specified, the matrix will be written to that file,
otherwise it will be sent to standard output.

## NOTES

Currently the module assumes that the layer above the layer containing
the polygons is empty and available for adding categories to boundaries.
The module uses *v.to.db* to determine neighborhood relations.

## EXAMPLE

Send the neighborhood matrix of the census tracts of the North Carolina
dataset to standard output identifying each tract by its category value:

```sh
v.neighborhoodmatrix in=census_wake2000
```

Idem, but identifying each tract by its STFID code and sending the
output to a file:

```sh
v.neighborhoodmatrix in=census_wake2000 idcolumn=STFID output=census_neighbors.csv
```

## SEE ALSO

*[v.to.db](https://grass.osgeo.org/grass-stable/manuals/v.to.db.html)*

## AUTHOR

Moritz Lennert

