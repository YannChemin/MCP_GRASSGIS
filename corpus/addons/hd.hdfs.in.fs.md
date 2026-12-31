# hd.hdfs.in.fs

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/hadoop/hd/hd.hdfs.in.fs`
> **Language**: make, python. Entry point: `hd.hdfs.in.fs.py`.
> **Status**: local source; not necessarily published online.

Module for transfer file to HDFS

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| hdfs | string | yes |  | @grass_data_hdfs | HDFS path or default grass dataset |
| driver | string | yes |  |  | HDFS driver |
| local |  |  |  |  |  |

## Source map

- `hd.hdfs.in.fs.py`: `main@49`

## Documentation found in the project

<!-- source: hd.hdfs.in.fs.html -->

## DESCRIPTION

*hd.hdfs.in.fs* module allows to PUT data from local filesystem to HDFS

## NOTES

### Usage

The module allows to copy any data from local filesystem to HDFS. For uploading external GoeJSON files to HDFS it is necessary to modify its standardized format. The serialization for JSON has several formatting requirements.

## SEE ALSO

*[hd.hdfs.in.fs](hd.hdfs.in.fs.html), [hd.hdfs.in.vector](hd.hdfs.in.vector.html), [hd.hdfs.out.vector](hd.hdfs.out.vector.html), [hd.hdfs.info](hd.hdfs.info.html), [hd.hive.execute](hd.hive.execute.html), [hd.hive.csv.table](hd.hive.csv.table.html), [hd.hive.select](hd.hive.select.html), [hd.hive.info](hd.hive.info.html), [hd.hive.json.table](hd.hive.json.table.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/).

## AUTHOR

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during master thesis project 2016 (mentor: Martin Landa)

<!-- source: hd.hdfs.in.fs.md -->

## DESCRIPTION

*hd.hdfs.in.fs* module allows to PUT data from local filesystem to HDFS

## NOTES

### Usage

The module allows to copy any data from local filesystem to HDFS. For
uploading external GoeJSON files to HDFS it is necessary to modify its
standardized format. The serialization for JSON has several formatting
requirements.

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

