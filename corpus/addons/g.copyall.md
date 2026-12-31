# g.copyall

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/general/g.copyall`
> **Language**: make, python. Entry point: `g.copyall.py`.
> **Status**: local source; not necessarily published online.

Copies all or a filtered subset of files of selected type from another mapset to the current working mapset.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| mapset |  | yes |  |  | Mapset to copy files from |
| datatype | string | yes |  | rast | Choose type of GRASS data to copy |
| filter | string | no |  |  | Search pattern to filter data files to copy |
| filter_type | string | no |  | select all | Type of search pattern to use |
| output_prefix | string | no |  |  | Optional prefix for output raster maps |

## Source map

- `g.copyall.py`: `main@69`

## Documentation found in the project

<!-- source: g.copyall.html -->

## DESCRIPTION

***g.copyall*** copies maps/files of a specified from a selected mapset to the current working mapset. All maps/files can be copied or a subset of maps/files specified by a wildcard pattern or regular expression. Optionally, a prefix can be added to all files copied and vector topology can be rebuilt to match currently running version of GRASS.

## EXAMPLES

Copy all raster maps from mapset "test" to current mapset and prefix them with "fromtest":

<div class="code">

    g.copyall mapset=test output_prefix=fromtest

</div>

Copy all vector maps beginning with "s" from mapset "test" to current mapset:

<div class="code">

    g.copyall mapset=test datatype=vect filter="s*"

</div>

## SEE ALSO

*[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html), [g.copy](https://grass.osgeo.org/grass-stable/manuals/g.copy.html)*

## AUTHOR

Michael Barton (Arizona State University, USA)

<!-- source: g.copyall.md -->

## DESCRIPTION

***g.copyall*** copies maps/files of a specified from a selected mapset
to the current working mapset. All maps/files can be copied or a subset
of maps/files specified by a wildcard pattern or regular expression.
Optionally, a prefix can be added to all files copied and vector
topology can be rebuilt to match currently running version of GRASS.

## EXAMPLES

Copy all raster maps from mapset "test" to current mapset and prefix
them with "fromtest":

```sh
g.copyall mapset=test output_prefix=fromtest
```

Copy all vector maps beginning with "s" from mapset "test" to current
mapset:

```sh
g.copyall mapset=test datatype=vect filter="s*"
```

## SEE ALSO

*[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html),
[g.copy](https://grass.osgeo.org/grass-stable/manuals/g.copy.html)*

## AUTHOR

Michael Barton (Arizona State University, USA)

