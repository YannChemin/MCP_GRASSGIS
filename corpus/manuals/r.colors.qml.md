<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.colors.qml*** - Applies GRASS raster colors and category labels from a QGIS .qml style file. Supports paletted and singleband pseudocolor renderers.

## KEYWORDS

[raster](raster.html), [color table](topic_color_table.html), [category](keywords.html#category), [QGIS](keywords.html#QGIS)

## SYNOPSIS

<div id="name">

**r.colors.qml**  

</div>

**r.colors.qml --help**  

<div id="synopsis">

**r.colors.qml** \[-**clnd**\] **map**=*name* **qml**=*name* \[**separator**=*character*\] \[**default_color**=*name*\] \[**null_value**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Apply colors only

**-l**  
Apply labels only

**-n**  
Only print color and category rules to stdout

**-d**  
For singlebandpseudocolor, force discrete (stepped) color rules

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
Raster map to style

**qml**=*name* **\[required\]**  
Input QGIS .qml style file

**separator**=*character*  
Field separator

Field separator for category rules

Default: *tab*

**default_color**=*name*  
Color

Default color (used for out-of-range values when clip is enabled)

Default: *255:255:255*

**null_value**=*float*  
Value(s) to set to NULL

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.colors.qml* applies raster symbology defined in QGIS in a QML style file to the same raster in GRASS. The user provides the QML style file and the raster to which to apply the symbology (color and labels) from that file.

<img src="r_colors_qml.png" data-border="0" width="600" />  
From QGIS through QML to GRASS color table and categories.

QML is a format for storing layer styling in QGIS, including the colors and labels that are defined under symbology. The addon extracts the raster colors and the raster labels and uses these to construct the color table and raster categories in GRASS.

**Singleband Pseudocolor**

- Continuous (Interpolated): Generates a smooth color gradient.
- Discrete: QGIS discrete classes are translated into GRASS "step" rules by duplicating boundary values, creating hard color transitions without gradients.
- Forced Discrete: Users can force a continuous QGIS ramp to be interpreted as discrete steps using the **-d** flag.

**Paletted (Unique Values)**

Treated as an exact mapping. Each unique value in the palette is assigned its specific color and label. Other colors are assigned the default color (white or user-defined).

**Range and Clipping Behavior**

The effective range is determined by the minimum and maximum values defined in the QGIS settings. If undefined, the lowest and highest values found in the color ramp items are used.

By default, for raster values outside the effective range, the color ramp is extended to infinity. I.e., values below the defined minimum inherit the start color, and values above the defined maximum inherit the end color. If clipping is enabled, values outside the effective range are assigned the default color (default: white).

## <span id="note">NOTE</span>

Transparency is silently ignored, as this is not supported by GRASS.

There are many different ways to style a raster in QGIS, and not all combinations have been checked. In case a QML file does not result in the expected styling in GRASS, carefully check your settings first.

Text labels defined in the QGIS symbology are extracted and applied using *r.category*. Any characters in the label that match the output field separator are replaced with a space.

## <span id="examples">EXAMPLES</span>

Apply both colors and labels defined in the landclass96.qml file to the raster layer `landclass96` in GRASS.

<div class="code">

    r.colors.qml map=landclass96 qml=landclass96.qml

</div>

  

## <span id="see-also">SEE ALSO</span>

*[r.category.trim](https://grass.osgeo.org/grass-stable/manuals/addons/r.category.trim.html)*

## <span id="author">AUTHOR</span>

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

## SOURCE CODE

Available at: [r.colors.qml source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.colors.qml) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.colors.qml))

Latest change: Saturday Jan 17 19:11:52 2026 in commit: f9e94e9bae908a4e1f793882f94a0eb5849b6179

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
