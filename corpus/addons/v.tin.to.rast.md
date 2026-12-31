# v.tin.to.rast

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.tin.to.rast`
> **Language**: make, python. Entry point: `v.tin.to.rast.py`.
> **Status**: local source; not necessarily published online.

Converts (rasterize) a TIN map into a raster map

## Source map

- `v.tin.to.rast.py`: `cleanup@60`, `main@69`

## Documentation found in the project

<!-- source: v.tin.to.rast.html -->

## DESCRIPTION

*v.tin.to.rast* converts (rasterizes) a TIN map into a raster map.

## EXAMPLE

Example of *v.tin.to.rast* usage (North Carolina sample data set). Preparation of a TIN (Delaunay triangulation) from geodetic points, then rasterization of the TIN:

<div class="code">

    # work on a copy of the original geodetic points map
    g.copy vector=geodetic_pts,mygeodetic_pts

    # data preparation: convert z-values from string to double format
    v.db.addcolumn map=mygeodetic_pts columns="Z_VALUE_D double precision"
    v.db.update map=mygeodetic_pts column=Z_VALUE_D qcolumn=Z_VALUE

    # verify: should show identical z-values
    v.db.select map=mygeodetic_pts columns=cat,Z_VALUE,Z_VALUE_D

    # convert 2D vector point map to 3D based on attribute
    v.to.3d input=mygeodetic_pts output=mygeodetic_pts_3d column=Z_VALUE_D

    # create TIN
    v.delaunay input=mygeodetic_pts_3d output=mygeodetic_pts_3d_delaunay

    # rasterize TIN to 500m resolution raster map
    g.region vector=mygeodetic_pts_3d_delaunay res=500 -p
    v.tin.to.rast input=mygeodetic_pts_3d_delaunay output=mygeodetic_pts_3d_delaunay
    r.colors mygeodetic_pts_3d_delaunay color=srtm_plus

</div>

## SEE ALSO

*[v.delaunay](https://grass.osgeo.org/grass-stable/manuals/v.delaunay.html)*

## AUTHORS

Antonio Alliegro, Alexander Muriy  
Example: Markus Neteler

<!-- source: v.tin.to.rast.md -->

## DESCRIPTION

*v.tin.to.rast* converts (rasterizes) a TIN map into a raster map.

## EXAMPLE

Example of *v.tin.to.rast* usage (North Carolina sample data set).
Preparation of a TIN (Delaunay triangulation) from geodetic points, then
rasterization of the TIN:

```sh
# work on a copy of the original geodetic points map
g.copy vector=geodetic_pts,mygeodetic_pts

# data preparation: convert z-values from string to double format
v.db.addcolumn map=mygeodetic_pts columns="Z_VALUE_D double precision"
v.db.update map=mygeodetic_pts column=Z_VALUE_D qcolumn=Z_VALUE

# verify: should show identical z-values
v.db.select map=mygeodetic_pts columns=cat,Z_VALUE,Z_VALUE_D

# convert 2D vector point map to 3D based on attribute
v.to.3d input=mygeodetic_pts output=mygeodetic_pts_3d column=Z_VALUE_D

# create TIN
v.delaunay input=mygeodetic_pts_3d output=mygeodetic_pts_3d_delaunay

# rasterize TIN to 500m resolution raster map
g.region vector=mygeodetic_pts_3d_delaunay res=500 -p
v.tin.to.rast input=mygeodetic_pts_3d_delaunay output=mygeodetic_pts_3d_delaunay
r.colors mygeodetic_pts_3d_delaunay color=srtm_plus
```

## SEE ALSO

*[v.delaunay](https://grass.osgeo.org/grass-stable/manuals/v.delaunay.html)*

## AUTHORS

Antonio Alliegro, Alexander Muriy  
Example: Markus Neteler

