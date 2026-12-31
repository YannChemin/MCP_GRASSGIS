# d.region.grid

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/display`
> **Language**: make, python. Entry point: `d.region.grid/d.region.grid.py`.
> **Status**: local source; not necessarily published online.

Plots a grid defined by the computational region or by a raster map.

## Interface (from parser directives / C definitions)

Flags:

- `-r` This will not work in cases when region is handled in a special way such as GUI

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| raster |  | no |  |  | Use a raster map |
| width | double | no | no |  | Grid line width |

## Source map

- `d.explanation.plot/d.explanation.plot.py`: `make_frame@135`, `main@153`
- `d.frame/d.frame.py`: `check_monitor@83`, `read_monitor_file@88`, `check_monitor_file@105`, `write_monitor_file@115`, `erase@128`, `find_frame@142`, `print_frames@152`, `get_frame_name@165`, `calculate_frame@170`, `create_frame@192`, `select_frame@222`, `main@237`
- `d.mon2/d.mon2.py`: `main@76`
- `d.region.grid/d.region.grid.py`: `main@62`
- `d.vect.thematic2/d.vect.thematic2.py`: `cleanup@219`, `subs@230`, `msg@234`, `out@241`, `main@245`

