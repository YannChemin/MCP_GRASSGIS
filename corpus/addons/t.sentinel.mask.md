# t.sentinel.mask

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/t.sentinel/t.sentinel.mask`
> **Language**: make, python. Entry point: `t.sentinel.mask.py`.
> **Status**: local source; not necessarily published online.

Creates a space time raster data set of cloud masks and shadow masks by running i.sentinel.mask parallelized.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes | no |  | STRDS with Sentinel-2 scenes (with bands B02,B03,B04,B08,B8A,B11,B12) |
| threshold | double | no | no | 0 | Minimum ESA cloud percentage to trigger cloud and shadow detection. |
| output_clouds | string | yes | no |  | STRDS with cloud masks of Sentinel-2 scenes |
| min_size_clouds | double | no | no |  | Value option that sets the minimal area size limit (in hectares) of the clouds |
| output_shadows | string | no | no |  | STRDS with shodow masks of Sentinel-2 scenes |
| min_size_shadows | double | no | no |  | Value option that sets the minimal area size limit (in hectares) of the cloud shadows |
| name | string | no | no | default | Default is LOCATION/MAPSET/cell_misc/ |
| nprocs | integer | no | no | 1 | Number of parallel processes to use |

## Source map

- `t.sentinel.mask.py`: `cleanup@122`, `test_nprocs@137`, `main@149`

## Documentation found in the project

<!-- source: t.sentinel.mask.html -->

## DESCRIPTION

*t.sentinel.mask* is a GRASS GIS addon Python script to create a space time raster data set of cloud masks and shadow masks by running *i.sentinel.mask* parallelized.

## EXAMPLE

<div class="code">

    t.sentinel.clouds input=s2 output=s2clouds nprocs=12

</div>

## SEE ALSO

*[i.sentinel.mask](i.sentinel.mask.html), [t.create](t.create.html), [t.register](t.register.html)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

<!-- source: t.sentinel.mask.md -->

## DESCRIPTION

*t.sentinel.mask* is a GRASS GIS addon Python script to create a space
time raster data set of cloud masks and shadow masks by running
*i.sentinel.mask* parallelized.

## EXAMPLE

```sh
t.sentinel.clouds input=s2 output=s2clouds nprocs=12
```

## SEE ALSO

*[i.sentinel.mask](i.sentinel.mask.md), [t.create](t.create.md),
[t.register](t.register.md)*

## AUTHOR

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

