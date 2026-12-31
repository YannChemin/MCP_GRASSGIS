# hd.hive.json.table

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/hadoop/hd/hd.hive.json.table`
> **Language**: make, python. Entry point: `hd.hive.json.table.py`.
> **Status**: local source; not necessarily published online.

Creating Hive spatial tables for storing Json map

## Interface (from parser directives / C definitions)

Flags:

- `-o` Possible if filepath for loading data is delcared. True-overwrite all data in table.
- `-d` Firstly drop table if exists
- `-e` The EXTERNAL keyword lets you create a table and provide a LOCATION so that Hive does not use a default location for this table. This comes in handy if you already have data generated. When dropping an EXTERNAL table, data in the table is NOT deleted from the file system.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| driver | string | yes |  | hiveserver2 | Type of database driver |
| table | string | yes |  |  | name of table |
| columns | string |  |  |  |  |
| stored | string | no |  |  | output |
| serde | string | yes |  | org.openx.data.jsonserde.JsonSerDe | java class for serialization of json |
| outformat | string |  |  |  | java class for handling output format |
| jsonpath | string |  |  |  | hdfs path specifying input data |

## Source map

- `hd.hive.json.table.py`: `main@91`

## Documentation found in the project

<!-- source: hd.hive.json.table.html -->

## DESCRIPTION

*hd.hive.json.table* helps to create Hive table for storing data in GeoJSON format

## NOTES

Spatial Framework from ESRI supports reading from several file format. The Framework allows creating geometric data type from WKB, JSON and GeoJSON. Table can be created from hiveserver2 command line or with using module *hd.hive.json.table*. Defining feature of table is provided using parameters and flags of module. It helps to user make table with GeoJSON table without advanced knowledge of Hive syntax.

## EXAMPLES

Creating table for storing coordinates.

<div class="code">

    hd.hive.csv.table driver=hiveserver2 table=csv attributes="x int,y int, Z int}" stored=textfile -e -d

</div>

## SEE ALSO

*[hd.hdfs.in.fs](hd.hdfs.in.fs.html), [hd.hdfs.in.vector](hd.hdfs.in.vector.html), [hd.hdfs.out.vector](hd.hdfs.out.vector.html), [hd.hdfs.info](hd.hdfs.info.html), [hd.hive.execute](hd.hive.execute.html), [hd.hive.csv.table](hd.hive.csv.table.html), [hd.hive.select](hd.hive.select.html), [hd.hive.info](hd.hive.info.html), [hd.hive.json.table](hd.hive.json.table.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/).

## AUTHOR

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during master thesis project 2016 (mentor: Martin Landa)

<!-- source: hd.hive.json.table.md -->

## DESCRIPTION

*hd.hive.json.table* helps to create Hive table for storing data in
GeoJSON format

## NOTES

Spatial Framework from ESRI supports reading from several file format.
The Framework allows creating geometric data type from WKB, JSON and
GeoJSON. Table can be created from hiveserver2 command line or with
using module *hd.hive.json.table*. Defining feature of table is provided
using parameters and flags of module. It helps to user make table with
GeoJSON table without advanced knowledge of Hive syntax.

## EXAMPLES

Creating table for storing coordinates.

```sh
hd.hive.csv.table driver=hiveserver2 table=csv attributes="x int,y int, Z int}" stored=textfile -e -d
```

## SEE ALSO

*[hd.hdfs.in.fs](hd.hdfs.in.fs.md),
[hd.hdfs.in.vector](hd.hdfs.in.vector.md),
[hd.hdfs.out.vector](hd.hdfs.out.vector.md),
[hd.hdfs.info](hd.hdfs.info.md), [hd.hive.execute](hd.hive.execute.md),
[hd.hive.csv.table](hd.hive.csv.table.md),
[hd.hive.select](hd.hive.select.md), [hd.hive.info](hd.hive.info.md),
[hd.hive.json.table](hd.hive.json.table.md)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/).

## AUTHOR

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the
Czech Technical University in Prague, developed during master thesis
project 2016 (mentor: Martin Landa)

