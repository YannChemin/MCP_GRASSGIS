# d.rast.multi

> **Provenance**: community: nested folder (local repo (not necessarily online)) - `/home/yann/dev/community/mundialis/d_rast_multi`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Name of raster map(s) to be displayed

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| bgcolor |  |  |  |  | List of categories or values to be displayed |

## Source map

- `display.c`: `display@15`, `cell_draw@40`, `mask_raster_array@82`
- `main.c`: `main@37`, `parse_catlist@126`, `parse_vallist@158`, `parse_mask_rule@190`, `parse_d_mask_rule@221`
- `mask.c`: `init_mask_rules@7`, `init_d_mask_rules@13`, `add_mask_rule@19`, `add_d_mask_rule@32`, `mask_cell_array@45`, `mask_d_cell_array@59`, `mask_select@73`, `mask_d_select@89`, `mask_match_interval@105`, `mask_match_d_interval@116`

## Documentation found in the project

<!-- source: d.rast.multi.html -->

## DESCRIPTION

*d.rast.multi* displays multiple raster maps in the active display frame on the graphics monitor.

## EXAMPLE

Display raster map "elevation":

<div class="code">

    d.rast.multi map=Landsat5_ndvi_1,Landsat5_ndvi_2

</div>

Display raster maps "Landsat5_ndvi_1,Landsat5_ndvi_2" but only values between 0 and 0.5:

<div class="code">

    d.rast map=Landsat5_ndvi_1,Landsat5_ndvi_2 values=0-0.5

</div>

Display raster maps "Landsat5_ndvi_1,Landsat5_ndvi_2" but only categories 0.1 and 0.2:

<div class="code">

    d.rast map=Landsat5_ndvi_1,Landsat5_ndvi_2 values=0.1,0.2

</div>

## SEE ALSO

*[d.rast](d.rast.html), [d.rast.arrow](d.rast.arrow.html), [d.rast.num](d.rast.num.html), [d.rast.leg](d.rast.leg.html), [d.legend](d.legend.html), [d.mon](d.mon.html), [d.erase](d.erase.html), [d.vect](d.vect.html)*

*[wxGUI](wxGUI.html)*

## AUTHOR

James Westervelt, U.S. Army Construction Engineering Research Laboratory

<!-- source: d.rast.multi.md -->

## DESCRIPTION

*d.rast.multi* displays multiple raster maps in the active display frame
on the graphics monitor.

## EXAMPLE

Display raster map "elevation":

```sh
d.rast.multi map=Landsat5_ndvi_1,Landsat5_ndvi_2
```

Display raster maps "Landsat5_ndvi_1,Landsat5_ndvi_2" but only values
between 0 and 0.5:

```sh
d.rast map=Landsat5_ndvi_1,Landsat5_ndvi_2 values=0-0.5
```

Display raster maps "Landsat5_ndvi_1,Landsat5_ndvi_2" but only
categories 0.1 and 0.2:

```sh
d.rast map=Landsat5_ndvi_1,Landsat5_ndvi_2 values=0.1,0.2
```

## SEE ALSO

*[d.rast](d.rast.md), [d.rast.arrow](d.rast.arrow.md),
[d.rast.num](d.rast.num.md), [d.rast.leg](d.rast.leg.md),
[d.legend](d.legend.md), [d.mon](d.mon.md), [d.erase](d.erase.md),
[d.vect](d.vect.md)*

*[wxGUI](wxGUI.md)*

## AUTHOR

James Westervelt, U.S. Army Construction Engineering Research Laboratory

