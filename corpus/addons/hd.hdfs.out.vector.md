# hd.hdfs.out.vector

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/hadoop/hd/hd.hdfs.out.vector`
> **Language**: make, python. Entry point: `hd.hdfs.out.vector.py`.
> **Status**: local source; not necessarily published online.

Module for creting map from HIVE table. Module convert esri GeoJson to Grass map

## Interface (from parser directives / C definitions)

Flags:

- `-r` remove temporal file

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| driver | string | yes |  |  | HDFS driver |
| table | string |  |  |  | Name of table for import |
| hdfs | string |  |  |  | Hdfs path to the table. See hive.info table -h |
| out |  | yes |  |  |  |
| attributes | string |  |  |  | list of attributes with datatype |

## Source map

- `hd.hdfs.out.vector.py`: `main@71`

## Documentation found in the project

<!-- source: hd.hdfs.out.vector.html -->

## DESCRIPTION

Module *hd.hdfs.in.vector* allows to GET Hive table and transform it to GRASS vector map.

## NOTES

The module allows to GET results from HDFS and create GRASS vector. The module download serialized GeoJSON file from HDFS to local filesystem and in the second step modifies file to standard GeoJSON format. The second step is important to make file consistent according to GeoJSON standard. In that time, format is readable by *v.in.ogr* and can be transformed to the native GRASS vector map.

## EXAMPLES

Copy and transform Hive table stored as Esri GeoJSON to GRASS vector. The result map will include table with attributes count and bind_id.

<div class="code">

    hd.hdfs.out.vector.py driver=webhdfs out=europe_agg2 attributes='count int,bin_id int' hdfs=/user/hive/warehouse/europe_agg1

</div>

## SEE ALSO

*[hd.hdfs.in.fs](hd.hdfs.in.fs.html), [hd.hdfs.in.vector](hd.hdfs.in.vector.html), [hd.hdfs.out.vector](hd.hdfs.out.vector.html), [hd.hdfs.info](hd.hdfs.info.html), [hd.hive.execute](hd.hive.execute.html), [hd.hive.csv.table](hd.hive.csv.table.html), [hd.hive.select](hd.hive.select.html), [hd.hive.info](hd.hive.info.html), [hd.hive.json.table](hd.hive.json.table.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/).

## AUTHOR

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during master thesis project 2016 (mentor: Martin Landa)

<!-- source: hd.hdfs.out.vector.md -->

## DESCRIPTION

Module *hd.hdfs.in.vector* allows to GET Hive table and transform it to
GRASS vector map.

## NOTES

The module allows to GET results from HDFS and create GRASS vector. The
module download serialized GeoJSON file from HDFS to local filesystem
and in the second step modifies file to standard GeoJSON format. The
second step is important to make file consistent according to GeoJSON
standard. In that time, format is readable by *v.in.ogr* and can be
transformed to the native GRASS vector map.

## EXAMPLES

Copy and transform Hive table stored as Esri GeoJSON to GRASS vector.
The result map will include table with attributes count and bind\_id.

```sh
hd.hdfs.out.vector.py driver=webhdfs out=europe_agg2 attributes='count int,bin_id int' hdfs=/user/hive/warehouse/europe_agg1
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

