# v.colors.to.rast

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/v.colors.to.rast`
> **Language**: make, python, shell. Entry point: `v.colors.to.rast.py`.
> **Status**: local source; not necessarily published online.

Sets raster colors to colors from a color_column of a reference vector map.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| map |  | yes |  |  | Name of input land cover raster map |
| referencemap |  | yes |  |  | Needs a column with class information. If a color column is given these colors are written to the raster |
| color_column |  | yes |  |  | Color have to be given in format like r:g:b e.g. 255:255:255 |
| class_column |  | yes |  |  | Takes class information as string or integer |

## Source map

- `v.colors.to.rast.py`: `get_key@63`, `main@73`

## Documentation found in the project

<!-- source: v.colors.to.rast.html -->

## DESCRIPTION

*v.colors.to.rast* sets raster colors to color from **color_column** of **referencemap**.

## EXAMPLE

### Assign color from color column in referencemap

<div class="code">

    v.colors.to.rast referencemap=incora_dortmund_LULC_training_points_color map=classification color_column=color class_column=lulc_int

</div>

## SEE ALSO

*[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html), [v.db.select](https://grass.osgeo.org/grass-stable/manuals/v.db.select.html)*

## AUTHORS

Anika Weinmann and Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

<!-- source: v.colors.to.rast.md -->

## DESCRIPTION

*v.colors.to.rast* sets raster colors to color from **color_column** of
**referencemap**.

## EXAMPLE

### Assign color from color column in referencemap

```sh
v.colors.to.rast referencemap=incora_dortmund_LULC_training_points_color map=classification color_column=color class_column=lulc_int
```

## SEE ALSO

*[r.colors](https://grass.osgeo.org/grass-stable/manuals/r.colors.html),
[v.db.select](https://grass.osgeo.org/grass-stable/manuals/v.db.select.html)*

## AUTHORS

Anika Weinmann and Guido Riembauer,
[mundialis](https://www.mundialis.de/), Germany

