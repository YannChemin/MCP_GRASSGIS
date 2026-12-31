# v.faultdirections

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/vector/v.faultdirections`
> **Language**: make, python. Entry point: `v.faultdirections.py`.
> **Status**: local source; not necessarily published online.

Creates a polar plot of fault directions

## Interface (from parser directives / C definitions)

Flags:

- `-a` Use absolute values in legend, instead of percentages

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| column |  | yes |  |  | Attribute column containing azimuth |
| step | integer | no |  | 10 | Step of binning (in degrees) |
| legend_angle | double | no |  | 0.0 | Angle at which to put the axis labels |

## Source map

- `v.faultdirections.py`: `main@53`

## Documentation found in the project

<!-- source: v.faultdirections.html -->

## DESCRIPTION

*v.faultdirections* draws a polar barplot of fault directions, with values binned according to the *step* parameter. Directions have to be stored in an attribute column of the vector map containing the faults.

The parameter *legend_angle* allows positioning the radial axis. By setting the flag *a* the user can choose to display absolute number of lines as radial axis labels instead of the default percentages.

## NOTES

The module [v.to.db](https://grass.osgeo.org/grass-stable/manuals/v.to.db.html) can be used to load azimuth directions into the attribute table.

The plot can be saved to a graphics file interactively from the matplotlib window.

## DEPENDENCIES

This module depends on matplotlib and on tkinter (aka python-tk). It is the users responsibility to make sure both are installed.

## EXAMPLE

Load azimuth directions into the attribute map and draw plot:

<div class="code">

    v.db.addcolumn faultmap col="azimuth double precision"
    v.to.db faultmap option=azimuth colum=azimuth
    v.faultdirections faultmap column=azimuth step=10

</div>

## SEE ALSO

*[v.to.db](https://grass.osgeo.org/grass-stable/manuals/v.to.db.html)*

## AUTHOR

Moritz Lennert

<!-- source: v.faultdirections.md -->

## DESCRIPTION

*v.faultdirections* draws a polar barplot of fault directions, with
values binned according to the *step* parameter. Directions have to be
stored in an attribute column of the vector map containing the faults.

The parameter *legend\_angle* allows positioning the radial axis. By
setting the flag *a* the user can choose to display absolute number of
lines as radial axis labels instead of the default percentages.

## NOTES

The module
[v.to.db](https://grass.osgeo.org/grass-stable/manuals/v.to.db.html) can
be used to load azimuth directions into the attribute table.

The plot can be saved to a graphics file interactively from the
matplotlib window.

## DEPENDENCIES

This module depends on matplotlib and on tkinter (aka python-tk). It is
the users responsibility to make sure both are installed.

## EXAMPLE

Load azimuth directions into the attribute map and draw plot:

```sh
v.db.addcolumn faultmap col="azimuth double precision"
v.to.db faultmap option=azimuth colum=azimuth
v.faultdirections faultmap column=azimuth step=10
```

## SEE ALSO

*[v.to.db](https://grass.osgeo.org/grass-stable/manuals/v.to.db.html)*

## AUTHOR

Moritz Lennert

