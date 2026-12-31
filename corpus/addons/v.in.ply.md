# v.in.ply

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.in.ply`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Creates a vector map from a PLY file.

**Label**: Name of input file to be imported

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| x |  |  |  | 1 | First vertex property is 1 |
| y |  |  |  | 2 | First vertex property is 1 |
| z |  |  |  | 3 | First vertex property is 1. If 0, z coordinate is not used |

## Source map

- `body.c`: `read_ascii_item@12`, `get_element_data_ascii@34`, `get_element_data_bigendian@79`, `get_element_data_littleendian@84`, `get_element_data@89`, `get_element_list_ascii@101`, `get_element_list_bigendian@146`, `get_element_list_littleendian@151`, `get_element_list@156`, `append_vertex@168`
- `header.c`: `get_ply_datatype@9`, `add_element@31`, `add_property@64`, `add_comment@122`, `read_ply_header@137`
- `main.c`: `main@29`

## Documentation found in the project

<!-- source: v.in.ply.html -->

## DESCRIPTION

*v.in.ply* imports a vector map in PLY vector format. A PLY file always holds a number of vertices which are imported as points. PLY vertices can have a number of properties in addition to their coordinates. These properties are stored in an attribute table. For larger PLY files with many vertices (\> 1000) it is highly recommended to not use DBF as database driver, but SQLite (default in GRASS GIS 7), PostgreSQL or MySQL, because the DBF driver is rather slow and can consume a lot of memory. The database driver can be set with *db.connect*.

## NOTES

*v.in.ply* is designed for large point clouds with the possibility to have only coordinates, and no attribute table (for speed reasons).

## EXAMPLES

<div class="code">

    v.in.ply input=myfile.ply output=myfile

</div>

## REFERENCES

<https://paulbourke.net/dataformats/ply>  
<https://sites.cc.gatech.edu/projects/large_models/ply.html>

## AUTHOR

Markus Metz

<!-- source: v.in.ply.md -->

## DESCRIPTION

*v.in.ply* imports a vector map in PLY vector format. A PLY file always
holds a number of vertices which are imported as points. PLY vertices
can have a number of properties in addition to their coordinates. These
properties are stored in an attribute table. For larger PLY files with
many vertices (\> 1000) it is highly recommended to not use DBF as
database driver, but SQLite (default in GRASS GIS 7), PostgreSQL or
MySQL, because the DBF driver is rather slow and can consume a lot of
memory. The database driver can be set with *db.connect*.

## NOTES

*v.in.ply* is designed for large point clouds with the possibility to
have only coordinates, and no attribute table (for speed reasons).

## EXAMPLES

```sh
v.in.ply input=myfile.ply output=myfile
```

## REFERENCES

<https://paulbourke.net/dataformats/ply>  
<https://sites.cc.gatech.edu/projects/large_models/ply.html>

## AUTHOR

Markus Metz

