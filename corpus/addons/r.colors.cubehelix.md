# r.colors.cubehelix

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.colors.cubehelix`
> **Language**: make, python. Entry point: `r.colors.cubehelix.py`.
> **Status**: local source; not necessarily published online.

Create or apply a cubehelix color table to a GRASS raster map

## Interface (from parser directives / C definitions)

Flags:

- `-d` Generate discrete (interval) color table instead of a continuous one
- `-n` If set, the color table will go from dark to light
- `-g` Logarithmic scaling
- `-a` Logarithmic-absolute scaling
- `-e` Histogram equalization

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| start | double | no |  | 0 | The hue at the start of the helix |
| nrotations | double | no |  | 0.4 | Rotations around the hue wheel over the range of the color table |
| gamma | double | no |  | 1.0 | Gamma factor to emphasize darker (<1) or lighter (>1) colors |
| hue | double | no |  | 0.8 | Saturation of the colors |
| light | double | no |  | 0.85 | Intensity of the lightest color in the color table |
| dark | double | no |  | 0.15 | Intensity of the darkest color in the color table |
| ncolors | integer | no |  | 6 | Number of color intervals in a discrete color table with -d |

## Source map

- `r.colors.cubehelix.py`: `values_to_rule@141`, `mpl_cmap_to_rules@150`, `main@186`

## Documentation found in the project

<!-- source: r.colors.cubehelix.html -->

## DESCRIPTION

The *r.colors.cubehelix* module generates a cubehelix color table and assigns it to a given raster map if requested. The color table is generated using *seaborn* Python package. Several parameters are available to control the cubehelix. When option **map** is specified *r.colors.cubehelix* assigns the color rules to the given raster map. The color tables are always stretched based on the range of values of the map

Depending on the use case, it may be advantageous to use the **-d** to discretize the color table into intervals.

## NOTES

This module depends on *[seaborn](https://seaborn.pydata.org/index.html)* which needs to be installed on your computer. Use your Python package manager (e.g. *pip*) or distribution package manager to install it.

## EXAMPLES

### Creating a color table as GRASS color rules

We do 0.6 rotation around the axis and use discrete (interval) color table rather than the standard continuous. If we don't specify output file, it is printed to standard output:

<div class="code">

    r.colors.cubehelix -d ncolors=5 nrotations=0.6

</div>

    0.000% 218:222:192
    20.000% 218:222:192
    20.000% 198:166:136
    40.000% 198:166:136
    40.000% 173:108:112
    60.000% 173:108:112
    60.000% 119:61:98
    80.000% 119:61:98
    80.000% 48:28:59
    100.000% 48:28:59

### Setting color table for a raster map

Now we set several different color tables for the elevation raster map from the North Carolina sample dataset. We use continuous and discrete color tables (gradients). The color tables are stretched to fit the raster map range.

<div class="code">

    r.colors.cubehelix -d ncolors=8 nrotations=0.6 map=elevation

</div>

We can display legend:

<div class="code">

    d.legend raster=elevation labelnum=10 at=5,50,7,10

</div>

Here we set continuous color table with more colors

<div class="code">

    r.colors.cubehelix nrotations=1.4 start=4 map=elevation

</div>

![](r_colors_cubehelix_two_colors.png) ![](r_colors_cubehelix.png)

### Setting color table for a vector map

First we create a text file with color rules:

<div class="code">

    r.colors.cubehelix -i rot=0.6 output=cubehelix.txt

</div>

Then we set color table for the vector to the rules stored in a file:

<div class="code">

    v.colors map=points rules=cubehelix.txt

</div>

Color table for 3D raster map can be set in the same way.

## REFERENCES

- Green, D. A., 2011, [*A colour scheme for the display of astronomical intensity images*](https://astron-soc.in/bulletin/11June/289392011.pdf), Bulletin of the Astronomical Society of India, 39, 289.

## SEE ALSO

*[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html), [v.colors](https://grass.osgeo.org/grass-stable/manuals/v.colors.html), [r3.colors](https://grass.osgeo.org/grass-stable/manuals/r3.colors.html), [r.cpt2grass](r.cpt2grass.html), [r.colors.matplotlib](r.colors.matplotlib.html)*

seaborn [cubehelix_palette](https://seaborn.pydata.org/generated/seaborn.cubehelix_palette.html) function documentation and an [example](https://seaborn.pydata.org/examples/palette_generation.html)

## AUTHOR

Vaclav Petras, [NCSU GeoForAll Lab](httpss://geospatial.ncsu.edu/geoforall/)

<!-- source: r.colors.cubehelix.md -->

## DESCRIPTION

The *r.colors.cubehelix* module generates a cubehelix color table and
assigns it to a given raster map if requested. The color table is
generated using *seaborn* Python package. Several parameters are
available to control the cubehelix. When option **map** is specified
*r.colors.cubehelix* assigns the color rules to the given raster map.
The color tables are always stretched based on the range of values of
the map

Depending on the use case, it may be advantageous to use the **-d** to
discretize the color table into intervals.

## NOTES

This module depends on
*[seaborn](https://seaborn.pydata.org/index.html)* which needs to be
installed on your computer. Use your Python package manager (e.g. *pip*)
or distribution package manager to install it.

## EXAMPLES

### Creating a color table as GRASS color rules

We do 0.6 rotation around the axis and use discrete (interval) color
table rather than the standard continuous. If we don't specify output
file, it is printed to standard output:

```sh
r.colors.cubehelix -d ncolors=5 nrotations=0.6
```

```text
0.000% 218:222:192
20.000% 218:222:192
20.000% 198:166:136
40.000% 198:166:136
40.000% 173:108:112
60.000% 173:108:112
60.000% 119:61:98
80.000% 119:61:98
80.000% 48:28:59
100.000% 48:28:59
```

### Setting color table for a raster map

Now we set several different color tables for the elevation raster map
from the North Carolina sample dataset. We use continuous and discrete
color tables (gradients). The color tables are stretched to fit the
raster map range.

```sh
r.colors.cubehelix -d ncolors=8 nrotations=0.6 map=elevation
```

We can display legend:

```sh
d.legend raster=elevation labelnum=10 at=5,50,7,10
```

Here we set continuous color table with more colors

```sh
r.colors.cubehelix nrotations=1.4 start=4 map=elevation
```

![image-alt](r_colors_cubehelix_two_colors.png)
![image-alt](r_colors_cubehelix.png)

### Setting color table for a vector map

First we create a text file with color rules:

```sh
r.colors.cubehelix -i rot=0.6 output=cubehelix.txt
```

Then we set color table for the vector to the rules stored in a file:

```sh
v.colors map=points rules=cubehelix.txt
```

Color table for 3D raster map can be set in the same way.

## REFERENCES

- Green, D. A., 2011, [*A colour scheme for the display of
    astronomical intensity
    images*](https://astron-soc.in/bulletin/11June/289392011.pdf),
    Bulletin of the Astronomical Society of India, 39, 289.

## SEE ALSO

*[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html),
[v.colors](https://grass.osgeo.org/grass-stable/manuals/v.colors.html),
[r3.colors](https://grass.osgeo.org/grass-stable/manuals/r3.colors.html),
[r.cpt2grass](r.cpt2grass.md),
[r.colors.matplotlib](r.colors.matplotlib.md)*

seaborn
[cubehelix\_palette](https://seaborn.pydata.org/generated/seaborn.cubehelix_palette.html)
function documentation and an
[example](https://seaborn.pydata.org/examples/palette_generation.html)

## AUTHOR

Vaclav Petras, [NCSU GeoForAll
Lab](httpss://geospatial.ncsu.edu/geoforall/)

