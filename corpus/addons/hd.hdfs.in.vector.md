# hd.hdfs.in.vector

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/hadoop/hd/hd.hdfs.in.vector`
> **Language**: make, python. Entry point: `hd.hdfs.in.vector.py`.
> **Status**: local source; not necessarily published online.

Module for export vector feature to hdfs(JSON)

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| hdfs | string | yes |  | @grass_data_hdfs | HDFS path or default grass dataset |
| driver | string | yes |  |  | HDFS driver |
| map |  | yes |  |  | Name of vector map to export to hdfs |
| type |  | yes |  |  |  |
| layer |  | yes |  |  |  |

## Source map

- `hd.hdfs.in.vector.py`: `main@55`

## Documentation found in the project

<!-- source: hd.hdfs.in.vector.html -->

## DESCRIPTION

*hd.hdfs.in.vector* module is provide conversion of GRASS map serialized GeoJSON and copy it to HDFS

## NOTES

Vector maps in native GRASS format are not suitable for serialization which is needed to exploit the potential of spatial frameworks for Hadoop. The effective way and in the most cases the only possible is to store spatial data in JSON, especially GeoJSON. This format suits well for serialization and library for reading is available in catalog of Hive. Module [hd.hdfs.in.vector](hd.hdfs.in.vector.html) supports transformation of GRASS map to GeoJSON format and transfer to HDFS. Behind the module there are two main steps. Firstly, the map is converted to GeoJSON using *v.out.ogr* and edited to format which is suitable for parsing by widely used SerDe functions for Hive. After that, custom GeoJSON format is uploaded to the destination on HDFS. By default, the HDFS path is set to *hdfs://grass_data_hdfs/LOCATION_NAME/MAPSET/vector*. In addition, hd.hdfs.\* package also includes module [hd.hdfs.in.fs](hd.hdfs.in.fs.html) which allows transfer of external files to HDFS. Usage of this module becomes important for uploading CSV or GeoJSON files outside of GRASS. For uploading external GoeJSON files to HDFS it is necessary to modify its standardized format. The serialization for JSON has several formatting requirements. See documentation on wiki page.

## EXAMPLES

PUT vector map to HDFS

<div class="code">

    hd.hdfs.in.vector  driver=webhdfs  hdfs=/data map=klad_zm10 layer=1

</div>

## SEE ALSO

*[hd.hdfs.in.fs](hd.hdfs.in.fs.html), [hd.hdfs.in.vector](hd.hdfs.in.vector.html), [hd.hdfs.out.vector](hd.hdfs.out.vector.html), [hd.hdfs.info](hd.hdfs.info.html), [hd.hive.execute](hd.hive.execute.html), [hd.hive.csv.table](hd.hive.csv.table.html), [hd.hive.select](hd.hive.select.html), [hd.hive.info](hd.hive.info.html), [hd.hive.json.table](hd.hive.json.table.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/).

## AUTHOR

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during master thesis project 2016 (mentor: Martin Landa)

<!-- source: hd.hdfs.in.vector.md -->

## DESCRIPTION

*hd.hdfs.in.vector* module is provide conversion of GRASS map serialized
GeoJSON and copy it to HDFS

## NOTES

Vector maps in native GRASS format are not suitable for serialization
which is needed to exploit the potential of spatial frameworks for
Hadoop. The effective way and in the most cases the only possible is to
store spatial data in JSON, especially GeoJSON. This format suits well
for serialization and library for reading is available in catalog of
Hive. Module [hd.hdfs.in.vector](hd.hdfs.in.vector.md) supports
transformation of GRASS map to GeoJSON format and transfer to HDFS.
Behind the module there are two main steps. Firstly, the map is
converted to GeoJSON using *v.out.ogr* and edited to format which is
suitable for parsing by widely used SerDe functions for Hive. After
that, custom GeoJSON format is uploaded to the destination on HDFS. By
default, the HDFS path is set to
*hdfs://grass\_data\_hdfs/LOCATION\_NAME/MAPSET/vector*. In addition,
hd.hdfs.\* package also includes module
[hd.hdfs.in.fs](hd.hdfs.in.fs.md) which allows transfer of external
files to HDFS. Usage of this module becomes important for uploading CSV
or GeoJSON files outside of GRASS. For uploading external GoeJSON files
to HDFS it is necessary to modify its standardized format. The
serialization for JSON has several formatting requirements. See
documentation on wiki page.

## EXAMPLES

PUT vector map to HDFS

```sh
hd.hdfs.in.vector  driver=webhdfs  hdfs=/data map=klad_zm10 layer=1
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

