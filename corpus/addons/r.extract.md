# r.extract

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.extract`
> **Language**: make, python. Entry point: `r.extract.py`.
> **Status**: local source; not necessarily published online.

Extracts specified categories of an integer input map.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Clip to minimum extent
- `-s` Output reclassified map instead of true map

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| range | string | yes | no |  | Example: 1,3,7-9,13 |

## Source map

- `r.extract.py`: `cleanup@95`, `parse@100`, `reclass@120`, `main@126`

## Documentation found in the project

<!-- source: r.extract.html -->

## DESCRIPTION

This module extracts selected categories from an integer raster map into a new raster, similarly to *[v.extract](https://grass.osgeo.org/grass-stable/manuals/v.extract.html)* for vectors. The categories and color table are preserved.

The category values can be specified as:

- cat1,cat2,...
- cat1-cat3
- cat1-
- -cat1
- and their combination: -cat1,cat2,cat3-cat6

The extent of the new raster can be changed with flag **-c** to fit the extent of the extracted data. When using flag **-s** output raster is a reclassified input raster (see *[r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html)* for details).

## NOTES

This implementation supports only integer raster maps (type CELL).

## EXAMPLES

The following examples are using the full North Carolina sample dataset. We will extract certain zipcodes. First print zipcodes raster info:

<div class="code">

    g.region raster=zipcodes -p
    r.info zipcodes -rg

</div>

    ...
    rows=1350
    cols=1500
    min=27511
    max=27610
    ...

Now we extract 2 categories and automatically adjust the raster extent to fit the extracted data.

<div class="code">

    r.extract input=zipcodes output=selected_zipcodes cats=27605,27601 -c
    r.info selected_zipcodes -rg

</div>

    ...
    rows=404
    cols=377
    min=27601
    max=27605
    ...

## SEE ALSO

*[r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html)* (used in this implementation)  
*[v.extract](https://grass.osgeo.org/grass-stable/manuals/v.extract.html)* (for extracting vector data)

## AUTHOR

Anna Petrasova, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

<!-- source: r.extract.md -->

## DESCRIPTION

This module extracts selected categories from an integer raster map into
a new raster, similarly to
*[v.extract](https://grass.osgeo.org/grass-stable/manuals/v.extract.html)*
for vectors. The categories and color table are preserved.

The category values can be specified as:

- cat1,cat2,...
- cat1-cat3
- cat1-
- \-cat1
- and their combination: -cat1,cat2,cat3-cat6

The extent of the new raster can be changed with flag **-c** to fit the
extent of the extracted data. When using flag **-s** output raster is a
reclassified input raster (see
*[r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html)*
for details).

## NOTES

This implementation supports only integer raster maps (type CELL).

## EXAMPLES

The following examples are using the full North Carolina sample dataset.
We will extract certain zipcodes. First print zipcodes raster info:

```sh
g.region raster=zipcodes -p
r.info zipcodes -rg
```

```text
...
rows=1350
cols=1500
min=27511
max=27610
...
```

Now we extract 2 categories and automatically adjust the raster extent
to fit the extracted data.

```sh
r.extract input=zipcodes output=selected_zipcodes cats=27605,27601 -c
r.info selected_zipcodes -rg
```

```text
...
rows=404
cols=377
min=27601
max=27605
...
```

## SEE ALSO

*[r.reclass](https://grass.osgeo.org/grass-stable/manuals/r.reclass.html)*
(used in this implementation)  
*[v.extract](https://grass.osgeo.org/grass-stable/manuals/v.extract.html)*
(for extracting vector data)

## AUTHOR

Anna Petrasova, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/)

