# r.vect.stats

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.vect.stats`
> **Language**: make, python. Entry point: `r.vect.stats.py`.
> **Status**: local source; not necessarily published online.

Bins vector points into a raster map.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| method | string | no | no | mean | Statistic to use for raster values |

## Source map

- `r.vect.stats.py`: `main@49`

## Documentation found in the project

<!-- source: r.vect.stats.html -->

## DESCRIPTION

*r.vect.stats* bins points from a vector map into a raster map.

Use *[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html)* to set the extent and resolution of the resulting raster.

## EXAMPLES

Calculate number of schools in grid of spatial resolution 1km:

<div class="code">

    g.region res=1000 vector=schools_wake
    r.vect.stats input=schools_wake output=schools_count

</div>

Calculate sum of atribute column CAPACITYTO:

<div class="code">

    r.vect.stats input=schools_wake output=schools_capacity_sum column=CAPACITYTO method=sum

</div>

<img src="r_to_vect_schools_count.png" data-border="0" alt="Number of schools in grid of spatial resolution 1km" /> <img src="r_to_vect_schools_sum.png" data-border="0" alt="Sum of atribute column CAPACITYTO in grid of spatial resolution 1km" />  
*Figure: Number of schools (left part) and sum of CAPACITYTO attribute column (right part) in grid of spatial resolution 1km.*

## SEE ALSO

*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html), [r.in.xyz](https://grass.osgeo.org/grass-stable/manuals/r.in.xyz.html), [r.in.lidar](https://grass.osgeo.org/grass-stable/manuals/r.in.lidar.html)*

## AUTHORS

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)  
Column and method parameters added by Martin Landa, [CTU GeoForAll Lab](https://geomatics.fsv.cvut.cz/research/geoforall/)

<!-- source: r.vect.stats.md -->

## DESCRIPTION

*r.vect.stats* bins points from a vector map into a raster map.

Use
*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html)*
to set the extent and resolution of the resulting raster.

## EXAMPLES

Calculate number of schools in grid of spatial resolution 1km:

```sh
g.region res=1000 vector=schools_wake
r.vect.stats input=schools_wake output=schools_count
```

Calculate sum of atribute column CAPACITYTO:

```sh
r.vect.stats input=schools_wake output=schools_capacity_sum column=CAPACITYTO method=sum
```

![image-alt](r_to_vect_schools_count.png)
![image-alt](r_to_vect_schools_sum.png)  
*Figure: Number of schools (left part) and sum of CAPACITYTO attribute
column (right part) in grid of spatial resolution 1km.*

## SEE ALSO

*[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html),
[v.out.ascii](https://grass.osgeo.org/grass-stable/manuals/v.out.ascii.html),
[r.in.xyz](https://grass.osgeo.org/grass-stable/manuals/r.in.xyz.html),
[r.in.lidar](https://grass.osgeo.org/grass-stable/manuals/r.in.lidar.html)*

## AUTHORS

Vaclav Petras, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/)  
Column and method parameters added by Martin Landa, [CTU GeoForAll
Lab](https://geomatics.fsv.cvut.cz/research/geoforall/)

