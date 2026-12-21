<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.convergence*** - Calculate convergence index.

## KEYWORDS

[raster](raster.html), [terrain](topic_terrain.html)

## SYNOPSIS

<div id="name">

**r.convergence**  

</div>

**r.convergence --help**  

<div id="synopsis">

**r.convergence** \[-**cs**\] **input**=*name* **output**=*name* **window**=*integer* **weights**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Use circular window (default: square)

**-s**  
Add slope convergence (radically slows down calculation time)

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

**input**=*name* **\[required\]**  
Digital elevation model map

**output**=*name* **\[required\]**  
Output convergence index map

**window**=*integer* **\[required\]**  
Window size

Default: *3*

**weights**=*string* **\[required\]**  
Method for reducing the impact of the cell due to distance

Options: *standard, inverse, power, square, gentle*

Default: *standard*

</div>

<div class="toc">

#### Table of contents

- <a href="#options" class="toc">OPTIONS</a>
- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#how-convergence-index-is-calculated-(3-x-3-window):" class="toc">How convergence index is calculated (3 x 3 window):</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="options">OPTIONS</span>

**-s**  
Increase convergence if slope value is high. Slope parameter radically slows down computation time, especially if the window parameter is high. If slope is used, a slope modifier is used according to the formula: sin(current)\*sin(target) + cos(current)\*cos(target). If the slope of current and target cells are equal, this modifier's value will be 1. The modifier is applied with the formula: acos(cos(convergence) \* modifier)

**-c**  
Use circular window instead of square (default)

**input**  
Digital elevation model. Data can be of any type and any projection. To calculate relief convergence, *r.convergence* uses real distances which is recalculated into cell distance, according formula:  
`distance_between_current_cell_and_target_cell/distance_between_current_cell_and_nearest_neighbour_cell.` It is important if convergence is calculated for large areas in Lat/Lon projection.

**weights**  
Parameter describing the reduction of the impact of the cell due to its distance, where distance in cells:

- **standard:** no decay
- **inverse:** distance modifier is calculated as 1/x
- **power:** distance modifier is calculated as 1/(x\*x)
- **power:** distance modifier is calculated as 1/(x\*x)
- **gentle:** distance modifier is calculated as 1/((1-x)/(1+x))

**window**  
Window size. Must be odd. For now there are no limits in window size. *r.convergence* uses the window size instead of classical radius for compatibility with other GRASS GIS commands.

**output**  
Map of convergence index. The values ranges from -100 (max divergent, real peaks and ridges) by 0 (planar areas) to 100 (max convergent, real pits and channels). Classical convergence index presented with degrees (-90 to 90)

## <span id="description">DESCRIPTION</span>

### <span id="how-convergence-index-is-calculated-(3-x-3-window):">How convergence index is calculated (3 x 3 window):</span>

<div align="center" style="margin: 10px">

[![Illustrations of convergence index values. For divergent case, index is -100. For convergent case, index is +100. For planar case, index is 0.](conv.png)](conv.png)  
*Figure 1: Convergence index for maximum divergence, maximum convergence, and planar*

</div>

Convergence index is a terrain parameter which shows the structure of the relief as a set of convergent areas (channels) and divergent areas (ridges). It represents the agreement of aspect direction of surrounding cells with the theoretical matrix direction. Convergence index is mean (or weighted mean if weights are used) aspect difference between real aspect and theoretical maximum divergent direction matrix representing ideal peak (see figure) minus 90 degrees. So if there is maximum agreement with divergent matrix the convergence index is (0 - 90) \* 10/9 = -100. If there is ideal sink (maximum convergence) the convergence index is (180 -90) \* 10/9 = 100. Slope and aspect are calculated internally with the same formula as in *r.slope.aspect*. Convergence index is very useful for analysis of lineaments especially represented by ridges or channel systems as well as valley recognition tool.

## <span id="see-also">SEE ALSO</span>

*[r.slope.aspect](https://grass.osgeo.org/grass-stable/manuals/r.slope.aspect.html), [r.param.scale](https://grass.osgeo.org/grass-stable/manuals/r.param.scale.html), [r.neighbors](https://grass.osgeo.org/grass-stable/manuals/r.neighbors.html),*

## <span id="references">REFERENCES</span>

Claps, P., Fiorentino, M., Oliveto, G., (1994), *Informational entropy of fractal river networks*, Journal of Hydrology, 187(1-2), 145-156 .

Bauer J., Rohdenburg H., Bork H.-R., (1985), Ein Digitales Reliefmodell als Vorraussetzung fuer ein deterministisches Modell der Wasser- und Stoff-Fluesse, *IN: Bork, H.-R., Rohdenburg, H., Landschaftsgenese und Landschaftsoekologie, Parameteraufbereitung fuer deterministische Gebiets-Wassermodelle, Grundlagenarbeiten zu Analyse von Agrar-Oekosystemen*, 1-15.

Böhner J., Blaschke T., Montanarella, L. (eds.) (2008). SAGA Seconds Out. Hamburger Beiträge zur Physischen Geographie und Landschaftsökologie, 19: 113 s.

## <span id="author">AUTHOR</span>

Jarek Jasiewicz

## SOURCE CODE

Available at: [r.convergence source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.convergence) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.convergence))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
