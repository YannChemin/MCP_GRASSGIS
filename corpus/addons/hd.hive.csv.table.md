# hd.hive.csv.table

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/hadoop/hd/hd.hive.csv.table`
> **Language**: make, python. Entry point: `hd.hive.csv.table.py`.
> **Status**: local source; not necessarily published online.

Hive table creator

## Interface (from parser directives / C definitions)

Flags:

- `-o` Optional if csvpath for loading data is delcared. overwrite all data in table.
- `-d` Firstly drop table if exists
- `-e` the EXTERNAL keyword lets you create a table and provide a LOCATION so that Hive does not use a default location for this table. This comes in handy if you already have data generated. When dropping an EXTERNAL table, data in the table is NOT deleted from the file system.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| driver | string | yes |  | hiveserver2 | Type of database driver |
| table | string | yes |  |  | name of table |
| columns | string | yes |  |  | python dictionary {attribute:datatype} |
| stored | string | no |  | textfile | output |
| outputformat | string | no |  |  | output |
| csvpath | string | no |  |  | hdfs path specifying input data |
| partition | string | no |  |  | arget partition as a dict of partition columns and values |
| serde | string |  |  |  | java class for serialization of json |
| delimeter | string | yes |  | , | csv delimeter of fields |

## Source map

- `hd.hive.csv.table.py`: `main@108`

## Documentation found in the project

<!-- source: hd.hive.csv.table.html -->

## DESCRIPTION

*hd.hive.csv.table* helps to create Hive table for storing data in CSV format

## NOTES

Spatial Framework from ESRI supports reading from several file format. The Framework allows creating geometric data type from WKB, JSON and GeoJSON. Table can be created from hiveserver2 command line or with using module *hd.hive.csv.table*. Defining feature of table is provided using parameters and flags of module. It helps to user make CSV based table without advanced knowledge of Hive syntax.

## EXAMPLES

Creating table for storing coordinates.

<div class="code">

    hd.hive.json.table driver=hiveserver2 table=csv driver=hiveserver2 table=json struct="type string, properties STRUCT<cat:SMALLINT>, geometry string" -e -d

</div>

## SEE ALSO

*[hd.hdfs.in.fs](hd.hdfs.in.fs.html), [hd.hdfs.in.vector](hd.hdfs.in.vector.html), [hd.hdfs.out.vector](hd.hdfs.out.vector.html), [hd.hdfs.info](hd.hdfs.info.html), [hd.hive.execute](hd.hive.execute.html), [hd.hive.csv.table](hd.hive.csv.table.html), [hd.hive.select](hd.hive.select.html), [hd.hive.info](hd.hive.info.html), [hd.hive.json.table](hd.hive.json.table.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/).

## AUTHOR

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during master thesis project 2016 (mentor: Martin Landa)

<!-- source: hd.hive.csv.table.md -->

## DESCRIPTION

*hd.hive.csv.table* helps to create Hive table for storing data in CSV
format

## NOTES

Spatial Framework from ESRI supports reading from several file format.
The Framework allows creating geometric data type from WKB, JSON and
GeoJSON. Table can be created from hiveserver2 command line or with
using module *hd.hive.csv.table*. Defining feature of table is provided
using parameters and flags of module. It helps to user make CSV based
table without advanced knowledge of Hive syntax.

## EXAMPLES

Creating table for storing coordinates.

```sh
hd.hive.json.table driver=hiveserver2 table=csv driver=hiveserver2 table=json struct="type string, properties STRUCT<cat:SMALLINT>, geometry string" -e -d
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

