<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.colors.toqml*** - Exports GRASS raster colors and category labels to a QGIS .qml style file. Optionally exports the raster to GeoTIFF with the same basename.

## KEYWORDS

[raster](raster.html), [color table](topic_color_table.html), [category](keywords.html#category), [QGIS](keywords.html#QGIS)

## SYNOPSIS

<div id="name">

**r.colors.toqml**  

</div>

**r.colors.toqml --help**  

<div id="synopsis">

**r.colors.toqml** \[-**rdc**\] **map**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Export raster as GeoTIFF

Export the raster to GeoTIFF with the same basename as the QML

**-d**  
Force discrete/paletted style

For CELL: force 'Paletted' (unique values) even if no categories exist. For FCELL/DCELL: force 'SinglebandPseudocolor' with DISCRETE interpolation (bins).

**-c**  
Force continuous/linear style

Force 'SinglebandPseudocolor' with LINEAR interpolation. If CELL map has categories, they are ignored.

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

**map**=*name* **\[required\]**  
Input GRASS raster map

**output**=*name* **\[required\]**  
Output QGIS .qml style file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.colors.toqml* exports raster symbology defined in GRASS GIS to a QGIS QML style file. The addon reads the GRASS raster color table and, where applicable, raster category labels, and writes a QML file that can be used to style the raster in QGIS.

Optionally, the raster itself can be exported simultaneously to GeoTIFF, using the same basename as the QML file. As long as the two files are kept in the same folder, opening the GeoTIFF in QGIS will automatically apply the style.

<img src="r_colors_toqml.png" data-border="0" width="600" />  
From GRASS through QML to QGIS raster symbology.

The addon supports **Categorical rasters** (CELL with categories), exported as paletted QGIS renderers, and **Continuous rasters** (FCELL/DCELL), exported as singleband pseudocolor renderers with interpolated or discrete color ramps.

For categorical rasters, only categories actually present in the current computational region and MASK are included in the QML file.

## <span id="note">NOTE</span>

Percentage-based color rules are not supported and cause the module to fail. such rules are relative to the raster range in GRASS and cannot be faithfully represented in a QGIS QML style, which requires absolute numeric breakpoints.

## <span id="known-issues">KNOWN ISSUES</span>

Continuous range vs. breakpoints: for continuous rasters, the QML range is derived from the numeric color-rule breakpoints. If the raster range in a given region is narrower than the color table domain, QGIS will still show the full ramp domain defined by the breakpoints.

Category subset in current region: for categorical rasters, the exported palette is filtered to categories present in the current region/MASK. If you want a palette for the full raster extent, set the computational region to the full raster before running the module.

## <span id="examples">EXAMPLES</span>

Export the color table and category labels of a categorical raster to a QML file:

<div class="code">

    r.colors.toqml map=landclass96 output=landclass96.qml

</div>

  

Export a continuous raster color table to QML and export the corresponding raster to GeoTIFF:

<div class="code">

    r.colors.toqml -r map=cfactor output=cfactor.qml

</div>

  

Force a discrete color ramp for a continuous raster:

<div class="code">

    r.colors.toqml -r map=cfactor output=cfactor.qml discrete=yes

</div>

  

## <span id="see-also">SEE ALSO</span>

*[r.colors.out](https://grass.osgeo.org/grass-stable/manuals/r.colors.out.html)*

## <span id="author">AUTHOR</span>

[Paulo van Breugel](https://ecodiv.earth),[HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [r.colors.toqml source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.colors.toqml) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.colors.toqml))

Latest change: Monday Jan 19 23:04:27 2026 in commit: 619af32fc64428e3548aedba6eee30397693435e

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
