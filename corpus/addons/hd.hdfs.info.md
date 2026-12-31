# hd.hdfs.info

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/hadoop/hd/hd.hdfs.info`
> **Language**: make, python. Entry point: `hd.hdfs.info.py`.
> **Status**: local source; not necessarily published online.

Module for geting metadata of tables in hive

## Interface (from parser directives / C definitions)

Flags:

- `-r` recursive

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| driver | string | yes |  | hiveserver2 | Type of database driver |
| path | string | no |  |  | check path |

## Source map

- `hd.hdfs.info.py`: `main@48`

## Documentation found in the project

<!-- source: hd.hdfs.info.html -->

## DESCRIPTION

*hd.hdfs.info* allows to get essential information about files and folders stored in HDFS

## NOTES

### Usage

The module currently supports several basic operation for checking if path exists, recursive listing of directories and creating HDFS directory.

## SEE ALSO

*[hd.hdfs.in.fs](hd.hdfs.in.fs.html), [hd.hdfs.in.vector](hd.hdfs.in.vector.html), [hd.hdfs.out.vector](hd.hdfs.out.vector.html), [hd.hdfs.info](hd.hdfs.info.html), [hd.hive.execute](hd.hive.execute.html), [hd.hive.csv.table](hd.hive.csv.table.html), [hd.hive.select](hd.hive.select.html), [hd.hive.info](hd.hive.info.html), [hd.hive.json.table](hd.hive.json.table.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/).

## AUTHOR

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during master thesis project 2016 (mentor: Martin Landa)

<!-- source: hd.hdfs.info.md -->

## DESCRIPTION

*hd.hdfs.info* allows to get essential information about files and
folders stored in HDFS

## NOTES

### Usage

The module currently supports several basic operation for checking if
path exists, recursive listing of directories and creating HDFS
directory.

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

