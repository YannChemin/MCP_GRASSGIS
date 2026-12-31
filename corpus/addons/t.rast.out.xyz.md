# t.rast.out.xyz

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/temporal/t.rast.out.xyz`
> **Language**: make, python. Entry point: `t.rast.out.xyz.py`.
> **Status**: local source; not necessarily published online.

Export space time raster dataset to a CSV file.

## Interface (from parser directives / C definitions)

Flags:

- `-i` Include no data values

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| strds |  |  |  |  |  |

## Source map

- `t.rast.out.xyz.py`: `main@51`

## Documentation found in the project

<!-- source: t.rast.out.xyz.html -->

## DESCRIPTION

The t.rast.out.xyz module exports a space time raster dataset as a list of x,y,z values into an ASCII text file.

## NOTES

By default, this module does not export x,y coordinates for raster cells containing a NULL value. This includes cells masked by a raster MASK. However, using the flag **-i** also these raster cells will be included in the exported data. *t.rast.out.xyz* is simply a front-end for "`r.out.xyz`".

## EXAMPLE

<div class="code">

    # export strds without NULL cells
    t.rast.out.xyz strds=mystrds output=/tmp/mystrds.csv

    # export strds including NULL cells and for a certain time period
    t.rast.out.xyz -i strds=mystrds output=/tmp/mystrds.csv \
     where="start_time > '2010-01-01 00:00:00'"

</div>

## SEE ALSO

[r.out.xyz](https://grass.osgeo.org/grass-stable/manuals/r.out.xyz.html), [t.rast.out.vtk](t.rast.out.vtk.html)

## AUTHOR

Luca Delucchi, *Fondazione Edmund Mach*

<!-- source: t.rast.out.xyz.md -->

## DESCRIPTION

The t.rast.out.xyz module exports a space time raster dataset as a list
of x,y,z values into an ASCII text file.

## NOTES

By default, this module does not export x,y coordinates for raster cells
containing a NULL value. This includes cells masked by a raster MASK.
However, using the flag **-i** also these raster cells will be included
in the exported data. *t.rast.out.xyz* is simply a front-end for
"`r.out.xyz`".

## EXAMPLE

```sh
# export strds without NULL cells
t.rast.out.xyz strds=mystrds output=/tmp/mystrds.csv

# export strds including NULL cells and for a certain time period
t.rast.out.xyz -i strds=mystrds output=/tmp/mystrds.csv \
 where="start_time > '2010-01-01 00:00:00'"
```

## SEE ALSO

[r.out.xyz](https://grass.osgeo.org/grass-stable/manuals/r.out.xyz.html),
[t.rast.out.vtk](t.rast.out.vtk.md)

## AUTHOR

Luca Delucchi, *Fondazione Edmund Mach*

