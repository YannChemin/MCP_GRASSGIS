# r.null.all

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.null.all`
> **Language**: make, python. Entry point: `r.null.all.py`.
> **Status**: local source; not necessarily published online.

Manages NULL values of raster maps in a mapset or their subset.

## Interface (from parser directives / C definitions)

Flags:

- `-f` Only do the work if the map is floating-point
- `-i` Only do the work if the map is integer
- `-n` Only do the work if the map doesn't have a NULL-value bitmap file
- `-c` Create NULL-value bitmap file validating all data cells
- `-r` Remove NULL-value bitmap file
- `-z` Re-create NULL-value bitmap file (to compress or uncompress)
- `-d` Map names to be checked or processed will be printed (does not take into account other flags)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| val[-val] | string | no | yes |  | List of cell values to be set to NULL |
| null | double | no | no |  | The value to replace the null value by |
| expression | string | no | yes |  | Map name search pattern (default: all) |
| exclude | string | no | yes |  | Map name exclusion pattern (default: none) |
| matching | string | no | no | all | Search pattern syntax |

## Source map

- `r.null.all.py`: `main@110`

## Documentation found in the project

<!-- source: r.null.all.html -->

## DESCRIPTION

*r.null.all* manages NULL (no-data) values in all raster maps in the current mapset. Selection can be modified using **pattern** and **exclude** options. The option **matching** specifies the type of search pattern use. Python users will find the extended regular expression syntax (marked as *extended*) as most familiar, while Bash users may want to use *wildcards* (glob patterns).

## EXAMPLES

All the following examples are using the **-d** flag to run in a *dry run* mode so that no maps are actually modified. Set all values 1 to NULL in all raster maps in the current mapset:

<div class="code">

    r.null.all setnull=1 -d

</div>

Change all NULL to zero in all raster maps in the current mapset which begin with letter t and their name contains at least one other character (using the extended regular expressions):

<div class="code">

    r.null.all null=0 pattern="^t.+" matching=extended -d

</div>

Set all values 0 to NULL in raster maps in the current mapset which do not end with the digit 1 (using the wildcards syntax):

<div class="code">

    r.null.all setnull=0 exclude="*1" matching=wildcards -d

</div>

Set all values 0 to NULL in raster maps in the current mapset which do not end with the digit 1 (using extended regular expressions):

<div class="code">

    r.null.all setnull=0 exclude=".*1" matching=extended -d

</div>

## SEE ALSO

*[r.null](https://grass.osgeo.org/grass-stable/manuals/r.null.html), [g.proj.all](g.proj.all.html), [g.copyall](g.copyall.html), [g.rename.many](g.rename.many.html)*

## AUTHOR

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

<!-- source: r.null.all.md -->

## DESCRIPTION

*r.null.all* manages NULL (no-data) values in all raster maps in the
current mapset. Selection can be modified using **pattern** and
**exclude** options. The option **matching** specifies the type of
search pattern use. Python users will find the extended regular
expression syntax (marked as *extended*) as most familiar, while Bash
users may want to use *wildcards* (glob patterns).

## EXAMPLES

All the following examples are using the **-d** flag to run in a *dry
run* mode so that no maps are actually modified. Set all values 1 to
NULL in all raster maps in the current mapset:

```sh
r.null.all setnull=1 -d
```

Change all NULL to zero in all raster maps in the current mapset which
begin with letter t and their name contains at least one other character
(using the extended regular expressions):

```sh
r.null.all null=0 pattern="^t.+" matching=extended -d
```

Set all values 0 to NULL in raster maps in the current mapset which do
not end with the digit 1 (using the wildcards syntax):

```sh
r.null.all setnull=0 exclude="*1" matching=wildcards -d
```

Set all values 0 to NULL in raster maps in the current mapset which do
not end with the digit 1 (using extended regular expressions):

```sh
r.null.all setnull=0 exclude=".*1" matching=extended -d
```

## SEE ALSO

*[r.null](https://grass.osgeo.org/grass-stable/manuals/r.null.html),
[g.proj.all](g.proj.all.md), [g.copyall](g.copyall.md),
[g.rename.many](g.rename.many.md)*

## AUTHOR

Vaclav Petras, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/)

