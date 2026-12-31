# t.rast.what.aggr

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/temporal/t.rast.what.aggr`
> **Language**: make, python. Entry point: `t.rast.what.aggr.py`.
> **Status**: local source; not necessarily published online.

Sample a space time raster dataset at specific vector point map returning aggregate values and write the output to stdout or to attribute table

## Interface (from parser directives / C definitions)

Flags:

- `-u` Instead of creating a new vector map update the attribute table with value(s)
- `-a` Usually t.rast.what.aggr aggregate values before the selected dates, using a flag it will query values after the selected dates
- `-c` Create new columns for the selected methods, it combine STRDS and method names

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| strds |  |  |  |  |  |
| date_column |  | no |  |  | Name of the column containing starting dates for aggregates |
| date | string | no | no |  | The starting date for aggregation |
| final_date | string | no | no |  | The end date for aggregation, requires date option |
| final_date_column |  |  |  |  | Column with ending date for aggregation, requires date_columns option |
| granularity | string | no | no |  | Aggregation granularity, format absolute time "x years, x months, x weeks, x days, x hours, x minutes, x seconds" or an integer value for relative time |
| method | string | yes | yes | average | Aggregate operation to be performed on the raster maps |
| nprocs | integer | no | no | 1 | Number of processes to run in parallel |
| date_format | string | no |  | %Y-%m-%d | Tha date format |

## Source map

- `t.rast.what.aggr.py`: `return_value@156`, `main@190`

## Documentation found in the project

<!-- source: t.rast.what.aggr.html -->

## DESCRIPTION

*t.rast.what.aggr* samples a space time raster dataset at points from a vector map and returns aggregated values either printing them to stdout or updating the attribute table. A single date for the aggregation can be provided with the option *date* or alteratively, different dates for each point in the vector map can be passed through the option *date_column*. Either *date* or *date_column* must be provided. The aggregation is done by default backwards in time starting from the date provided and with the *granularity* set. Alternatively, the data can be aggregated forward in time by using the *a* flag. By default, the output is printed to stdout. To write the output into the attribute table of the vector map, *u* flag must be set and the target column should be created beforehand (See [v.db.addcolumn](https://grass.osgeo.org/grass-stable/manuals/v.db.addcolumn.html)). Alternatively, *c* flag creates the columns using the name of the space time raster dataset (strds) and the method(s) as column name(s).

## NOTES

For *method=mode* the module requires [scipy](https://www.scipy.org/scipylib/index.html) library to be installed.

## EXAMPLES

Average NDVI for the previous 2 months starting from 2015-05-01 (i.e.: date="2015-05-01") for all points in the vector map.

<div class="code">

    t.rast.what.aggr input=GR_GSOM_stations strds=ndvi_16_5600m \
     date=2015-05-01 granularity="2 months"

    1|2015-05-01|4480.0
    2|2015-05-01|5852.66666667
    3|2015-05-01|5683.33333333
    4|2015-05-01|4985.0

</div>

Average, minimum and maximum NDVI for the previous 2 months starting from 2015-05-01 (i.e.: date="2015-05-01") for all points in the vector map.

<div class="code">

    t.rast.what.aggr input=GR_GSOM_stations strds=ndvi_16_5600m \
     date=2015-05-01 granularity="2 months" method=average,minimum,maximum

    1|2015-05-01|4480.0|4371.0|4545.0
    2|2015-05-01|5852.66666667|5618.0|6249.0
    3|2015-05-01|5683.33333333|5530.0|5955.0
    4|2015-05-01|4985.0|4820.0|5169.0

</div>

Average NDVI for the previous 2 months, starting from different dates for each point in the vector map (i.e.: providing date_column).

<div class="code">

    t.rast.what.aggr input=GR_GSOM_stations strds=ndvi_16_5600m \
     granularity="2 months" date_column=fechas

    1|2015-01-01|*
    2|2015-02-01|5254.0
    3|2015-03-01|6023.66666667
    4|2015-04-01|4399.66666667

</div>

Minimum and maximum NDVI for the previous 2 months, starting from different dates for each point in the vector map (i.e.: providing date_column).

<div class="code">

    t.rast.what.aggr input=GR_GSOM_stations strds=ndvi_16_5600m \
     date_column=fechas granularity="2 months" \
     method=minimum,maximum

    1|2015-01-01|*|*
    2|2015-02-01|5254.0|5254.0
    3|2015-03-01|5944.0|6119.0
    4|2015-04-01|3786.0|4820.0

</div>

Minimum and maximum NDVI for the 2 months after (i.e.: set -a flag) the date provided in *date_column*. Note that in this example the first point gets populated.

<div class="code">

    t.rast.what.aggr -a input=GR_GSOM_stations date_column=fechas \
     granularity="2 months" strds=ndvi_16_5600m method=minimum,maximum

    1|2015-01-01|3497.0|4280.0
    2|2015-02-01|4801.0|6249.0
    3|2015-03-01|5530.0|5955.0
    4|2015-04-01|5169.0|6390.0

</div>

Minimum and maximum NDVI for the previous 2 months, starting from different dates for each point in the vector map (i.e.: providing date_column) and write the output into the vector atrribute's table.

<div class="code">

    # create columns
    v.db.addcolumn map=GR_GSOM_stations column="ndvi_min double precision"
    v.db.addcolumn map=GR_GSOM_stations column="ndvi_max double precision"

    # write the aggregated values to the attribute table
    t.rast.what.aggr -u input=GR_GSOM_stations strds=ndvi_16_5600m \
     date_column=fechas granularity="2 months" columns=ndvi_min,ndvi_max \
     method=minimum,maximum

    # check the result
    v.db.select map=GR_GSOM_stations

    cat|station|name|long|lat|fechas|ndvi_min|ndvi_max
    1|GRE00105244|LAMIA|22.4|38.9|2015-01-01||
    2|GRE00105246|TANAGRA|23.53|38.32|2015-02-01|5254|5254
    3|GRE00105240|CHIOS|26.13|38.33|2015-03-01|5944|6119
    4|GRE00105242|FLORINA|21.4|40.78|2015-04-01|3786|4820

</div>

Automatically create the columns and populate them with the aggregated values.

<div class="code">

    t.rast.what.aggr -u -c input=GR_GSOM_stations date_column=fechas \
     granularity="2 months" strds=ndvi_16_5600m method=minimum,maximum

    v.db.select map=GR_GSOM_stations
    cat|station|name|long|lat|fechas|ndvi_mean|ndvi_max|ndvi_16_5600m_minimum|ndvi_16_5600m_maximum
    1|GRE00105244|LAMIA|22.4|38.9|2015-01-01||||
    2|GRE00105246|TANAGRA|23.53|38.32|2015-02-01|5254|5254|5254|5254
    3|GRE00105240|CHIOS|26.13|38.33|2015-03-01|5944|6119|5944|6119
    4|GRE00105242|FLORINA|21.4|40.78|2015-04-01|3786|4820|3786|4820

</div>

## SEE ALSO

*[r.what](https://grass.osgeo.org/grass-stable/manuals/r.what.html), [t.rast.what](https://grass.osgeo.org/grass-stable/manuals/t.rast.what.html), [t.rast.aggregate](https://grass.osgeo.org/grass-stable/manuals/t.rast.aggregate.html)*

[GRASS GIS Wiki: temporal data processing](https://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHORS

Luca Delucchi  
Documentation by Veronica Andreo

<!-- source: t.rast.what.aggr.md -->

## DESCRIPTION

*t.rast.what.aggr* samples a space time raster dataset at points from a
vector map and returns aggregated values either printing them to stdout
or updating the attribute table. A single date for the aggregation can
be provided with the option *date* or alteratively, different dates for
each point in the vector map can be passed through the option
*date\_column*. Either *date* or *date\_column* must be provided. The
aggregation is done by default backwards in time starting from the date
provided and with the *granularity* set. Alternatively, the data can be
aggregated forward in time by using the *a* flag. By default, the output
is printed to stdout. To write the output into the attribute table of
the vector map, *u* flag must be set and the target column should be
created beforehand (See
[v.db.addcolumn](https://grass.osgeo.org/grass-stable/manuals/v.db.addcolumn.html)).
Alternatively, *c* flag creates the columns using the name of the space
time raster dataset (strds) and the method(s) as column name(s).

## NOTES

For *method=mode* the module requires
[scipy](https://www.scipy.org/scipylib/index.html) library to be
installed.

## EXAMPLES

Average NDVI for the previous 2 months starting from 2015-05-01 (i.e.:
date="2015-05-01") for all points in the vector map.

```sh
t.rast.what.aggr input=GR_GSOM_stations strds=ndvi_16_5600m \
 date=2015-05-01 granularity="2 months"

1|2015-05-01|4480.0
2|2015-05-01|5852.66666667
3|2015-05-01|5683.33333333
4|2015-05-01|4985.0
```

Average, minimum and maximum NDVI for the previous 2 months starting
from 2015-05-01 (i.e.: date="2015-05-01") for all points in the vector
map.

```sh
t.rast.what.aggr input=GR_GSOM_stations strds=ndvi_16_5600m \
 date=2015-05-01 granularity="2 months" method=average,minimum,maximum

1|2015-05-01|4480.0|4371.0|4545.0
2|2015-05-01|5852.66666667|5618.0|6249.0
3|2015-05-01|5683.33333333|5530.0|5955.0
4|2015-05-01|4985.0|4820.0|5169.0
```

Average NDVI for the previous 2 months, starting from different dates
for each point in the vector map (i.e.: providing date\_column).

```sh
t.rast.what.aggr input=GR_GSOM_stations strds=ndvi_16_5600m \
 granularity="2 months" date_column=fechas

1|2015-01-01|*
2|2015-02-01|5254.0
3|2015-03-01|6023.66666667
4|2015-04-01|4399.66666667
```

Minimum and maximum NDVI for the previous 2 months, starting from
different dates for each point in the vector map (i.e.: providing
date\_column).

```sh
t.rast.what.aggr input=GR_GSOM_stations strds=ndvi_16_5600m \
 date_column=fechas granularity="2 months" \
 method=minimum,maximum

1|2015-01-01|*|*
2|2015-02-01|5254.0|5254.0
3|2015-03-01|5944.0|6119.0
4|2015-04-01|3786.0|4820.0
```

Minimum and maximum NDVI for the 2 months after (i.e.: set -a flag) the
date provided in *date\_column*. Note that in this example the first
point gets populated.

```sh
t.rast.what.aggr -a input=GR_GSOM_stations date_column=fechas \
 granularity="2 months" strds=ndvi_16_5600m method=minimum,maximum

1|2015-01-01|3497.0|4280.0
2|2015-02-01|4801.0|6249.0
3|2015-03-01|5530.0|5955.0
4|2015-04-01|5169.0|6390.0
```

Minimum and maximum NDVI for the previous 2 months, starting from
different dates for each point in the vector map (i.e.: providing
date\_column) and write the output into the vector atrribute's table.

```sh
# create columns
v.db.addcolumn map=GR_GSOM_stations column="ndvi_min double precision"
v.db.addcolumn map=GR_GSOM_stations column="ndvi_max double precision"

# write the aggregated values to the attribute table
t.rast.what.aggr -u input=GR_GSOM_stations strds=ndvi_16_5600m \
 date_column=fechas granularity="2 months" columns=ndvi_min,ndvi_max \
 method=minimum,maximum

# check the result
v.db.select map=GR_GSOM_stations

cat|station|name|long|lat|fechas|ndvi_min|ndvi_max
1|GRE00105244|LAMIA|22.4|38.9|2015-01-01||
2|GRE00105246|TANAGRA|23.53|38.32|2015-02-01|5254|5254
3|GRE00105240|CHIOS|26.13|38.33|2015-03-01|5944|6119
4|GRE00105242|FLORINA|21.4|40.78|2015-04-01|3786|4820
```

Automatically create the columns and populate them with the aggregated
values.

```sh
t.rast.what.aggr -u -c input=GR_GSOM_stations date_column=fechas \
 granularity="2 months" strds=ndvi_16_5600m method=minimum,maximum

v.db.select map=GR_GSOM_stations
cat|station|name|long|lat|fechas|ndvi_mean|ndvi_max|ndvi_16_5600m_minimum|ndvi_16_5600m_maximum
1|GRE00105244|LAMIA|22.4|38.9|2015-01-01||||
2|GRE00105246|TANAGRA|23.53|38.32|2015-02-01|5254|5254|5254|5254
3|GRE00105240|CHIOS|26.13|38.33|2015-03-01|5944|6119|5944|6119
4|GRE00105242|FLORINA|21.4|40.78|2015-04-01|3786|4820|3786|4820
```

## SEE ALSO

*[r.what](https://grass.osgeo.org/grass-stable/manuals/r.what.html),
[t.rast.what](https://grass.osgeo.org/grass-stable/manuals/t.rast.what.html),
[t.rast.aggregate](https://grass.osgeo.org/grass-stable/manuals/t.rast.aggregate.html)*

[GRASS GIS Wiki: temporal data
processing](https://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## AUTHORS

Luca Delucchi  
Documentation by Veronica Andreo

