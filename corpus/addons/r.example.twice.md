# r.example.twice

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/wenzeslaus/foss4g-2022-developing-custom-grass-tools/r.example.twice`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Multiply values in a raster map by two

## Source map

- `main.c`: `times_two@24`, `main@29`

## Documentation found in the project

<!-- source: r.example.twice.html -->

## DESCRIPTION

*r.example* does practically do nothing, except for illustrating GRASS GIS raster programming. It copies over an existing raster map to a new raster map. See the source code for details.

## NOTES

Some more detailed notes go here.

## EXAMPLE

Create a copy of the raster map "elevation" (North Carolina sample dataset):

<div class="code">

    g.region raster=elevation -p
    r.example input=elevation output=elevation2
    r.info elevation2

</div>

## SEE ALSO

*[r.stats](r.stats.html), [v.example](v.example.html)* *[GRASS Programmer's Manual](https://grass.osgeo.org/programming8/)*

## AUTHOR

GRASS Development Team

