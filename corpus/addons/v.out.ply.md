# v.out.ply

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.out.ply`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Exports a vector map to a PLY file.

## Source map

- `main.c`: `main@27`

## Documentation found in the project

<!-- source: v.out.ply.html -->

## DESCRIPTION

*v.out.ply* converts a GRASS vector map in binary format to an ASCII file in PLY format. Currently supported is points export only. *v.out.ply* is designed for large point clouds and fairly fast if only coordinates are exported. The export of attributes with the option **columns** can slow down the export considerably.

If the **output** parameter is not given then the coordinates of any *point* data within the vector map is sent to stdout.

## REFERENCES

<https://paulbourke.net/dataformats/ply>  
<https://sites.cc.gatech.edu/projects/large_models/ply.html>

## SEE ALSO

*[v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html), [v.in.ply](v.in.ply.html)*

## AUTHOR

Markus Metz  
based on [v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html)

<!-- source: v.out.ply.md -->

## DESCRIPTION

*v.out.ply* converts a GRASS vector map in binary format to an ASCII
file in PLY format. Currently supported is points export only.
*v.out.ply* is designed for large point clouds and fairly fast if only
coordinates are exported. The export of attributes with the option
**columns** can slow down the export considerably.

If the **output** parameter is not given then the coordinates of any
*point* data within the vector map is sent to stdout.

## REFERENCES

<https://paulbourke.net/dataformats/ply>  
<https://sites.cc.gatech.edu/projects/large_models/ply.html>

## SEE ALSO

*[v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html),
[v.in.ply](v.in.ply.md)*

## AUTHOR

Markus Metz  
based on
[v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html)

