# v.strds.stats

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.strds.stats`
> **Language**: make, python. Entry point: `v.strds.stats.py`.
> **Status**: local source; not necessarily published online.

Calculates univariate statistics from given space-time raster datasets based on a vector map

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| strds |  |  |  |  |  |
| t_where |  |  |  |  |  |
| method | string | no | yes | number,minimum,maximum,range,average,stddev,variance,coeff_var,sum,first_quartile,median,third_quartile,percentile | The methods to use |
| percentile | integer | no |  | 90 | Percentile to calculate |

## Source map

- `v.strds.stats.py`: `main@104`

## Documentation found in the project

<!-- source: v.strds.stats.html -->

## DESCRIPTION

*v.strds.stats* calculates univariate statistics from given space-time raster datasets (STRDS) based on a vector map and uploads statistics to new attribute columns.

## NOTES

## EXAMPLES

<div class="code">

    v.strds.stats input=myvector strds=mystrds output=newvector

</div>

## SEE ALSO

*[v.what.rast](https://grass.osgeo.org/grass-stable/manuals/v.what.rast.html), [t.vect.observe.strds](https://grass.osgeo.org/grass-stable/manuals/t.vect.observe.strds.html)*

## AUTHOR

Luca Delucchi, Fondazione Edmund Mach

<!-- source: v.strds.stats.md -->

## DESCRIPTION

*v.strds.stats* calculates univariate statistics from given space-time
raster datasets (STRDS) based on a vector map and uploads statistics to
new attribute columns.

## NOTES

## EXAMPLES

```sh
v.strds.stats input=myvector strds=mystrds output=newvector
```

## SEE ALSO

*[v.what.rast](https://grass.osgeo.org/grass-stable/manuals/v.what.rast.html),
[t.vect.observe.strds](https://grass.osgeo.org/grass-stable/manuals/t.vect.observe.strds.html)*

## AUTHOR

Luca Delucchi, Fondazione Edmund Mach

