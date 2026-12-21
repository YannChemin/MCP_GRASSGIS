# d.explanation.plot

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/display`
> **Language**: make, python. Entry point: `d.explanation.plot/d.explanation.plot.py`.
> **Status**: local source; not necessarily published online.

Draw a plot of multiple rasters to explain a raster operation for example a + b = c

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| a |  | yes |  |  |  |
| b |  | no |  |  |  |
| c |  | no |  |  |  |
| d |  | no |  |  |  |
| raster_font | string | no |  |  | Font for raster numbers |
| operator_ab | string | no |  |  | Operator between a and b |
| operator_bc | string | no |  |  | Operator between b and c |
| operator_cd | string | no |  |  | Operator between c and d |
| operator_font | string | no |  |  | Font for operators |
| label_a | string | no |  |  | Label above the raster |
| label_b | string | no |  |  | Label above the raster |
| label_c | string | no |  |  | Label above the raster |
| label_d | string | no |  |  | Label above the raster |
| label_font | string | no |  |  | Font for labels |
| label_size | double | no |  |  | Text size for labels |
| bottom | double | no |  |  | Offset from the bottom (percentage) |

## Source map

- `d.explanation.plot/d.explanation.plot.py`: `make_frame@135`, `main@153`
- `d.frame/d.frame.py`: `check_monitor@83`, `read_monitor_file@88`, `check_monitor_file@105`, `write_monitor_file@115`, `erase@128`, `find_frame@142`, `print_frames@152`, `get_frame_name@165`, `calculate_frame@170`, `create_frame@192`, `select_frame@222`, `main@237`
- `d.mon2/d.mon2.py`: `main@76`
- `d.region.grid/d.region.grid.py`: `main@62`
- `d.vect.thematic2/d.vect.thematic2.py`: `cleanup@219`, `subs@230`, `msg@234`, `out@241`, `main@245`

