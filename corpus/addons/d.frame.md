# d.frame

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/display`
> **Language**: make, python. Entry point: `d.frame/d.frame.py`.
> **Status**: local source; not necessarily published online.

Manages display frames on the user's graphics monitor.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Create a new frame if doesn't exist and select
- `-e` Remove all frames, erase the screen and exit
- `-p` Print name of current frame and exit
- `-a` Print names of all frames including 'at' position and exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes | no |  | Frame to be selected or created (if -c flag is given) |
| bottom,top,left,right | double | no | no |  | Implies only when -c or --overwrite flag is given |

## Source map

- `d.explanation.plot/d.explanation.plot.py`: `make_frame@135`, `main@153`
- `d.frame/d.frame.py`: `check_monitor@83`, `read_monitor_file@88`, `check_monitor_file@105`, `write_monitor_file@115`, `erase@128`, `find_frame@142`, `print_frames@152`, `get_frame_name@165`, `calculate_frame@170`, `create_frame@192`, `select_frame@222`, `main@237`
- `d.mon2/d.mon2.py`: `main@76`
- `d.region.grid/d.region.grid.py`: `main@62`
- `d.vect.thematic2/d.vect.thematic2.py`: `cleanup@219`, `subs@230`, `msg@234`, `out@241`, `main@245`

