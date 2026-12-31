# v.convert

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.convert`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Imports older versions of GRASS vector maps.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| endian |  |  |  | big | Endian of input vector map |

## Source map

- `att.c`: `attributes@14`
- `dist.c`: `ldist@7`
- `main.c`: `main@27`
- `old2new.c`: `old2new@10`
- `read.c`: `read_line@211`, `read_att@236`
- `type.c`: `dig_old_to_new_type@11`, `dig_new_to_old_type@37`

## Documentation found in the project

<!-- source: v.convert.html -->

## DESCRIPTION

*v.convert* converts GRASS 5.0/5.3/5.4 vectors into 5.7/6.x vectors.

## NOTES

Vector maps from 5.0/5.3/5.4 and 5.7/6.x do not interfere. They are stored in different directories, so you can use the same names. Old vector maps can be listed with *g.list oldvect*.

If you need to convert back from 5.7/6.x into the 5.0/5.3/5.4 vector format, use *v.out.ogr* (to SHAPE format) and then *v.in.shape* in the old GRASS program. Alternatively use "*v.out.ascii -o*" and *v.in.ascii*.

As this GRASS version uses SQL for attribute management, there are some [SQL restrictings concerning the file names](sql.html).

Missing centroids can be added with *v.category*.

## EXAMPLE

<div class="code">

    v.convert in=vectormap_from_50 out=vectormap_60

</div>

## SEE ALSO

[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html), [v.category](https://grass.osgeo.org/grass-stable/manuals/v.category.html), [v.convert.all](https://grass.osgeo.org/grass-stable/manuals/v.convert.all.html), [v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html), [v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html), [v.out.ogr](https://grass.osgeo.org/grass-stable/manuals/v.out.ogr.html)

## AUTHOR

Radim Blazek, ITC-Irst, Trento, Italy

<!-- source: v.convert.md -->

## DESCRIPTION

*v.convert* converts GRASS 5.0/5.3/5.4 vectors into 5.7/6.x vectors.

## NOTES

Vector maps from 5.0/5.3/5.4 and 5.7/6.x do not interfere. They are
stored in different directories, so you can use the same names. Old
vector maps can be listed with *g.list oldvect*.

If you need to convert back from 5.7/6.x into the 5.0/5.3/5.4 vector
format, use *v.out.ogr* (to SHAPE format) and then *v.in.shape* in the
old GRASS program. Alternatively use "*v.out.ascii -o*" and
*v.in.ascii*.

As this GRASS version uses SQL for attribute management, there are some
[SQL restrictings concerning the file names](sql.md).

Missing centroids can be added with *v.category*.

## EXAMPLE

```sh
v.convert in=vectormap_from_50 out=vectormap_60
```

## SEE ALSO

[g.list](https://grass.osgeo.org/grass-stable/manuals/g.list.html),
[v.category](https://grass.osgeo.org/grass-stable/manuals/v.category.html),
[v.convert.all](https://grass.osgeo.org/grass-stable/manuals/v.convert.all.html),
[v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html),
[v.in.ascii](https://grass.osgeo.org/grass-stable/manuals/v.in.ascii.html),
[v.out.ogr](https://grass.osgeo.org/grass-stable/manuals/v.out.ogr.html)

## AUTHOR

Radim Blazek, ITC-Irst, Trento, Italy

