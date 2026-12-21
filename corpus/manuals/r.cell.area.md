<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.cell.area*** - Calculates the area of each raster cell for the computational region

## KEYWORDS

[raster](raster.html), [geometry](topic_geometry.html)

## SYNOPSIS

<div id="name">

**r.cell.area**  

</div>

**r.cell.area --help**  

<div id="synopsis">

**r.cell.area** **output**=*name* **units**=*string* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**output**=*name* **\[required\]**  
Output raster of cell areas

Name of output raster map containing cell areas

**units**=*string* **\[required\]**  
Output units

Units for output cell areas

Options: *m2, km2, ha, acres, mi2*

**m2**: Square meters

**km2**: Square kilometers

**ha**: Hectares

**acres**: Acres

**mi2**: Square miles

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**r.cell.area is deprecated.** Use the built-in `area()` function in *[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)* instead (available since GRASS 7.4). It provides an ellipsoidal cell-area calculation and requires no extra module.

*r.cell.area* computes the area of each raster cell in the current computational region and writes the result to a new raster map. It is now a thin wrapper around the `area()` function in *r.mapcalc* and emits a deprecation warning on every run.

## <span id="notes">NOTES</span>

The `area()` function in *r.mapcalc* returns cell area in square metres using an ellipsoidal model. Multiply by a constant to obtain other units:

| r.cell.area units | Equivalent r.mapcalc expression                |
|-------------------|------------------------------------------------|
| m2                | `r.mapcalc "output = area()"`                  |
| km2               | `r.mapcalc "output = area() * 1e-6"`           |
| ha                | `r.mapcalc "output = area() * 1e-4"`           |
| acres             | `r.mapcalc "output = area() / 4046.8564224"`   |
| mi2               | `r.mapcalc "output = area() / 2589988.110336"` |

## <span id="examples">EXAMPLES</span>

Compute cell area in square metres (recommended, no module needed):

<div class="code">

    r.mapcalc "cell_area_m2 = area()"

</div>

Compute cell area in hectares:

<div class="code">

    r.mapcalc "cell_area_ha = area() * 1e-4"

</div>

Using r.cell.area (deprecated, emits a warning):

<div class="code">

    r.cell.area output=cell_area units=ha

</div>

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html)*

## <span id="author">AUTHOR</span>

Andrew D. Wickert  

## SOURCE CODE

Available at: [r.cell.area source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.cell.area) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.cell.area))

Latest change: Thursday Sep 17 09:20:44 2026 in commit: 5a189aa7e61e459174e3c122c305ca0b7883c462

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
