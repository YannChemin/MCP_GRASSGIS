# g.proj.all

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/general/g.proj.all`
> **Language**: make, python. Entry point: `g.proj.all.py`.
> **Status**: local source; not necessarily published online.

Reprojects raster and vector maps from given location and mapset to current mapset.

## Interface (from parser directives / C definitions)

Flags:

- `-r` Use current region instead of maps bounds
- `-z` 3D vector maps only
- `-o` Allow output files to overwrite existing files

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes |  |  | Location containing input raster map |
| path | string | no |  |  | Path to GRASS database of input location |
| method | string | no |  | nearest | Interpolation method to use |
| resolution | double | no |  |  | Resolution of output raster map |

## Source map

- `g.proj.all.py`: `main@92`

## Documentation found in the project

<!-- source: g.proj.all.html -->

## DESCRIPTION

*g.proj.all* reprojects all raster and vector maps from given location and mapset to the current mapset. If flag `r` is set, current computational region is used for raster maps reprojection. Otherwise, each raster map is reprojected to its bounds, ignoring computational region in the current mapset. Modules [r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html) and [v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html) are used for reprojecting.

## EXAMPLE

This example reprojects raster maps (with resolution 50 map units) and vector maps from mapset 'landsat' of 'nc_spm_08' location to the current mapset.

<div class="code">

    g.proj.all resolution=50 location=nc_spm_08 mapset=landsat

</div>

## SEE ALSO

*[r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html), [v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html)*

## AUTHORS

Anna Petrasova, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/),  
Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

<!-- source: g.proj.all.md -->

## DESCRIPTION

*g.proj.all* reprojects all raster and vector maps from given location
and mapset to the current mapset. If flag `r` is set, current
computational region is used for raster maps reprojection. Otherwise,
each raster map is reprojected to its bounds, ignoring computational
region in the current mapset. Modules
[r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html) and
[v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html) are
used for reprojecting.

## EXAMPLE

This example reprojects raster maps (with resolution 50 map units) and
vector maps from mapset 'landsat' of 'nc\_spm\_08' location to the
current mapset.

```sh
g.proj.all resolution=50 location=nc_spm_08 mapset=landsat
```

## SEE ALSO

*[r.proj](https://grass.osgeo.org/grass-stable/manuals/r.proj.html),
[v.proj](https://grass.osgeo.org/grass-stable/manuals/v.proj.html)*

## AUTHORS

Anna Petrasova, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/),  
Vaclav Petras, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/)

