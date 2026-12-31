# hd.hive.select

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/hadoop/hd/hd.hive.select`
> **Language**: make, python. Entry point: `hd.hive.select.py`.
> **Status**: local source; not necessarily published online.

Execute HIVEsql command

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| driver | string | yes |  | hiveserver2 | Type of database driver |
| hql | string | yes |  |  | hive sql command |
| schema | string | no |  |  | hive db schema |

## Source map

- `hd.hive.select.py`: `main@55`

## Documentation found in the project

<!-- source: hd.hive.select.html -->

## DESCRIPTION

*hd.hive.select* module allows to query table of Hive.

## NOTES

## EXAMPLES

Below is example of HQL query with redirecting output to file

<div class="code">

    hd.hive.select driver=hiveserver2 hql='SELECT linkid from mwrecord' out='tmp/linkid.hql'

</div>

## SEE ALSO

*[hd.hdfs.in.fs](hd.hdfs.in.fs.html), [hd.hdfs.in.vector](hd.hdfs.in.vector.html), [hd.hdfs.out.vector](hd.hdfs.out.vector.html), [hd.hdfs.info](hd.hdfs.info.html), [hd.hive.execute](hd.hive.execute.html), [hd.hive.csv.table](hd.hive.csv.table.html), [hd.hive.select](hd.hive.select.html), [hd.hive.info](hd.hive.info.html), [hd.hive.json.table](hd.hive.json.table.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/).

## AUTHOR

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during master thesis project 2016 (mentor: Martin Landa)

<!-- source: hd.hive.select.md -->

## DESCRIPTION

*hd.hive.select* module allows to query table of Hive.

## NOTES

## EXAMPLES

Below is example of HQL query with redirecting output to file

```sh
hd.hive.select driver=hiveserver2 hql='SELECT linkid from mwrecord' out='tmp/linkid.hql'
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

