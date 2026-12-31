# v.external.all

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.external.all`
> **Language**: make, python. Entry point: `v.external.all.py`.
> **Status**: local source; not necessarily published online.

Links all OGR layers available in given OGR datasource.

## Interface (from parser directives / C definitions)

Flags:

- `-l` List available layers in data source and exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input | string | yes |  |  | Name of input OGR or PostGIS data source |

## Source map

- `v.external.all.py`: `list_layers@39`, `make_links@47`, `main@62`

## Documentation found in the project

<!-- source: v.external.all.html -->

## DESCRIPTION

*v.external.all* creates (using *[v.external](https://grass.osgeo.org/grass-stable/manuals/v.external.html)*) in the current mapset new pseudo-vector maps for all OGR layers from given OGR datasource (**input** option).

## EXAMPLES

### PostGIS

List available feature tables in given PostGIS database

<div class="code">

    v.external.all -l input=PG:dbname=pgis_nc

    PostGIS database contains 55 feature table(s):
    boundary_county
    boundary_municp
    bridges
    busroute1
    busroute11
    busroute6
    busroute_a
    busroutesall
    busstopsall
    censusblk_swwake
    census_wake2000
    ...

</div>

Create links (ie. pseudo-vector maps) in the current mapset for all PostGIS feature tables

<div class="code">

    v.external.all input=PG:dbname=pgis_nc

</div>

### Esri Shapefile

<div class="code">

    v.external.all -l input=~/geodata/ncshape/
    Data source (format 'ESRI Shapefile')
    contains 44 layers:
    poi_names_wake
    schools_wake
    urbanarea
    geodetic_swwake_pts
    usgsgages
    busroute_a
    busroute6
    hospitals
    ...

</div>

<div class="code">

    v.external.all -l input=~/geodata/ncshape/

</div>

## AUTHOR

Martin Landa, Czech Technical University in Prague

<!-- source: v.external.all.md -->

## DESCRIPTION

*v.external.all* creates (using
*[v.external](https://grass.osgeo.org/grass-stable/manuals/v.external.html)*)
in the current mapset new pseudo-vector maps for all OGR layers from
given OGR datasource (**input** option).

## EXAMPLES

### PostGIS

List available feature tables in given PostGIS database

```sh
v.external.all -l input=PG:dbname=pgis_nc

PostGIS database contains 55 feature table(s):
boundary_county
boundary_municp
bridges
busroute1
busroute11
busroute6
busroute_a
busroutesall
busstopsall
censusblk_swwake
census_wake2000
...
```

Create links (ie. pseudo-vector maps) in the current mapset for all
PostGIS feature tables

```sh
v.external.all input=PG:dbname=pgis_nc
```

### Esri Shapefile

```sh
v.external.all -l input=~/geodata/ncshape/
Data source (format 'ESRI Shapefile')
contains 44 layers:
poi_names_wake
schools_wake
urbanarea
geodetic_swwake_pts
usgsgages
busroute_a
busroute6
hospitals
...
```

```sh
v.external.all -l input=~/geodata/ncshape/
```

## AUTHOR

Martin Landa, Czech Technical University in Prague

