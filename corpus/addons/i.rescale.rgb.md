# i.rescale.rgb

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/i.rescale.rgb`
> **Language**: make, python. Entry point: `i.rescale.rgb.py`.
> **Status**: local source; not necessarily published online.

Rescales raster values for optimized RGB visualization.

## Interface (from parser directives / C definitions)

Flags:

- `-f` Allow floating point values in output rasters (default is integer)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| red |  |  |  |  | Name raster for red channel |
| green |  |  |  |  | Name raster for green channel |
| blue |  |  |  |  | Name raster for blue channel |
| output |  | yes |  |  | Name of output group |
| lower_percentile | integer |  |  | 2 | Lower percentile for raster reclassification (percent) |
| upper_percentile | integer |  |  | 98 | Upper percentile for raster reclassification (percent) |
| output_range | string |  |  | 0,255 | Output raster value range in format <min,max> |
| suffix | string |  |  | reclassified | Suffix to be added to each reclassified raster (added with underscore) |

## Source map

- `i.rescale.rgb.py`: `cleanup@95`, `main@103`

## Documentation found in the project

<!-- source: i.rescale.rgb.html -->

## DESCRIPTION

*i.rescale.rgb* is a GRASS addon that works similar to [i.colors.enhance](i.colors.enhance.html) but changes and rescales the actual raster values and not the corresponding color table. This is only useful for visualization purposes outside of GRASS GIS. The created group can be used as **r.out.gdal** input parameter for the multi-band export.

## EXAMPLES

Optimize the raster values of three input bands for RGB visualization; enhance contrast by limiting input data to the area between the 2% and 98% percentile:

<div class="code">

    i.rescale.rgb red=red_channel green=green_channel blue=blue_channel output=output_group lower_percentile=2 upper_percentile=98

</div>

In case of export to Byte type with no-data (NULL) values being present, the way to go is rescaling to 0..254 range (rather than the default 0..255 range):

<div class="code">

    i.rescale.rgb red=red_channel green=green_channel blue=blue_channel output=output_group output_range=0,254 lower_percentile=2 upper_percentile=98

</div>

## SEE ALSO

*[r.mapcalc](r.mapcalc.html), [i.colors.enhance](i.colors.enhance.html)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/)

<!-- source: i.rescale.rgb.md -->

## DESCRIPTION

*i.rescale.rgb* is a GRASS addon that works similar to
[i.colors.enhance](i.colors.enhance.md) but changes and rescales the
actual raster values and not the corresponding color table. This is only
useful for visualization purposes outside of GRASS GIS. The created
group can be used as **r.out.gdal** input parameter for the multi-band
export.

## EXAMPLES

Optimize the raster values of three input bands for RGB visualization;
enhance contrast by limiting input data to the area between the 2% and
98% percentile:

```sh
i.rescale.rgb red=red_channel green=green_channel blue=blue_channel output=output_group lower_percentile=2 upper_percentile=98
```

In case of export to Byte type with no-data (NULL) values being present,
the way to go is rescaling to 0..254 range (rather than the default
0..255 range):

```sh
i.rescale.rgb red=red_channel green=green_channel blue=blue_channel output=output_group output_range=0,254 lower_percentile=2 upper_percentile=98
```

## SEE ALSO

*[r.mapcalc](r.mapcalc.md), [i.colors.enhance](i.colors.enhance.md)*

## AUTHOR

Guido Riembauer, [mundialis](https://www.mundialis.de/)

