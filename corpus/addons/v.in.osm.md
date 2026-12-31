# v.in.osm

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.in.osm`
> **Language**: make, python. Entry point: `v.in.osm.py`.
> **Status**: local source; not necessarily published online.

Imports OpenStreetMap data into GRASS GIS.

## Interface (from parser directives / C definitions)

Flags:

- `-o` Assume that the dataset has the same projection as the current location
- `-l` List available OGR layers in data source and exit

## Documentation found in the project

<!-- source: v.in.osm.html -->

## DESCRIPTION

*v.in.osm* imports OpenStreetMap data.

## EXAMPLES

Import from PostgreSQL DB:

<div class="code">

    v.in.osm input="PG:host=localhost dbname=gis user=ostepok" table=planet_osm_line \
             type=point,line output=roads where="highway is not null"

</div>

Import from OSM PBF file:

<div class="code">

    v.in.osm input=saarland-latest.osm.pbf table=lines type=point,line output=roads \
             where="highway is not null"

</div>

## REQUIREMENTS

PostgreSQL, PostGIS, [osm2pgsql](https://wiki.openstreetmap.org/wiki/Osm2pgsql)

## SEE ALSO

*[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

## AUTHOR

Stepan Turek

<!-- source: v.in.osm.md -->

## DESCRIPTION

*v.in.osm* imports OpenStreetMap data.

## EXAMPLES

Import from PostgreSQL DB:

```sh
v.in.osm input="PG:host=localhost dbname=gis user=ostepok" table=planet_osm_line \
         type=point,line output=roads where="highway is not null"
```

Import from OSM PBF file:

```sh
v.in.osm input=saarland-latest.osm.pbf table=lines type=point,line output=roads \
         where="highway is not null"
```

## REQUIREMENTS

PostgreSQL, PostGIS,
[osm2pgsql](https://wiki.openstreetmap.org/wiki/Osm2pgsql)

## SEE ALSO

*[v.in.ogr](https://grass.osgeo.org/grass-stable/manuals/v.in.ogr.html)*

## AUTHOR

Stepan Turek

