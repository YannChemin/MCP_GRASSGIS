# t.rast.resample

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/openeo-addons/t.rast.resample`
> **Language**: make, python. Entry point: `t.rast.resample.py`.
> **Status**: local source; not necessarily published online.

Applies a resampling method to each map in a space time raster dataset.

## Interface (from parser directives / C definitions)

Flags:

- `-n` Register Null maps

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| method | string | yes | no | nearest | Resample operation to be performed on the raster maps |
| basename | string | yes | no |  | A numerical suffix separated by an underscore will be attached to create a unique identifier |
| suffix | string | no | no | gran | Suffix to add at basename: set 'gran' for granularity, 'time' for the full time format, 'num' for numerical suffix with a specific number of digits (default %05) |
| nprocs | integer | no | no | 1 | Number of processes to run in parallel |

## Source map

- `t.rast.resample.py`: `main@93`

## Documentation found in the project

<!-- source: t.rast.resample.html -->

## DESCRIPTION

*t.rast.resample* applies [r.resamp.interp](r.resamp.interp.html) or [r.resamp.stats](r.resamp.stats.html) computations to the maps of a space time raster dataset (STRDS).

The user must provide an input and an output space time raster dataset and the basename of the resulting raster maps. The resulting STRDS will have the same temporal resolution as the input dataset. All maps will be processed using the current region settings.

The user can select a subset of the input space time raster dataset for processing using a SQL WHERE statement. The number of CPU's to be used for parallel processing can be specified with the *nprocs* option to speedup the computation on multi-core system.

## EXAMPLE

To resample the maps contained in a space time dataset run:

<div class="code">

    t.rast.resample input=tempmean_monthly output=tempmean_monthly_avg \
                     basename=tmean_avg method=average nprocs=4

    # show some info about the new space time dataset
    t.info tempmean_monthly_avg
     +-------------------- Space Time Raster Dataset -----------------------------+
     |                                                                            |
     +-------------------- Basic information -------------------------------------+
     | Id: ........................ tempmean_monthly_avg@climate_2000_2012
     | Name: ...................... tempmean_monthly_avg
     | Mapset: .................... climate_2000_2012
     | Creator: ................... lucadelu
     | Temporal type: ............. absolute
     | Creation time: ............. 2014-11-27 11:41:36.444579
     | Modification time:.......... 2014-11-27 11:41:39.978232
     | Semantic type:.............. mean
     +-------------------- Absolute time -----------------------------------------+
     | Start time:................. 2009-01-01 00:00:00
     | End time:................... 2013-01-01 00:00:00
     | Granularity:................ 1 month
     | Temporal type of maps:...... interval
     +-------------------- Spatial extent ----------------------------------------+
     | North:...................... 320000.0
     | South:...................... 10000.0
     | East:.. .................... 935000.0
     | West:....................... 120000.0
     | Top:........................ 0.0
     | Bottom:..................... 0.0
     +-------------------- Metadata information ----------------------------------+
     | Raster register table:...... raster_map_register_ea1c9a83524e41a784d72744b08c6107
     | North-South resolution min:. 500.0
     | North-South resolution max:. 500.0
     | East-west resolution min:... 500.0
     | East-west resolution max:... 500.0
     | Minimum value min:.......... -6.428905
     | Minimum value max:.......... 18.867296
     | Maximum value min:.......... 4.247691
     | Maximum value max:.......... 28.767953
     | Aggregation type:........... None
     | Number of registered maps:.. 48
     |
     | Title:
     | Monthly precipitation
     | Description:
     | Dataset with monthly precipitation
     | Command history:
     | # 2014-11-27 11:41:36
     | t.rast.resample input="tempmean_monthly"
     |     output="tempmean_monthly_avg" basename="tmean_smooth"
     |     method="average" nprocs="4"
     |
     +----------------------------------------------------------------------------+


    # now compare the values between the original and the averaged dataset

    t.rast.list input=tempmean_monthly_avg columns=name,start_time,min,max
    name|start_time|min|max
    tmean_smooth_1|2009-01-01 00:00:00|-3.361714|7.409861
    tmean_smooth_2|2009-02-01 00:00:00|-1.820261|7.986794
    tmean_smooth_3|2009-03-01 00:00:00|2.912971|11.799684
    ...
    tmean_smooth_46|2012-10-01 00:00:00|9.38767|18.709297
    tmean_smooth_47|2012-11-01 00:00:00|1.785653|10.911189
    tmean_smooth_48|2012-12-01 00:00:00|1.784212|11.983857

    t.rast.list input=tempmean_monthly columns=name,start_time,min,max
    name|start_time|min|max
    2009_01_tempmean|2009-01-01 00:00:00|-3.380823|7.426054
    2009_02_tempmean|2009-02-01 00:00:00|-1.820261|8.006386
    2009_03_tempmean|2009-03-01 00:00:00|2.656992|11.819274
    ...
    2012_10_tempmean|2012-10-01 00:00:00|9.070884|18.709297
    2012_11_tempmean|2012-11-01 00:00:00|1.785653|10.911189
    2012_12_tempmean|2012-12-01 00:00:00|1.761019|11.983857

</div>

## SEE ALSO

*[r.resamp.interp](r.resamp.interp.html), [r.resamp.stats](r.resamp.stats.html), [t.rast.aggregate.ds](t.rast.aggregate.ds.html), [t.rast.extract](t.rast.extract.html), [t.info](t.info.html), [g.region](g.region.html), [r.mask](r.mask.html)*

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

<!-- source: t.rast.resample.md -->

## DESCRIPTION

*t.rast.resample* applies [r.resamp.interp](r.resamp.interp.md) or
[r.resamp.stats](r.resamp.stats.md) computations to the maps of a space
time raster dataset (STRDS).

The user must provide an input and an output space time raster dataset
and the basename of the resulting raster maps. The resulting STRDS will
have the same temporal resolution as the input dataset. All maps will be
processed using the current region settings.

The user can select a subset of the input space time raster dataset for
processing using a SQL WHERE statement. The number of CPU's to be used
for parallel processing can be specified with the *nprocs* option to
speedup the computation on multi-core system.

## EXAMPLE

To resample the maps contained in a space time dataset run:

```sh
t.rast.resample input=tempmean_monthly output=tempmean_monthly_avg \
                 basename=tmean_avg method=average nprocs=4

# show some info about the new space time dataset
t.info tempmean_monthly_avg
 +-------------------- Space Time Raster Dataset -----------------------------+
 |                                                                            |
 +-------------------- Basic information -------------------------------------+
 | Id: ........................ tempmean_monthly_avg@climate_2000_2012
 | Name: ...................... tempmean_monthly_avg
 | Mapset: .................... climate_2000_2012
 | Creator: ................... lucadelu
 | Temporal type: ............. absolute
 | Creation time: ............. 2014-11-27 11:41:36.444579
 | Modification time:.......... 2014-11-27 11:41:39.978232
 | Semantic type:.............. mean
 +-------------------- Absolute time -----------------------------------------+
 | Start time:................. 2009-01-01 00:00:00
 | End time:................... 2013-01-01 00:00:00
 | Granularity:................ 1 month
 | Temporal type of maps:...... interval
 +-------------------- Spatial extent ----------------------------------------+
 | North:...................... 320000.0
 | South:...................... 10000.0
 | East:.. .................... 935000.0
 | West:....................... 120000.0
 | Top:........................ 0.0
 | Bottom:..................... 0.0
 +-------------------- Metadata information ----------------------------------+
 | Raster register table:...... raster_map_register_ea1c9a83524e41a784d72744b08c6107
 | North-South resolution min:. 500.0
 | North-South resolution max:. 500.0
 | East-west resolution min:... 500.0
 | East-west resolution max:... 500.0
 | Minimum value min:.......... -6.428905
 | Minimum value max:.......... 18.867296
 | Maximum value min:.......... 4.247691
 | Maximum value max:.......... 28.767953
 | Aggregation type:........... None
 | Number of registered maps:.. 48
 |
 | Title:
 | Monthly precipitation
 | Description:
 | Dataset with monthly precipitation
 | Command history:
 | # 2014-11-27 11:41:36
 | t.rast.resample input="tempmean_monthly"
 |     output="tempmean_monthly_avg" basename="tmean_smooth"
 |     method="average" nprocs="4"
 |
 +----------------------------------------------------------------------------+


# now compare the values between the original and the averaged dataset

t.rast.list input=tempmean_monthly_avg columns=name,start_time,min,max
name|start_time|min|max
tmean_smooth_1|2009-01-01 00:00:00|-3.361714|7.409861
tmean_smooth_2|2009-02-01 00:00:00|-1.820261|7.986794
tmean_smooth_3|2009-03-01 00:00:00|2.912971|11.799684
...
tmean_smooth_46|2012-10-01 00:00:00|9.38767|18.709297
tmean_smooth_47|2012-11-01 00:00:00|1.785653|10.911189
tmean_smooth_48|2012-12-01 00:00:00|1.784212|11.983857

t.rast.list input=tempmean_monthly columns=name,start_time,min,max
name|start_time|min|max
2009_01_tempmean|2009-01-01 00:00:00|-3.380823|7.426054
2009_02_tempmean|2009-02-01 00:00:00|-1.820261|8.006386
2009_03_tempmean|2009-03-01 00:00:00|2.656992|11.819274
...
2012_10_tempmean|2012-10-01 00:00:00|9.070884|18.709297
2012_11_tempmean|2012-11-01 00:00:00|1.785653|10.911189
2012_12_tempmean|2012-12-01 00:00:00|1.761019|11.983857
```

## SEE ALSO

*[r.resamp.interp](r.resamp.interp.md),
[r.resamp.stats](r.resamp.stats.md),
[t.rast.aggregate.ds](t.rast.aggregate.ds.md),
[t.rast.extract](t.rast.extract.md), [t.info](t.info.md),
[g.region](g.region.md), [r.mask](r.mask.md)*

## AUTHOR

Markus Metz, [mundialis](https://www.mundialis.de/), Germany

