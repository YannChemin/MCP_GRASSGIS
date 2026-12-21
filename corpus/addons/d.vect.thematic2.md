# d.vect.thematic2

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/display`
> **Language**: make, python. Entry point: `d.vect.thematic2/d.vect.thematic2.py`.
> **Status**: local source; not necessarily published online.

Displays thematic map created from vector features and numeric attributes.

## Interface (from parser directives / C definitions)

Flags:

- `-g` Save thematic map commands to group file for GIS Manager
- `-f` Only draw fills (no outlines) for areas and points

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| themetype | string | yes |  | graduated_colors | Type of thematic display |
| themecalc | string | yes |  | interval | Thematic divisions of data for display |
| breakpoints | string | no |  |  | Separate values by spaces (0 10 20 30 ...) |
| icon | string | no |  | basic/circle | Vector point icon for point data |
| size | double | no |  | 5 | Minimum icon size/line width for graduated points/lines) |
| maxsize | double | no |  | 20 | Maximum icon size/line width for graduated points and lines |
| nint | integer | no |  | 4 | Number of classes for interval theme (integer) |
| colorscheme | string | yes |  | blue-red | Select 'single_color' for graduated point/line display |
| psmap | string | no |  |  | If not set, no psmap instruction files will be created) |
| rgb_column |  |  |  |  | Name of color column to populate RGB values |

## Source map

- `d.explanation.plot/d.explanation.plot.py`: `make_frame@135`, `main@153`
- `d.frame/d.frame.py`: `check_monitor@83`, `read_monitor_file@88`, `check_monitor_file@105`, `write_monitor_file@115`, `erase@128`, `find_frame@142`, `print_frames@152`, `get_frame_name@165`, `calculate_frame@170`, `create_frame@192`, `select_frame@222`, `main@237`
- `d.mon2/d.mon2.py`: `main@76`
- `d.region.grid/d.region.grid.py`: `main@62`
- `d.vect.thematic2/d.vect.thematic2.py`: `cleanup@219`, `subs@230`, `msg@234`, `out@241`, `main@245`

