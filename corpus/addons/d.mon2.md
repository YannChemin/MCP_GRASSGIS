# d.mon2

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/display`
> **Language**: make, python. Entry point: `d.mon2/d.mon2.py`.
> **Status**: local source; not necessarily published online.

Starts a graphics display monitor which can be controlled from the command line.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Use the Cario driver to render images
- `-b` output Bourne shell code to set up display
- `-d` output DOS code to set up display

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| width | integer |  |  | 800 | Width for display monitor if not set by GRASS_RENDER_WIDTH |
| height | integer |  |  | 600 | Height for display monitor if not set by GRASS_RENDER_HEIGHT |
| handler | string |  |  | wximgview | Window program to use |
| tempfile | string | no |  |  | Name and location of temp file |
| percent | integer |  |  | 10 | Percentage of CPU time to use |
| color | string |  |  | white | Background color, either a standard GRASS color or R:G:B triplet (separated by colons) |

## Source map

- `d.explanation.plot/d.explanation.plot.py`: `make_frame@135`, `main@153`
- `d.frame/d.frame.py`: `check_monitor@83`, `read_monitor_file@88`, `check_monitor_file@105`, `write_monitor_file@115`, `erase@128`, `find_frame@142`, `print_frames@152`, `get_frame_name@165`, `calculate_frame@170`, `create_frame@192`, `select_frame@222`, `main@237`
- `d.mon2/d.mon2.py`: `main@76`
- `d.region.grid/d.region.grid.py`: `main@62`
- `d.vect.thematic2/d.vect.thematic2.py`: `cleanup@219`, `subs@230`, `msg@234`, `out@241`, `main@245`

