# t.rast.mosaic

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/t.rast.mosaic`
> **Language**: make, python, shell. Entry point: `t.rast.mosaic.py`.
> **Status**: local source; not necessarily published online.

Removes clouds, try to fill raster gaps using r.series and r.series.lwr and aggregates temporally the maps of a space time raster dataset by a user defined granularity using t.rast.aggregate.

## Interface (from parser directives / C definitions)

Flags:

- `-q` Use the first quartile additional to the median by patching

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes | no |  | Name of the input space time raster dataset with e.g. Sentinel-2 scenes of one band |
| name | string | yes | no |  | Name of the output space time raster dataset |
| clouds | string | no | no |  | Name of the input space time raster dataset with clouds |
| cloudbuffer | double | no | no | 1.01 | Radius of cloud buffer in raster cells (it is every time negativ) |
| shadows | string | no | no |  | Name of the input space time raster dataset with shadows |
| shadowbuffer | double | no | no | 1.01 | Radius of shadow buffer in raster cells (it is every time negativ) |
| method | string | yes | no | median | Aggregate operation to be performed on the raster maps |
| granularity | string | yes | no | 1 months | Aggregation granularity, format absolute time "x years, x months, x weeks, x days, x hours, x minutes, x seconds" or an integer value for relative time |
| max | integer | no | no | 10000 | Number of the maximum value for raster maps |
| nprocs | integer | no | no | 1 | Number of parallel processes to run |

## Source map

- `t.rast.mosaic.py`: `cleanup@146`, `test_nprocs@176`, `main@186`

## Documentation found in the project

<!-- source: t.rast.mosaic.html -->

## DESCRIPTION

*t.rast.mosaic* is a GRASS GIS addon Python script to remove clouds and aims at filling raster gaps using *r.series* and *r.series.lwr* (local weighted regression) and aggregates temporally the maps of a space time raster dataset by a user defined granularity using *t.rast.aggregate*.

Various steps of *t.rast.mosaic* can be run in parallel with the **nprocs** option. With this option set to `> 1`, different time steps and scenes are executed in parallel where possible.

## EXAMPLE

<div class="code">

    t.rast.mosaic input=s2_B02_10m output=B02_mosaic clouds=s2clouds cloudbuffer=10 \
      granularity='1 months' method=median nprocs=4

</div>

## SEE ALSO

This module needs several [requirements](https://github.com/mundialis/t.rast.mosaic/blob/main/requirements.sh) to be installed.

*[r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html), [r.series.lwr](r.series.lwr.html) (addon), [r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html), [t.rast.aggregate](https://grass.osgeo.org/grass-stable/manuals/t.rast.aggregate.html), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## AUTHORS

Anika Weinmann and Markus Metz, [mundialis](https://www.mundialis.de/), Germany

<!-- source: t.rast.mosaic.md -->

## DESCRIPTION

*t.rast.mosaic* is a GRASS GIS addon Python script to remove clouds and
aims at filling raster gaps using *r.series* and *r.series.lwr* (local
weighted regression) and aggregates temporally the maps of a space time
raster dataset by a user defined granularity using *t.rast.aggregate*.

Various steps of *t.rast.mosaic* can be run in parallel with the
**nprocs** option. With this option set to `> 1`, different time steps
and scenes are executed in parallel where possible.

## EXAMPLE

```sh
t.rast.mosaic input=s2_B02_10m output=B02_mosaic clouds=s2clouds cloudbuffer=10 \
  granularity='1 months' method=median nprocs=4
```

## SEE ALSO

This module needs several
[requirements](https://github.com/mundialis/t.rast.mosaic/blob/main/requirements.sh)
to be installed.

*[r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html),
[r.series.lwr](r.series.lwr.md) (addon),
[r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html),
[t.rast.aggregate](https://grass.osgeo.org/grass-stable/manuals/t.rast.aggregate.html),
[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## AUTHORS

Anika Weinmann and Markus Metz, [mundialis](https://www.mundialis.de/),
Germany

