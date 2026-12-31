# hd.hive.execute

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/hadoop/hd/hd.hive.execute`
> **Language**: make, python. Entry point: `hd.hive.execute.py`.
> **Status**: local source; not necessarily published online.

Execute HIVEsql command

## Interface (from parser directives / C definitions)

Flags:

- `-f` fetch results

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| driver | string | yes |  | hiveserver2 | Type of database driver |
| hql | string | yes |  |  | hive sql command |

## Source map

- `hd.hive.execute.py`: `main@47`

## Documentation found in the project

<!-- source: hd.hive.execute.html -->

## DESCRIPTION

*hd.hive.execute* allows to user execute Hive query (HQL).

The hd.hive.execute allows execution of any Hive command. It works properly only with non-optimised query type like: creating table, loading data, dropping databases etc. Thus, queries without formatted output.

## EXAMPLES

Drop table europe_agg2

<div class="code">

    hd.db.execute driver=hiveserver2 conn_id=hive_spatial  hql='DROP TABLE europe_agg2'

</div>

## SEE ALSO

*[hd.hdfs.in.fs](hd.hdfs.in.fs.html), [hd.hdfs.in.vector](hd.hdfs.in.vector.html), [hd.hdfs.out.vector](hd.hdfs.out.vector.html), [hd.hdfs.info](hd.hdfs.info.html), [hd.hive.execute](hd.hive.execute.html), [hd.hive.csv.table](hd.hive.csv.table.html), [hd.hive.select](hd.hive.select.html), [hd.hive.info](hd.hive.info.html), [hd.hive.json.table](hd.hive.json.table.html)*

See also related [wiki page](https://grasswiki.osgeo.org/wiki/).

## AUTHOR

Matej Krejci, [OSGeoREL](https://geo.fsv.cvut.cz/gwiki/osgeorel) at the Czech Technical University in Prague, developed during master thesis project 2016 (mentor: Martin Landa)

<!-- source: hd.hive.execute.md -->

## DESCRIPTION

*hd.hive.execute* allows to user execute Hive query (HQL).

The hd.hive.execute allows execution of any Hive command. It works
properly only with non-optimised query type like: creating table,
loading data, dropping databases etc. Thus, queries without formatted
output.

## EXAMPLES

Drop table europe\_agg2

```sh
hd.db.execute driver=hiveserver2 conn_id=hive_spatial  hql='DROP TABLE europe_agg2'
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

