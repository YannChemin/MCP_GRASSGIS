# v.rast.bufferstats

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.rast.bufferstats`
> **Language**: make, python. Entry point: `v.rast.bufferstats.py`.
> **Status**: local source; not necessarily published online.

(no description found in sources)

**Label**: Calculates statistics of raster map(s) for buffers around vector geometries.

## Interface (from parser directives / C definitions)

Flags:

- `-t` Tabulate area within buffers for categories in raster map(s)
- `-p` Used with -t flag will return percentage of area for categories
- `-u` Update columns if they already exist
- `-r` Remove columns without data
- `-l` Use labels for column names if possible

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| raster |  | yes | yes |  | Raster map(s) to calculate statistics from |
| buffers | integer | yes | yes |  | Buffer distance(s) in map units |
| type | string | yes | yes | points,lines,areas | Vector type to work on |
| column_prefix | string | yes | yes |  | Column prefix for new attribute columns |
| methods | string | no | yes | number,number_null,minimum,maximum,range,sum,average,average_abs,stddev,variance,coeff_var,first_quartile,median,third_quartile | The methods to use |
| percentile | integer | no |  |  | Percentile to calculate |

## Source map

- `v.rast.bufferstats.py`: `cleanup@168`, `unset_mask@190`, `reset_mask@196`, `align_current@202`, `random_name@232`, `is_number@257`, `raster_type@265`, `main@319`

## Documentation found in the project

<!-- source: v.rast.bufferstats.html -->

## DESCRIPTION:

The purpose of the *v.rast.bufferstats* module is to provide local environmental context to a series of input geometries. It computes statistics from multiple input raster maps within multiple buffers around selected geometries in the input vector map.

Available statistics are either

1.  statistics provided by *r.univar* or
2.  if the *t-flag* is checked - area of, number of and/or the most frequent (mode) raster categories within the buffers using *r.stats*.

If the *output* option is specified, results are written to a text file or stdout instead of the attribute table of the input map. The output file is produced with the following column order:  
cat \| prefix \| buffer\| statistic/measure \| value  
separated by the user defined separator (default is \|).

## NOTE

The module temporarily modifies the computational region. The region is set to the extent of the respective buffers, while the alignment of the current region is kept.

## EXAMPLES

<div class="code">

    # Preparations
    g.region -p raster=elevation,geology_30m
    v.clip -r input=bridges output=bridges_wake

    # Tabulate area of land cover map
    g.region -p raster=elevation,geology_30m align=geology_30m
    v.rast.bufferstats -t input=bridges_wake raster=geology_30m buffers=100,250,500 column_prefix=geology

    # Compute terrain statistics and update vector attribute table
    g.region -p raster=elevation,geology_30m align=elevation
    r.slope.aspect elevation=elevation slope=slope aspect=aspect
    v.rast.bufferstats input=bridges_wake raster=altitude,slope,aspect buffers=100,250,500 column_prefix=altitude,slope,aspect methods=minimum,maximum,average,stddev percentile=5,95

</div>

## KNOWN ISSUES

In order to avoid topological issues with overlapping buffers, the module loops over the input geometries. However, this comes at costs with regards to performance. For a larger number of geometries in the vector map, it can be therefore more appropriate to compute neighborhood statistics with *r.neighbors* and to extract (*v.what.rast*, *r.what*) or aggregate (*v.rast.stats*) from those maps with neighborhood statistics.

The module is affected by the following underlying library issue: Currently, the module uses GRASS native buffering through pygrass which should be replaced by buffering using GEOS: https://trac.osgeo.org/grass/ticket/3628

## SEE ALSO

*[r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html) [r.stats](https://grass.osgeo.org/grass-stable/manuals/r.stats.html) [v.rast.stats](https://grass.osgeo.org/grass-stable/manuals/v.rast.stats.html)*

## AUTHOR

Stefan Blumentrath, Norwegian Institute for Nature Research, Oslo, Norway

<!-- source: v.rast.bufferstats.md -->

## DESCRIPTION

The purpose of the *v.rast.bufferstats* module is to provide local
environmental context to a series of input geometries. It computes
statistics from multiple input raster maps within multiple buffers
around selected geometries in the input vector map.

Available statistics are either

1. statistics provided by *r.univar* or
2. if the *t-flag* is checked - area of, number of and/or the most
    frequent (mode) raster categories within the buffers using
    *r.stats*.

If the *output* option is specified, results are written to a text file
or stdout instead of the attribute table of the input map. The output
file is produced with the following column order:  
cat | prefix | buffer| statistic/measure | value  
separated by the user defined separator (default is |).

## NOTE

The module temporarily modifies the computational region. The region is
set to the extent of the respective buffers, while the alignment of the
current region is kept.

## EXAMPLES

```sh
# Preparations
g.region -p raster=elevation,geology_30m
v.clip -r input=bridges output=bridges_wake

# Tabulate area of land cover map
g.region -p raster=elevation,geology_30m align=geology_30m
v.rast.bufferstats -t input=bridges_wake raster=geology_30m buffers=100,250,500 column_prefix=geology

# Compute terrain statistics and update vector attribute table
g.region -p raster=elevation,geology_30m align=elevation
r.slope.aspect elevation=elevation slope=slope aspect=aspect
v.rast.bufferstats input=bridges_wake raster=altitude,slope,aspect buffers=100,250,500 column_prefix=altitude,slope,aspect methods=minimum,maximum,average,stddev percentile=5,95

```

## KNOWN ISSUES

In order to avoid topological issues with overlapping buffers, the
module loops over the input geometries. However, this comes at costs
with regards to performance. For a larger number of geometries in the
vector map, it can be therefore more appropriate to compute neighborhood
statistics with *r.neighbors* and to extract (*v.what.rast*, *r.what*)
or aggregate (*v.rast.stats*) from those maps with neighborhood
statistics.

The module is affected by the following underlying library issue:
Currently, the module uses GRASS native buffering through pygrass which
should be replaced by buffering using GEOS:
<https://trac.osgeo.org/grass/ticket/3628>

## SEE ALSO

*[r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html)
[r.stats](https://grass.osgeo.org/grass-stable/manuals/r.stats.html)
[v.rast.stats](https://grass.osgeo.org/grass-stable/manuals/v.rast.stats.html)*

## AUTHOR

Stefan Blumentrath, Norwegian Institute for Nature Research, Oslo,
Norway

