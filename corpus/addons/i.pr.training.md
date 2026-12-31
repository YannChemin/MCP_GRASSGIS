# i.pr.training

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.pr/i.pr.training`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Module to generate the training samples for use in i.pr.* modules. 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| map |  |  |  |  |  |
| vis_map |  |  |  |  | Raster map for visualization. |
| training |  |  |  |  | Name of the output file containing the training raster maps.\n\t\tIf  |
| vector |  |  |  |  | Name of the vector points map containing labelled  |
| rows |  |  |  |  | Number of rows (required odd) of the training samples. |
| cols |  |  |  |  | Number of columns (required odd) of the training samples. |
| class |  |  |  |  | Numerical label to be attached to the training examples.\n\t\tOption  |

## Source map

- `conv.c`: `view_to_col@2`, `view_to_row@7`, `col_to_view@12`, `row_to_view@17`, `northing_to_row@34`, `easting_to_col@39`, `from_screen_to_geo@44`
- `graphics.c`: `makeview@6`, `Init_graphics2@43`, `Init_graphics@86`, `Outline_box@129`, `Text_width@138`, `Uparrow@159`, `Downarrow@168`, `exit_button@261`, `info_button@274`
- `main.c`: `main@12`
- `mouse.c`: `Mouse_pointer@4`
- `points.c`: `display_one_point@5`, `dot@16`, `point_in_view@34`, `rectangle@45`, `point@54`
- `sites.c`: `read_points_from_file@6`
- `title.c`: `display_title@5`
- `view.c`: `In_view@31`, `Erase_view@37`, `magnification@43`
- `write_map.c`: `write_map@7`

