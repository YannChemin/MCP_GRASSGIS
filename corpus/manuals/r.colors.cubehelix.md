<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.colors.cubehelix*** - Create or apply a cubehelix color table to a GRASS raster map

## KEYWORDS

[raster](raster.html), [color table](topic_color_table.html), [cubehelix](keywords.html#cubehelix), [seaborn](keywords.html#seaborn)

## SYNOPSIS

<div id="name">

**r.colors.cubehelix**  

</div>

**r.colors.cubehelix --help**  

<div id="synopsis">

**r.colors.cubehelix** \[-**dngae**\] \[**map**=*name*\[,*name*,...\]\] \[**output**=*name*\] \[**start**=*float*\] \[**nrotations**=*float*\] \[**gamma**=*float*\] \[**hue**=*float*\] \[**light**=*float*\] \[**dark**=*float*\] \[**ncolors**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
Generate discrete color table

Generate discrete (interval) color table instead of a continuous one

**-n**  
Reverse the order of colors (invert colors)

If set, the color table will go from dark to light

**-g**  
Logarithmic scaling

**-a**  
Logarithmic-absolute scaling

**-e**  
Histogram equalization

**--overwrite**  
Allow output files to overwrite existing files

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**map**=*name\[,*name*,...\]*  
Raster map(s) to apply color table to

**output**=*name*  
Name for the new color table rules file

**start**=*float*  
The hue at the start of the helix

Options: *0-3*

Default: *0*

**nrotations**=*float*  
Rotations around the hue wheel

Rotations around the hue wheel over the range of the color table

Options: *0-3*

Default: *0.4*

**gamma**=*float*  
Gamma factor to emphasize darker (\<1) or lighter (\>1) colors

Options: *0-*

Default: *1.0*

**hue**=*float*  
Saturation of the colors

Options: *0-1*

Default: *0.8*

**light**=*float*  
Intensity of the lightest color in the color table

Options: *0-1*

Default: *0.85*

**dark**=*float*  
Intensity of the darkest color in the color table

Options: *0-1*

Default: *0.15*

**ncolors**=*integer*  
Number of colors in the color table

Number of color intervals in a discrete color table with -d

Options: *2-*

Default: *6*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#creating-a-color-table-as-grass-color-rules" class="toc">Creating a color table as GRASS color rules</a>
  - <a href="#setting-color-table-for-a-raster-map" class="toc">Setting color table for a raster map</a>
  - <a href="#setting-color-table-for-a-vector-map" class="toc">Setting color table for a vector map</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The *r.colors.cubehelix* module generates a cubehelix color table and assigns it to a given raster map if requested. The color table is generated using *seaborn* Python package. Several parameters are available to control the cubehelix. When option **map** is specified *r.colors.cubehelix* assigns the color rules to the given raster map. The color tables are always stretched based on the range of values of the map

Depending on the use case, it may be advantageous to use the **-d** to discretize the color table into intervals.

## <span id="notes">NOTES</span>

This module depends on *[seaborn](https://seaborn.pydata.org/index.html)* which needs to be installed on your computer. Use your Python package manager (e.g. *pip*) or distribution package manager to install it.

## <span id="examples">EXAMPLES</span>

### <span id="creating-a-color-table-as-grass-color-rules">Creating a color table as GRASS color rules</span>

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

### <span id="setting-color-table-for-a-raster-map">Setting color table for a raster map</span>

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

### <span id="setting-color-table-for-a-vector-map">Setting color table for a vector map</span>

First we create a text file with color rules:

<div class="code">

    r.colors.cubehelix -i rot=0.6 output=cubehelix.txt

</div>

Then we set color table for the vector to the rules stored in a file:

<div class="code">

    v.colors map=points rules=cubehelix.txt

</div>

Color table for 3D raster map can be set in the same way.

## <span id="references">REFERENCES</span>

- Green, D. A., 2011, [*A colour scheme for the display of astronomical intensity images*](https://astron-soc.in/bulletin/11June/289392011.pdf), Bulletin of the Astronomical Society of India, 39, 289.

## <span id="see-also">SEE ALSO</span>

*[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html), [v.colors](https://grass.osgeo.org/grass-stable/manuals/v.colors.html), [r3.colors](https://grass.osgeo.org/grass-stable/manuals/r3.colors.html), [r.cpt2grass](r.cpt2grass.html), [r.colors.matplotlib](r.colors.matplotlib.html)*

seaborn [cubehelix_palette](https://seaborn.pydata.org/generated/seaborn.cubehelix_palette.html) function documentation and an [example](https://seaborn.pydata.org/examples/palette_generation.html)

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU GeoForAll Lab](httpss://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [r.colors.cubehelix source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.colors.cubehelix) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.colors.cubehelix))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
