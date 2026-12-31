# v.to.rast.multi

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.to.rast.multi`
> **Language**: make, python. Entry point: `v.to.rast.multi.py`.
> **Status**: local source; not necessarily published online.

Create raster maps for multiple numeric attribute columns of a vector map

## Interface (from parser directives / C definitions)

Flags:

- `-d` All cells touched by the line will be set, not only those on the render path

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes | no |  | Or data source for direct OGR access |
| layer | string | no | no | 1 | Vector features can have category values in different layers. This number determines which layer to use. When used with direct OGR access this is the layer name. |
| type | string | no | yes | point,line,area | Input feature type |
| range | string | no | no |  | Example: 1,3,7-9,13 |
| sql_query | string | no | no |  | Example: income < 1000 and population >= 10000 |
| prefix | string | yes | no |  | Prefix for output raster maps |
| name | string | yes | no | cat | Name of the key column (default: cat, data type must be integer) |
| names | string | yes | yes |  | Names of columns for 'attr' parameter (data type must be numeric) |
| names | string | no | yes |  | Names of columns used as raster category labels |
| memory in MB | integer | no | no | 300 | Cache size for raster rows |
| number of digits | integer | no | yes |  | Number of significant digits per attribute column (for columns with floating point data) |
| Separator |  |  |  | pipe | Separator used for parsing attribute table (it should not occur in any selected column) |

## Source map

- `v.to.rast.multi.py`: `check_columns@171`, `main@218`

## Documentation found in the project

<!-- source: v.to.rast.multi.html -->

## DESCRIPTION

*v.to.rast.multi* creates a raster map for each selected numeric column of the attribute table of a vector map. The purpose is to provide a simple and efficient way to rasterize different attributes of vector maps with multiple numeric value columns.

It is a simple wrapper around *v.to.rast* and most of the options from that module are available. *v.to.rast.multi* works as follows: First, (only) the key column is rasterized with *v.to.rast*. Then reclassification rules are generated for all selected attribute columns and the **key_column** and reclass maps are created with *r.reclass*.

Because *r.relass* only handles integer data and rounds data with floating point precision, the number of significant digits to preserve during reclassification can be defined with the **ndigits** option. Also text labels can be provided in the **label_columns** option.

If the **label_columns** or **ndigits** are given, the number and order of provided values has to correspond to the number and order of the selected **attribute_columns**.

## EXAMPLE

This example is based on the North Carolina sample location (nc_spm_08_grass7) which can be downloaded from the [GRASS GIS website](https://grass.osgeo.org/download/data/).

<div class="code">

    # Create raster maps for RINGS_OK amd TRACT attribute of the census_wake2000 map
    # Note: RINGS_OK is of type integer, so 0 digits need to be preserved
    v.to.rast.multi --o --v input=census_wake2000 type=area \
    output=vrastmulti attribute_columns="RINGS_OK,TRACT" \
    label_columns="ID,TRACTID" memory=3000 ndigits="0,4" separator=","

</div>

## SEE ALSO

*[v.to.rast](https://grass.osgeo.org/grass-stable/manuals/v.to.rast.html), [r.reclass](https://grass.osgeo.org/grass-stable/manuals/v.what.strds.html)*

## AUTHOR

Stefan Blumentrath, Norwegian Institute for Nature Research (NINA)

<!-- source: v.to.rast.multi.md -->

## DESCRIPTION

*v.to.rast.multi* creates a raster map for each selected numeric column
of the attribute table of a vector map. The purpose is to provide a
simple and efficient way to rasterize different attributes of vector
maps with multiple numeric value columns.

It is a simple wrapper around *v.to.rast* and most of the options from
that module are available. *v.to.rast.multi* works as follows: First,
(only) the key column is rasterized with *v.to.rast*. Then
reclassification rules are generated for all selected attribute columns
and the **key\_column** and reclass maps are created with *r.reclass*.

Because *r.relass* only handles integer data and rounds data with
floating point precision, the number of significant digits to preserve
during reclassification can be defined with the **ndigits** option. Also
text labels can be provided in the **label\_columns** option.

If the **label\_columns** or **ndigits** are given, the number and order
of provided values has to correspond to the number and order of the
selected **attribute\_columns**.

## EXAMPLE

This example is based on the North Carolina sample location
(nc\_spm\_08\_grass7) which can be downloaded from the [GRASS GIS
website](https://grass.osgeo.org/download/data/).

```sh
# Create raster maps for RINGS_OK amd TRACT attribute of the census_wake2000 map
# Note: RINGS_OK is of type integer, so 0 digits need to be preserved
v.to.rast.multi --o --v input=census_wake2000 type=area \
output=vrastmulti attribute_columns="RINGS_OK,TRACT" \
label_columns="ID,TRACTID" memory=3000 ndigits="0,4" separator=","
```

## SEE ALSO

*[v.to.rast](https://grass.osgeo.org/grass-stable/manuals/v.to.rast.html),
[r.reclass](https://grass.osgeo.org/grass-stable/manuals/v.what.strds.html)*

## AUTHOR

Stefan Blumentrath, Norwegian Institute for Nature Research (NINA)

