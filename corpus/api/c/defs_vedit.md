# vedit - `defs/vedit.h`

23 documented prototypes. Header: `$GISBASE/include/grass/defs/vedit.h`.

## Vedit_add_vertex

```c
int Vedit_add_vertex(struct Map_info *Map, struct ilist *, struct line_pnts *, double)
```

$GISBASE/include/grass/defs/vedit.h:62  def: ~/dev/vector/vedit/vertex.c:187

## Vedit_bulk_labeling

```c
int Vedit_bulk_labeling(struct Map_info *, struct ilist *, double, double, double, double, double, double)
```

$GISBASE/include/grass/defs/vedit.h:68  def: ~/dev/vector/vedit/zbulk.c:30

## Vedit_chtype_lines

```c
int Vedit_chtype_lines(struct Map_info *, struct ilist *)
```

$GISBASE/include/grass/defs/vedit.h:20  def: ~/dev/vector/vedit/chtype.c:27

## Vedit_connect_lines

```c
int Vedit_connect_lines(struct Map_info *, struct ilist *, double)
```

$GISBASE/include/grass/defs/vedit.h:7  def: ~/dev/vector/vedit/break.c:156

## Vedit_copy_lines

```c
int Vedit_copy_lines(struct Map_info *, struct Map_info *, struct ilist *)
```

$GISBASE/include/grass/defs/vedit.h:17  def: ~/dev/vector/vedit/copy.c:25

## Vedit_delete_area

```c
int Vedit_delete_area(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vedit.h:25  def: ~/dev/vector/vedit/delete.c:90

## Vedit_delete_area_centroid

```c
int Vedit_delete_area_centroid(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vedit.h:24  def: ~/dev/vector/vedit/delete.c:62

## Vedit_delete_areas_cat

```c
int Vedit_delete_areas_cat(struct Map_info *, int, int)
```

$GISBASE/include/grass/defs/vedit.h:26  def: ~/dev/vector/vedit/delete.c:137

## Vedit_delete_lines

```c
int Vedit_delete_lines(struct Map_info *, struct ilist *)
```

$GISBASE/include/grass/defs/vedit.h:23  def: ~/dev/vector/vedit/delete.c:27

## Vedit_extend_lines

```c
int Vedit_extend_lines(struct Map_info *, struct ilist *, int, int, double)
```

$GISBASE/include/grass/defs/vedit.h:10  def: ~/dev/vector/vedit/extend.c:66

## Vedit_flip_lines

```c
int Vedit_flip_lines(struct Map_info *, struct ilist *)
```

$GISBASE/include/grass/defs/vedit.h:33  def: ~/dev/vector/vedit/flip.c:23

## Vedit_get_min_distance

```c
double Vedit_get_min_distance(struct line_pnts *, struct line_pnts *, int, int *)
```

$GISBASE/include/grass/defs/vedit.h:29  def: ~/dev/vector/vedit/distance.c:26

## Vedit_merge_lines

```c
int Vedit_merge_lines(struct Map_info *, struct ilist *)
```

$GISBASE/include/grass/defs/vedit.h:36  def: ~/dev/vector/vedit/merge.c:45

## Vedit_modify_cats

```c
int Vedit_modify_cats(struct Map_info *, struct ilist *, int, int, struct cat_list *)
```

$GISBASE/include/grass/defs/vedit.h:13  def: ~/dev/vector/vedit/cats.c:28

## Vedit_move_lines

```c
int Vedit_move_lines(struct Map_info *, struct Map_info **, int, struct ilist *, double, double, double, int, double)
```

$GISBASE/include/grass/defs/vedit.h:39  def: ~/dev/vector/vedit/move.c:29

## Vedit_move_vertex

```c
int Vedit_move_vertex(struct Map_info *, struct Map_info **, int, struct ilist *, struct line_pnts *, double, double, double, double, double, int, int)
```

$GISBASE/include/grass/defs/vedit.h:59  def: ~/dev/vector/vedit/vertex.c:31

## Vedit_remove_vertex

```c
int Vedit_remove_vertex(struct Map_info *, struct ilist *, struct line_pnts *, double)
```

$GISBASE/include/grass/defs/vedit.h:64  def: ~/dev/vector/vedit/vertex.c:274

## Vedit_render_map

```c
struct robject_list *Vedit_render_map(struct Map_info *, struct bound_box *, int, double, double, int, int, double)
```

$GISBASE/include/grass/defs/vedit.h:43  def: ~/dev/vector/vedit/render.c:57

## Vedit_select_by_query

```c
int Vedit_select_by_query(struct Map_info *, int, int, double, int, struct ilist *)
```

$GISBASE/include/grass/defs/vedit.h:47  def: ~/dev/vector/vedit/select.c:42

## Vedit_snap_line

```c
int Vedit_snap_line(struct Map_info *, struct Map_info **, int, int, struct line_pnts *, double, int)
```

$GISBASE/include/grass/defs/vedit.h:53  def: ~/dev/vector/vedit/snap.c:95

## Vedit_snap_lines

```c
int Vedit_snap_lines(struct Map_info *, struct Map_info **, int, struct ilist *, double, int)
```

$GISBASE/include/grass/defs/vedit.h:55  def: ~/dev/vector/vedit/snap.c:168

## Vedit_snap_point

```c
int Vedit_snap_point(struct Map_info *, int, double *, double *, double *, double, int)
```

$GISBASE/include/grass/defs/vedit.h:51  def: ~/dev/vector/vedit/snap.c:26

## Vedit_split_lines

```c
int Vedit_split_lines(struct Map_info *, struct ilist *, struct line_pnts *, double, struct ilist *)
```

$GISBASE/include/grass/defs/vedit.h:5  def: ~/dev/vector/vedit/break.c:30

