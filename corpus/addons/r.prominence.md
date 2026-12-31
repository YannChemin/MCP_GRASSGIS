# r.prominence

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.prominence`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

FP raster to store output

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| radius |  |  |  |  | Radius of neighbourhood in map cells |

## Source map

- `main.c`: `main@27`

## Documentation found in the project

<!-- source: r.prominence.html -->

## DESCRIPTION

*r.prominence* calculates the average difference between a central cell and its neighbors. It approximated the terrain 'ruggedness' by looking at average differences in elev_lid792_1m within a given neighborhood The *radius* is specified in number of map rows/columns.

## EXAMPLE

North Carolina sample region:

<div class="code">

    g.region raster=elev_lid792_1m

    # get region rows/columns
    g.region -g

    # calculate prominence (radius of 50 map rows)
    r.prominence input=elev_lid792_1m output=prominence radius=50

    # visualize over shaded DEM
    r.relief input=elev_lid792_1m output=elev_lid792_1m_shaded

    d.mon wx0
    d.shade shade=elev_lid792_1m_shaded color=prominence

</div>

## AUTHOR

Benjamin Ducke (benjamin.ducke - oxfordarch.co.uk)  
Update to GRASS GIS 7: Markus Neteler - [mundialis](https://www.mundialis.de/)

<!-- source: r.prominence.md -->

## DESCRIPTION

*r.prominence* calculates the average difference between a central cell
and its neighbors. It approximated the terrain 'ruggedness' by looking
at average differences in elev\_lid792\_1m within a given neighborhood
The *radius* is specified in number of map rows/columns.

## EXAMPLE

North Carolina sample region:

```sh
g.region raster=elev_lid792_1m

# get region rows/columns
g.region -g

# calculate prominence (radius of 50 map rows)
r.prominence input=elev_lid792_1m output=prominence radius=50

# visualize over shaded DEM
r.relief input=elev_lid792_1m output=elev_lid792_1m_shaded

d.mon wx0
d.shade shade=elev_lid792_1m_shaded color=prominence
```

## AUTHOR

Benjamin Ducke (benjamin.ducke - oxfordarch.co.uk)  
Update to GRASS GIS 7: Markus Neteler -
[mundialis](https://www.mundialis.de/)

