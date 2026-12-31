# r.colors.qml

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.colors.qml`
> **Language**: make, python. Entry point: `r.colors.qml.py`.
> **Status**: local source; not necessarily published online.

Applies GRASS raster colors and category labels from a QGIS .qml style file. Supports paletted and singleband pseudocolor renderers.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Apply colors only
- `-l` Apply labels only
- `-n` Only print color and category rules to stdout
- `-d` For singlebandpseudocolor, force discrete (stepped) color rules

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| map |  | yes |  |  | Raster map to style |
| qml |  | yes |  |  | Input QGIS .qml style file |
| separator |  |  |  | tab | Field separator for category rules |
| default_color | string | no |  | 255:255:255 | Default color (used for out-of-range values when clip is enabled) |
| null_value | double | no |  |  | Value(s) to set to NULL |

## Source map

- `r.colors.qml.py`: `_strip_ns@82`, `_try_float@87`, `_hex_to_rgb@95`, `parse_color_string@108`, `get_separator_char@119`, `clean_label@132`, `interpolate_rgb@140`, `get_discrete_color_for_val@176`, `parse_qml@189`, `generate_rules@270`, `main@359`

## Documentation found in the project

<!-- source: r.colors.qml.html -->

## DESCRIPTION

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

## NOTE

Transparency is silently ignored, as this is not supported by GRASS.

There are many different ways to style a raster in QGIS, and not all combinations have been checked. In case a QML file does not result in the expected styling in GRASS, carefully check your settings first.

Text labels defined in the QGIS symbology are extracted and applied using *r.category*. Any characters in the label that match the output field separator are replaced with a space.

## EXAMPLES

Apply both colors and labels defined in the landclass96.qml file to the raster layer `landclass96` in GRASS.

<div class="code">

    r.colors.qml map=landclass96 qml=landclass96.qml

</div>

  

## SEE ALSO

*[r.category.trim](https://grass.osgeo.org/grass-stable/manuals/addons/r.category.trim.html)*

## AUTHOR

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl), [Innovative Biomonitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/), [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

<!-- source: r.colors.qml.md -->

## DESCRIPTION

*r.colors.qml* applies raster symbology defined in QGIS in a QML style file to
the same raster in GRASS. The user provides the QML style file and the raster to
which to apply the symbology (color and labels) from that file.

![From QGIS through QML to GRASS color table and categories](r_colors_qml.png)

QML is a format for storing layer styling in QGIS, including the colors and
labels that are defined under symbology. The addon extracts the raster colors
and the raster labels and uses these to construct the color table and raster
categories in GRASS.

### Singleband Pseudocolor

- Continuous (Interpolated): Generates a smooth color gradient.
- Discrete: QGIS discrete classes are translated into GRASS "step" rules by
  duplicating boundary values, creating hard color transitions without
  gradients.
- Forced Discrete: Users can force a continuous QGIS ramp to be interpreted as
  discrete steps using the **-d** flag.

### Paletted (Unique Values)

Treated as an exact mapping. Each unique value in the palette is assigned its
specific color and label. Other colors are assigned the default color (white or
user-defined).

### Range and Clipping Behavior

The effective range is determined by the minimum and maximum values defined in
the QGIS settings. If undefined, the lowest and highest values found in the
color ramp items are used.

By default, for raster values outside the effective range, the color ramp is
extended to infinity. I.e., values below the defined minimum inherit the start
color, and values above the defined maximum inherit the end color. If clipping
is enabled, values outside the effective range are assigned the default color
(default: white).

## NOTE

Transparency is silently ignored, as this is not supported by GRASS.

There are many different ways to style a raster in QGIS, and not all
combinations have been checked. In case a QML file does not result in the
expected styling in GRASS, carefully check your settings first.

Text labels defined in the QGIS symbology are extracted and applied using
*r.category*. Any characters in the label that match the output field separator
are replaced with a space.

## EXAMPLES

Apply both colors and labels defined in the landclass96.qml file to the raster
layer **landclass96** in GRASS.

```sh
r.colors.qml map=landclass96 qml=landclass96.qml
```

## SEE ALSO

*[r.category.trim](https://grass.osgeo.org/grass-stable/manuals/addons/r.category.trim.html)*

## AUTHOR

[Paulo van Breugel](https://ecodiv.earth), [HAS green academy](https://has.nl),
[Innovative Biomonitoring research
group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/),
[Climate-robust Landscapes research
group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/)

