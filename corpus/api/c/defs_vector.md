# lib/vector - `defs/vector.h`

424 documented prototypes. Header: `$GISBASE/include/grass/defs/vector.h`.

## RTreeSearch2

```c
int RTreeSearch2(struct RTree *, struct RTree_Rect *, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:640  def: ~/dev/vector/Vlib/rtree_search.c:38

## V1_close_nat

```c
int V1_close_nat(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:541  def: ~/dev/vector/Vlib/close_nat.c:32

## V1_close_ogr

```c
int V1_close_ogr(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:542  def: ~/dev/vector/Vlib/close_ogr.c:31

## V1_close_pg

```c
int V1_close_pg(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:543  def: ~/dev/vector/Vlib/close_pg.c:37

## V1_delete_line_nat

```c
int V1_delete_line_nat(struct Map_info *, off_t)
```

$GISBASE/include/grass/defs/vector.h:572  def: ~/dev/vector/Vlib/write_nat.c:246

## V1_delete_line_ogr

```c
int V1_delete_line_ogr(struct Map_info *, off_t)
```

$GISBASE/include/grass/defs/vector.h:573  def: ~/dev/vector/Vlib/write_ogr.c:106

## V1_delete_line_pg

```c
int V1_delete_line_pg(struct Map_info *, off_t)
```

$GISBASE/include/grass/defs/vector.h:574  def: ~/dev/vector/Vlib/write_pg.c:323

## V1_open_new_nat

```c
int V1_open_new_nat(struct Map_info *, const char *, int)
```

$GISBASE/include/grass/defs/vector.h:532  def: ~/dev/vector/Vlib/open_nat.c:95

## V1_open_new_ogr

```c
int V1_open_new_ogr(struct Map_info *, const char *, int)
```

$GISBASE/include/grass/defs/vector.h:533  def: ~/dev/vector/Vlib/open_ogr.c:167

## V1_open_new_pg

```c
int V1_open_new_pg(struct Map_info *, const char *, int)
```

$GISBASE/include/grass/defs/vector.h:534  def: ~/dev/vector/Vlib/open_pg.c:224

## V1_open_old_nat

```c
int V1_open_old_nat(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:527  def: ~/dev/vector/Vlib/open_nat.c:38

## V1_open_old_ogr

```c
int V1_open_old_ogr(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:528  def: ~/dev/vector/Vlib/open_ogr.c:39

## V1_open_old_pg

```c
int V1_open_old_pg(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:529  def: ~/dev/vector/Vlib/open_pg.c:71

## V1_read_line_nat

```c
int V1_read_line_nat(struct Map_info *, struct line_pnts *, struct line_cats *, off_t)
```

$GISBASE/include/grass/defs/vector.h:548  def: ~/dev/vector/Vlib/read_nat.c:41

## V1_read_line_ogr

```c
int V1_read_line_ogr(struct Map_info *, struct line_pnts *, struct line_cats *, off_t)
```

$GISBASE/include/grass/defs/vector.h:550  def: ~/dev/vector/Vlib/read_ogr.c:165

## V1_read_line_pg

```c
int V1_read_line_pg(struct Map_info *, struct line_pnts *, struct line_cats *, off_t)
```

$GISBASE/include/grass/defs/vector.h:552  def: ~/dev/vector/Vlib/read_pg.c:243

## V1_read_next_line_nat

```c
int V1_read_next_line_nat(struct Map_info *, struct line_pnts *, struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:560  def: ~/dev/vector/Vlib/read_nat.c:69

## V1_read_next_line_ogr

```c
int V1_read_next_line_ogr(struct Map_info *, struct line_pnts *, struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:562  def: ~/dev/vector/Vlib/read_ogr.c:45

## V1_read_next_line_pg

```c
int V1_read_next_line_pg(struct Map_info *, struct line_pnts *, struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:564  def: ~/dev/vector/Vlib/read_pg.c:86

## V1_restore_line_nat

```c
int V1_restore_line_nat(struct Map_info *, off_t, off_t)
```

$GISBASE/include/grass/defs/vector.h:578  def: ~/dev/vector/Vlib/write_nat.c:348

## V1_rewind_nat

```c
int V1_rewind_nat(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:535  def: ~/dev/vector/Vlib/rewind_nat.c:25

## V1_rewind_ogr

```c
int V1_rewind_ogr(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:536  def: ~/dev/vector/Vlib/rewind_ogr.c:28

## V1_rewind_pg

```c
int V1_rewind_pg(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:537  def: ~/dev/vector/Vlib/rewind_pg.c:32

## V1_rewrite_line_nat

```c
off_t V1_rewrite_line_nat(struct Map_info *, off_t, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:592  def: ~/dev/vector/Vlib/write_nat.c:103

## V1_rewrite_line_ogr

```c
off_t V1_rewrite_line_ogr(struct Map_info *, off_t, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:594  def: ~/dev/vector/Vlib/write_ogr.c:81

## V1_rewrite_line_pg

```c
off_t V1_rewrite_line_pg(struct Map_info *, off_t, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:596  def: ~/dev/vector/Vlib/write_pg.c:189

## V1_write_line_nat

```c
off_t V1_write_line_nat(struct Map_info *, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:580  def: ~/dev/vector/Vlib/write_nat.c:43

## V1_write_line_ogr

```c
off_t V1_write_line_ogr(struct Map_info *, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:582  def: ~/dev/vector/Vlib/write_ogr.c:60

## V1_write_line_pg

```c
off_t V1_write_line_pg(struct Map_info *, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:584  def: ~/dev/vector/Vlib/write_pg.c:108

## V2_close_ogr

```c
int V2_close_ogr(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:544  def: ~/dev/vector/Vlib/close_ogr.c:81

## V2_close_pg

```c
int V2_close_pg(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:545  def: ~/dev/vector/Vlib/close_pg.c:114

## V2_delete_line_nat

```c
int V2_delete_line_nat(struct Map_info *, off_t)
```

$GISBASE/include/grass/defs/vector.h:575  def: ~/dev/vector/Vlib/write_nat.c:288

## V2_delete_line_pg

```c
int V2_delete_line_pg(struct Map_info *, off_t)
```

$GISBASE/include/grass/defs/vector.h:577  def: ~/dev/vector/Vlib/write_pg.c:386

## V2_delete_line_sfa

```c
int V2_delete_line_sfa(struct Map_info *, off_t)
```

$GISBASE/include/grass/defs/vector.h:576  def: ~/dev/vector/Vlib/write_sfa.c:180

## V2_open_old_ogr

```c
int V2_open_old_ogr(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:530  def: ~/dev/vector/Vlib/open_ogr.c:136

## V2_open_old_pg

```c
int V2_open_old_pg(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:531  def: ~/dev/vector/Vlib/open_pg.c:164

## V2_read_line_nat

```c
int V2_read_line_nat(struct Map_info *, struct line_pnts *, struct line_cats *, int)
```

$GISBASE/include/grass/defs/vector.h:554  def: ~/dev/vector/Vlib/read_nat.c:135

## V2_read_line_pg

```c
int V2_read_line_pg(struct Map_info *, struct line_pnts *, struct line_cats *, int)
```

$GISBASE/include/grass/defs/vector.h:558  def: ~/dev/vector/Vlib/read_pg.c:326

## V2_read_line_sfa

```c
int V2_read_line_sfa(struct Map_info *, struct line_pnts *, struct line_cats *, int)
```

$GISBASE/include/grass/defs/vector.h:556  def: ~/dev/vector/Vlib/read_sfa.c:38

## V2_read_next_line_nat

```c
int V2_read_next_line_nat(struct Map_info *, struct line_pnts *, struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:566  def: ~/dev/vector/Vlib/read_nat.c:177

## V2_read_next_line_ogr

```c
int V2_read_next_line_ogr(struct Map_info *, struct line_pnts *, struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:568  def: ~/dev/vector/Vlib/read_ogr.c:66

## V2_read_next_line_pg

```c
int V2_read_next_line_pg(struct Map_info *, struct line_pnts *, struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:570  def: ~/dev/vector/Vlib/read_pg.c:117

## V2_restore_line_nat

```c
int V2_restore_line_nat(struct Map_info *, off_t, off_t)
```

$GISBASE/include/grass/defs/vector.h:579  def: ~/dev/vector/Vlib/write_nat.c:396

## V2_rewind_nat

```c
int V2_rewind_nat(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:538  def: ~/dev/vector/Vlib/rewind_nat.c:38

## V2_rewind_ogr

```c
int V2_rewind_ogr(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:539  def: ~/dev/vector/Vlib/rewind_ogr.c:52

## V2_rewind_pg

```c
int V2_rewind_pg(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:540  def: ~/dev/vector/Vlib/rewind_pg.c:68

## V2_rewrite_line_nat

```c
off_t V2_rewrite_line_nat(struct Map_info *, off_t, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:598  def: ~/dev/vector/Vlib/write_nat.c:159

## V2_rewrite_line_pg

```c
off_t V2_rewrite_line_pg(struct Map_info *, off_t, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:602  def: ~/dev/vector/Vlib/write_pg.c:228

## V2_rewrite_line_sfa

```c
off_t V2_rewrite_line_sfa(struct Map_info *, off_t, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:600  def: ~/dev/vector/Vlib/write_sfa.c:144

## V2_write_line_nat

```c
off_t V2_write_line_nat(struct Map_info *, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:586  def: ~/dev/vector/Vlib/write_nat.c:65

## V2_write_line_pg

```c
off_t V2_write_line_pg(struct Map_info *, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:590  def: ~/dev/vector/Vlib/write_pg.c:151

## V2_write_line_sfa

```c
off_t V2_write_line_sfa(struct Map_info *, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:588  def: ~/dev/vector/Vlib/write_sfa.c:49

## V__map_overlap

```c
int V__map_overlap(struct Map_info *, double, double, double, double)
```

$GISBASE/include/grass/defs/vector.h:225  def: ~/dev/vector/Vlib/overlap.c:26

## Vect__build_downgrade

```c
void Vect__build_downgrade(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:607  def: ~/dev/vector/Vlib/build.c:765

## Vect__build_sfa

```c
int Vect__build_sfa(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:608  def: ~/dev/vector/Vlib/build_sfa.c:697

## Vect__init_head

```c
void Vect__init_head(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:507  def: ~/dev/vector/Vlib/init_head.c:27

## Vect__intersect_line_with_poly

```c
int Vect__intersect_line_with_poly(const struct line_pnts *, double, struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:351

## Vect__read_head

```c
int Vect__read_head(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:526  def: ~/dev/vector/Vlib/header.c:118

## Vect__write_head

```c
int Vect__write_head(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:525  def: ~/dev/vector/Vlib/header.c:77

## Vect_add_dblink

```c
int Vect_add_dblink(struct dblinks *, int, const char *, const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:92  def: ~/dev/vector/Vlib/field.c:278

## Vect_append_point

```c
int Vect_append_point(struct line_pnts *, double, double, double)
```

$GISBASE/include/grass/defs/vector.h:11  def: ~/dev/vector/Vlib/line.c:146

## Vect_append_points

```c
int Vect_append_points(struct line_pnts *, const struct line_pnts *, int)
```

$GISBASE/include/grass/defs/vector.h:12  def: ~/dev/vector/Vlib/line.c:333

## Vect_area_alive

```c
int Vect_area_alive(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:280  def: ~/dev/vector/Vlib/read.c:245

## Vect_area_buffer2

```c
void Vect_area_buffer2(struct Map_info *, int, double, double, double, int, int, double, struct line_pnts **, struct line_pnts ***, int *)
```

$GISBASE/include/grass/defs/vector.h:49  def: ~/dev/vector/Vlib/buffer2.c:1075

## Vect_array_to_cat_list

```c
int Vect_array_to_cat_list(const int *, int, struct cat_list *)
```

$GISBASE/include/grass/defs/vector.h:75  def: ~/dev/vector/Vlib/cats.c:444

## Vect_attach_centroids

```c
int Vect_attach_centroids(struct Map_info *, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:615  def: ~/dev/vector/Vlib/build.c:496

## Vect_attach_isle

```c
int Vect_attach_isle(struct Map_info *, int, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:613  def: ~/dev/vector/Vlib/build.c:376

## Vect_attach_isles

```c
int Vect_attach_isles(struct Map_info *, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:614  def: ~/dev/vector/Vlib/build.c:418

## Vect_box_clip

```c
int Vect_box_clip(double *, double *, double *, double *, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:141  def: ~/dev/vector/Vlib/box.c:158

## Vect_box_copy

```c
int Vect_box_copy(struct bound_box *, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:139  def: ~/dev/vector/Vlib/box.c:97

## Vect_box_extend

```c
int Vect_box_extend(struct bound_box *, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:140  def: ~/dev/vector/Vlib/box.c:118

## Vect_box_overlap

```c
int Vect_box_overlap(const struct bound_box *, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:138  def: ~/dev/vector/Vlib/box.c:78

## Vect_boxlist_append

```c
int Vect_boxlist_append(struct boxlist *, int, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:127  def: ~/dev/vector/Vlib/list.c:284

## Vect_boxlist_append_boxlist

```c
int Vect_boxlist_append_boxlist(struct boxlist *, const struct boxlist *)
```

$GISBASE/include/grass/defs/vector.h:128  def: ~/dev/vector/Vlib/list.c:327

## Vect_boxlist_delete

```c
int Vect_boxlist_delete(struct boxlist *, int)
```

$GISBASE/include/grass/defs/vector.h:129  def: ~/dev/vector/Vlib/list.c:359

## Vect_boxlist_delete_boxlist

```c
int Vect_boxlist_delete_boxlist(struct boxlist *, const struct boxlist *)
```

$GISBASE/include/grass/defs/vector.h:130  def: ~/dev/vector/Vlib/list.c:391

## Vect_break_lines

```c
void Vect_break_lines(struct Map_info *, int, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:367  def: ~/dev/vector/Vlib/break_lines.c:29

## Vect_break_lines_list

```c
int Vect_break_lines_list(struct Map_info *, struct ilist *, struct ilist *, int, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:368  def: ~/dev/vector/Vlib/break_lines.c:58

## Vect_break_polygons

```c
void Vect_break_polygons(struct Map_info *, int, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:374  def: ~/dev/vector/Vlib/break_polygons.c:716

## Vect_build

```c
int Vect_build(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:247  def: ~/dev/vector/Vlib/build.c:577

## Vect_build_line_area

```c
int Vect_build_line_area(struct Map_info *, int, int)
```

$GISBASE/include/grass/defs/vector.h:611  def: ~/dev/vector/Vlib/build.c:70

## Vect_build_nat

```c
int Vect_build_nat(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:606  def: ~/dev/vector/Vlib/build_nat.c:32

## Vect_build_ogr

```c
int Vect_build_ogr(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:609  def: ~/dev/vector/Vlib/build_ogr.c:45

## Vect_build_partial

```c
int Vect_build_partial(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:250  def: ~/dev/vector/Vlib/build.c:855

## Vect_build_pg

```c
int Vect_build_pg(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:610  def: ~/dev/vector/Vlib/build_pg.c:61

## Vect_build_sidx

```c
int Vect_build_sidx(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:519  def: ~/dev/vector/Vlib/build.c:1222

## Vect_build_sidx_from_topo

```c
int Vect_build_sidx_from_topo(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:518  def: ~/dev/vector/Vlib/build.c:1242

## Vect_cat_del

```c
int Vect_cat_del(struct line_cats *, int)
```

$GISBASE/include/grass/defs/vector.h:59  def: ~/dev/vector/Vlib/cats.c:220

## Vect_cat_get

```c
int Vect_cat_get(const struct line_cats *, int, int *)
```

$GISBASE/include/grass/defs/vector.h:58  def: ~/dev/vector/Vlib/cats.c:154

## Vect_cat_in_array

```c
int Vect_cat_in_array(int, const int *, int)
```

$GISBASE/include/grass/defs/vector.h:62  def: ~/dev/vector/Vlib/cats.c:710

## Vect_cat_in_cat_list

```c
int Vect_cat_in_cat_list(int, const struct cat_list *)
```

$GISBASE/include/grass/defs/vector.h:77  def: ~/dev/vector/Vlib/cats.c:544

## Vect_cat_list_to_array

```c
int Vect_cat_list_to_array(const struct cat_list *, int **, int *)
```

$GISBASE/include/grass/defs/vector.h:76  def: ~/dev/vector/Vlib/cats.c:487

## Vect_cat_set

```c
int Vect_cat_set(struct line_cats *, int, int)
```

$GISBASE/include/grass/defs/vector.h:57  def: ~/dev/vector/Vlib/cats.c:101

## Vect_cats_in_constraint

```c
int Vect_cats_in_constraint(struct line_cats *, int, struct cat_list *)
```

$GISBASE/include/grass/defs/vector.h:70  def: ~/dev/vector/Vlib/cats.c:671

## Vect_cats_set_constraint

```c
struct cat_list *Vect_cats_set_constraint(struct Map_info *, int, char *, char *)
```

$GISBASE/include/grass/defs/vector.h:68  def: ~/dev/vector/Vlib/cats.c:566

## Vect_check_dblink

```c
int Vect_check_dblink(const struct dblinks *, int, const char *)
```

$GISBASE/include/grass/defs/vector.h:94  def: ~/dev/vector/Vlib/field.c:245

## Vect_check_input_output_name

```c
int Vect_check_input_output_name(const char *, const char *, int)
```

$GISBASE/include/grass/defs/vector.h:230  def: ~/dev/vector/Vlib/legal_vname.c:89

## Vect_check_line_breaks

```c
int Vect_check_line_breaks(struct Map_info *, int, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:370  def: ~/dev/vector/Vlib/break_lines.c:77

## Vect_check_line_breaks_list

```c
int Vect_check_line_breaks_list(struct Map_info *, struct ilist *, struct ilist *, int, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:371  def: ~/dev/vector/Vlib/break_lines.c:100

## Vect_chtype_bridges

```c
void Vect_chtype_bridges(struct Map_info *, struct Map_info *, int *, int *)
```

$GISBASE/include/grass/defs/vector.h:387  def: ~/dev/vector/Vlib/bridges.c:65

## Vect_chtype_dangles

```c
void Vect_chtype_dangles(struct Map_info *, double, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:384  def: ~/dev/vector/Vlib/dangles.c:72

## Vect_cidx_dump

```c
int Vect_cidx_dump(struct Map_info *, FILE *)
```

$GISBASE/include/grass/defs/vector.h:160  def: ~/dev/vector/Vlib/cindex.c:418

## Vect_cidx_find_all

```c
void Vect_cidx_find_all(struct Map_info *, int, int, int, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:159  def: ~/dev/vector/Vlib/cindex.c:371

## Vect_cidx_find_next

```c
int Vect_cidx_find_next(struct Map_info *, int, int, int, int, int *, int *)
```

$GISBASE/include/grass/defs/vector.h:158  def: ~/dev/vector/Vlib/cindex.c:325

## Vect_cidx_get_cat_by_index

```c
int Vect_cidx_get_cat_by_index(struct Map_info *, int, int, int *, int *, int *)
```

$GISBASE/include/grass/defs/vector.h:155  def: ~/dev/vector/Vlib/cindex.c:260

## Vect_cidx_get_field_index

```c
int Vect_cidx_get_field_index(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:148  def: ~/dev/vector/Vlib/cindex.c:113

## Vect_cidx_get_field_number

```c
int Vect_cidx_get_field_number(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:147  def: ~/dev/vector/Vlib/cindex.c:96

## Vect_cidx_get_num_cats_by_index

```c
int Vect_cidx_get_num_cats_by_index(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:150  def: ~/dev/vector/Vlib/cindex.c:159

## Vect_cidx_get_num_fields

```c
int Vect_cidx_get_num_fields(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:146  def: ~/dev/vector/Vlib/cindex.c:79

## Vect_cidx_get_num_types_by_index

```c
int Vect_cidx_get_num_types_by_index(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:151  def: ~/dev/vector/Vlib/cindex.c:178

## Vect_cidx_get_num_unique_cats_by_index

```c
int Vect_cidx_get_num_unique_cats_by_index(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:149  def: ~/dev/vector/Vlib/cindex.c:142

## Vect_cidx_get_type_count

```c
int Vect_cidx_get_type_count(struct Map_info *, int, int)
```

$GISBASE/include/grass/defs/vector.h:154  def: ~/dev/vector/Vlib/cindex.c:221

## Vect_cidx_get_type_count_by_index

```c
int Vect_cidx_get_type_count_by_index(struct Map_info *, int, int, int *, int *)
```

$GISBASE/include/grass/defs/vector.h:152  def: ~/dev/vector/Vlib/cindex.c:198

## Vect_cidx_get_unique_cats_by_index

```c
int Vect_cidx_get_unique_cats_by_index(struct Map_info *, int, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:157  def: ~/dev/vector/Vlib/cindex.c:286

## Vect_cidx_open

```c
int Vect_cidx_open(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:162  def: ~/dev/vector/Vlib/cindex.c:521

## Vect_cidx_save

```c
int Vect_cidx_save(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:161  def: ~/dev/vector/Vlib/cindex.c:476

## Vect_clean_small_angles_at_nodes

```c
int Vect_clean_small_angles_at_nodes(struct Map_info *, int, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:390  def: ~/dev/vector/Vlib/clean_nodes.c:31

## Vect_close

```c
int Vect_close(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:257  def: ~/dev/vector/Vlib/close.c:63

## Vect_coor_info

```c
int Vect_coor_info(struct Map_info *, struct Coor_info *)
```

$GISBASE/include/grass/defs/vector.h:510  def: ~/dev/vector/Vlib/open.c:991

## Vect_copy

```c
int Vect_copy(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:443  def: ~/dev/vector/Vlib/map.c:123

## Vect_copy_head_data

```c
int Vect_copy_head_data(struct Map_info *, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:246  def: ~/dev/vector/Vlib/init_head.c:75

## Vect_copy_map_dblinks

```c
void Vect_copy_map_dblinks(struct Map_info *, struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:98  def: ~/dev/vector/Vlib/field.c:198

## Vect_copy_map_lines

```c
int Vect_copy_map_lines(struct Map_info *, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:441  def: ~/dev/vector/Vlib/copy.c:61

## Vect_copy_map_lines_field

```c
int Vect_copy_map_lines_field(struct Map_info *, int, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:442  def: ~/dev/vector/Vlib/copy.c:79

## Vect_copy_pnts_to_xyz

```c
int Vect_copy_pnts_to_xyz(const struct line_pnts *, double *, double *, double *, int *)
```

$GISBASE/include/grass/defs/vector.h:23  def: ~/dev/vector/Vlib/line.c:378

## Vect_copy_table

```c
int Vect_copy_table(struct Map_info *, struct Map_info *, int, int, const char *, int)
```

$GISBASE/include/grass/defs/vector.h:445  def: ~/dev/vector/Vlib/copy.c:684

## Vect_copy_table_by_cat_list

```c
int Vect_copy_table_by_cat_list(struct Map_info *, struct Map_info *, int, int, const char *, int, const struct cat_list *)
```

$GISBASE/include/grass/defs/vector.h:447  def: ~/dev/vector/Vlib/copy.c:708

## Vect_copy_table_by_cats

```c
int Vect_copy_table_by_cats(struct Map_info *, struct Map_info *, int, int, const char *, int, int *, int)
```

$GISBASE/include/grass/defs/vector.h:449  def: ~/dev/vector/Vlib/copy.c:748

## Vect_copy_tables

```c
int Vect_copy_tables(struct Map_info *, struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:451  def: ~/dev/vector/Vlib/copy.c:630

## Vect_copy_xyz_to_pnts

```c
int Vect_copy_xyz_to_pnts(struct line_pnts *, const double *, const double *, const double *, int)
```

$GISBASE/include/grass/defs/vector.h:21  def: ~/dev/vector/Vlib/line.c:97

## Vect_default_field_info

```c
struct field_info *Vect_default_field_info(struct Map_info *, int, const char *, int)
```

$GISBASE/include/grass/defs/vector.h:102  def: ~/dev/vector/Vlib/field.c:351

## Vect_delete

```c
int Vect_delete(const char *)
```

$GISBASE/include/grass/defs/vector.h:452  def: ~/dev/vector/Vlib/map.c:365

## Vect_delete_line

```c
int Vect_delete_line(struct Map_info *, off_t)
```

$GISBASE/include/grass/defs/vector.h:269  def: ~/dev/vector/Vlib/write.c:246

## Vect_destroy_boxlist

```c
void Vect_destroy_boxlist(struct boxlist *)
```

$GISBASE/include/grass/defs/vector.h:133  def: ~/dev/vector/Vlib/list.c:261

## Vect_destroy_cat_list

```c
void Vect_destroy_cat_list(struct cat_list *)
```

$GISBASE/include/grass/defs/vector.h:78  def: ~/dev/vector/Vlib/cats.c:325

## Vect_destroy_cats_struct

```c
void Vect_destroy_cats_struct(struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:64  def: ~/dev/vector/Vlib/cats.c:77

## Vect_destroy_field_info

```c
void Vect_destroy_field_info(struct field_info *)
```

$GISBASE/include/grass/defs/vector.h:113  def: ~/dev/vector/Vlib/field.c:626

## Vect_destroy_line_struct

```c
void Vect_destroy_line_struct(struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:26  def: ~/dev/vector/Vlib/line.c:75

## Vect_destroy_list

```c
void Vect_destroy_list(struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:123  def: ~/dev/vector/Vlib/list.c:66

## Vect_destroy_map_struct

```c
void Vect_destroy_map_struct(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:166  def: ~/dev/vector/Vlib/map.c:59

## Vect_fidx_dump

```c
int Vect_fidx_dump(struct Map_info *, FILE *)
```

$GISBASE/include/grass/defs/vector.h:522  def: ~/dev/vector/Vlib/build_sfa.c:743

## Vect_field_cat_del

```c
int Vect_field_cat_del(struct line_cats *, int, int)
```

$GISBASE/include/grass/defs/vector.h:60  def: ~/dev/vector/Vlib/cats.c:255

## Vect_field_cat_get

```c
int Vect_field_cat_get(const struct line_cats *, int, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:61  def: ~/dev/vector/Vlib/cats.c:190

## Vect_find_area

```c
int Vect_find_area(struct Map_info *, double, double)
```

$GISBASE/include/grass/defs/vector.h:335  def: ~/dev/vector/Vlib/find.c:256

## Vect_find_island

```c
int Vect_find_island(struct Map_info *, double, double)
```

$GISBASE/include/grass/defs/vector.h:336  def: ~/dev/vector/Vlib/find.c:362

## Vect_find_line

```c
int Vect_find_line(struct Map_info *, double, double, double, int, double, int, int)
```

$GISBASE/include/grass/defs/vector.h:331  def: ~/dev/vector/Vlib/find.c:124

## Vect_find_line_list

```c
int Vect_find_line_list(struct Map_info *, double, double, double, int, double, int, const struct ilist *, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:333  def: ~/dev/vector/Vlib/find.c:157

## Vect_find_node

```c
int Vect_find_node(struct Map_info *, double, double, double, double, int)
```

$GISBASE/include/grass/defs/vector.h:330  def: ~/dev/vector/Vlib/find.c:54

## Vect_find_poly_centroid

```c
int Vect_find_poly_centroid(const struct line_pnts *, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:347  def: ~/dev/vector/Vlib/poly.c:383

## Vect_find_poly_centroid_cog

```c
int Vect_find_poly_centroid_cog(const struct line_pnts *, const struct line_pnts **, int, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:348  def: ~/dev/vector/Vlib/poly.c:437

## Vect_get_area_area

```c
double Vect_get_area_area(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:296  def: ~/dev/vector/Vlib/area.c:372

## Vect_get_area_boundaries

```c
int Vect_get_area_boundaries(struct Map_info *, int, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:297  def: ~/dev/vector/Vlib/area.c:137

## Vect_get_area_box

```c
int Vect_get_area_box(struct Map_info *, int, struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:222  def: ~/dev/vector/Vlib/box.c:296

## Vect_get_area_cat

```c
int Vect_get_area_cat(struct Map_info *, int, int)
```

$GISBASE/include/grass/defs/vector.h:66  def: ~/dev/vector/Vlib/area.c:447

## Vect_get_area_cats

```c
int Vect_get_area_cats(struct Map_info *, int, struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:65  def: ~/dev/vector/Vlib/area.c:420

## Vect_get_area_centroid

```c
int Vect_get_area_centroid(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:292  def: ~/dev/vector/Vlib/area.c:108

## Vect_get_area_isle

```c
int Vect_get_area_isle(struct Map_info *, int, int)
```

$GISBASE/include/grass/defs/vector.h:294  def: ~/dev/vector/Vlib/area.c:234

## Vect_get_area_num_isles

```c
int Vect_get_area_num_isles(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:293  def: ~/dev/vector/Vlib/area.c:206

## Vect_get_area_perimeter

```c
double Vect_get_area_perimeter(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:295  def: ~/dev/vector/Vlib/area.c:287

## Vect_get_area_points

```c
int Vect_get_area_points(struct Map_info *, int, struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:291  def: ~/dev/vector/Vlib/area.c:35

## Vect_get_area_points_geos

```c
GEOSCoordSequence *Vect_get_area_points_geos(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:622  def: ~/dev/vector/Vlib/geos.c:409

## Vect_get_built

```c
int Vect_get_built(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:249  def: ~/dev/vector/Vlib/build.c:751

## Vect_get_centroid_area

```c
int Vect_get_centroid_area(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:303  def: ~/dev/vector/Vlib/level_two.c:428

## Vect_get_column_names

```c
const char *Vect_get_column_names(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:110  def: ~/dev/vector/Vlib/dbcolumns.c:35

## Vect_get_column_names_types

```c
const char *Vect_get_column_names_types(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:112  def: ~/dev/vector/Vlib/dbcolumns.c:161

## Vect_get_column_types

```c
const char *Vect_get_column_types(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:111  def: ~/dev/vector/Vlib/dbcolumns.c:97

## Vect_get_comment

```c
const char *Vect_get_comment(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:192  def: ~/dev/vector/Vlib/header.c:458

## Vect_get_constraint_box

```c
int Vect_get_constraint_box(struct Map_info *, struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:202  def: ~/dev/vector/Vlib/constraint.c:77

## Vect_get_date

```c
const char *Vect_get_date(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:184  def: ~/dev/vector/Vlib/header.c:319

## Vect_get_dblink

```c
struct field_info *Vect_get_dblink(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:104  def: ~/dev/vector/Vlib/field.c:468

## Vect_get_field

```c
struct field_info *Vect_get_field(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:105  def: ~/dev/vector/Vlib/field.c:508

## Vect_get_field2

```c
struct field_info *Vect_get_field2(struct Map_info *, const char *)
```

$GISBASE/include/grass/defs/vector.h:107  def: ~/dev/vector/Vlib/field.c:564

## Vect_get_field_by_name

```c
struct field_info *Vect_get_field_by_name(struct Map_info *, const char *)
```

$GISBASE/include/grass/defs/vector.h:106  def: ~/dev/vector/Vlib/field.c:534

## Vect_get_field_number

```c
int Vect_get_field_number(struct Map_info *, const char *)
```

$GISBASE/include/grass/defs/vector.h:108  def: ~/dev/vector/Vlib/field.c:601

## Vect_get_finfo

```c
const struct Format_info *Vect_get_finfo(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:178  def: ~/dev/vector/Vlib/header_finfo.c:207

## Vect_get_finfo_dsn_name

```c
const char *Vect_get_finfo_dsn_name(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:174  def: ~/dev/vector/Vlib/header_finfo.c:35

## Vect_get_finfo_format_info

```c
const char *Vect_get_finfo_format_info(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:176  def: ~/dev/vector/Vlib/header_finfo.c:102

## Vect_get_finfo_geometry_type

```c
const char *Vect_get_finfo_geometry_type(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:177  def: ~/dev/vector/Vlib/header_finfo.c:129

## Vect_get_finfo_layer_name

```c
char *Vect_get_finfo_layer_name(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:175  def: ~/dev/vector/Vlib/header_finfo.c:69

## Vect_get_finfo_topology_info

```c
int Vect_get_finfo_topology_info(struct Map_info *, char **, char **, int *)
```

$GISBASE/include/grass/defs/vector.h:179  def: ~/dev/vector/Vlib/header_finfo.c:230

## Vect_get_full_name

```c
const char *Vect_get_full_name(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:173  def: ~/dev/vector/Vlib/header.c:222

## Vect_get_isle_area

```c
int Vect_get_isle_area(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:300  def: ~/dev/vector/Vlib/area.c:261

## Vect_get_isle_boundaries

```c
int Vect_get_isle_boundaries(struct Map_info *, int, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:301  def: ~/dev/vector/Vlib/area.c:173

## Vect_get_isle_box

```c
int Vect_get_isle_box(struct Map_info *, int, struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:223  def: ~/dev/vector/Vlib/box.c:341

## Vect_get_isle_points

```c
int Vect_get_isle_points(struct Map_info *, int, struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:299  def: ~/dev/vector/Vlib/area.c:66

## Vect_get_isle_points_geos

```c
GEOSCoordSequence *Vect_get_isle_points_geos(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:623  def: ~/dev/vector/Vlib/geos.c:440

## Vect_get_line_areas

```c
int Vect_get_line_areas(struct Map_info *, int, int *, int *)
```

$GISBASE/include/grass/defs/vector.h:283  def: ~/dev/vector/Vlib/level_two.c:345

## Vect_get_line_box

```c
int Vect_get_line_box(struct Map_info *, int, struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:221  def: ~/dev/vector/Vlib/box.c:231

## Vect_get_line_cat

```c
int Vect_get_line_cat(struct Map_info *, int, int)
```

$GISBASE/include/grass/defs/vector.h:67  def: ~/dev/vector/Vlib/line.c:927

## Vect_get_line_nodes

```c
int Vect_get_line_nodes(struct Map_info *, int, int *, int *)
```

$GISBASE/include/grass/defs/vector.h:282  def: ~/dev/vector/Vlib/level_two.c:302

## Vect_get_line_offset

```c
off_t Vect_get_line_offset(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:284  def: ~/dev/vector/Vlib/read.c:295

## Vect_get_line_type

```c
int Vect_get_line_type(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:211  def: ~/dev/vector/Vlib/level_two.c:252

## Vect_get_map_box

```c
int Vect_get_map_box(struct Map_info *, struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:224  def: ~/dev/vector/Vlib/box.c:384

## Vect_get_map_box1

```c
int Vect_get_map_box1(struct Map_info *, struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:208  def: ~/dev/vector/Vlib/box.c:409

## Vect_get_map_date

```c
const char *Vect_get_map_date(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:190  def: ~/dev/vector/Vlib/header.c:403

## Vect_get_map_name

```c
const char *Vect_get_map_name(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:188  def: ~/dev/vector/Vlib/header.c:375

## Vect_get_mapset

```c
const char *Vect_get_mapset(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:172  def: ~/dev/vector/Vlib/header.c:205

## Vect_get_name

```c
const char *Vect_get_name(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:171  def: ~/dev/vector/Vlib/header.c:193

## Vect_get_next_line_id

```c
int Vect_get_next_line_id(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:262  def: ~/dev/vector/Vlib/read.c:83

## Vect_get_node_coor

```c
int Vect_get_node_coor(struct Map_info *, int, double *, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:286  def: ~/dev/vector/Vlib/level_two.c:272

## Vect_get_node_line

```c
int Vect_get_node_line(struct Map_info *, int, int)
```

$GISBASE/include/grass/defs/vector.h:288  def: ~/dev/vector/Vlib/level_two.c:395

## Vect_get_node_line_angle

```c
float Vect_get_node_line_angle(struct Map_info *, int, int)
```

$GISBASE/include/grass/defs/vector.h:289  def: ~/dev/vector/Vlib/level_two.c:411

## Vect_get_node_n_lines

```c
int Vect_get_node_n_lines(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:287  def: ~/dev/vector/Vlib/level_two.c:379

## Vect_get_num_areas

```c
plus_t Vect_get_num_areas(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:215  def: ~/dev/vector/Vlib/level_two.c:85

## Vect_get_num_dblinks

```c
int Vect_get_num_dblinks(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:272  def: ~/dev/vector/Vlib/level_two.c:157

## Vect_get_num_faces

```c
plus_t Vect_get_num_faces(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:216  def: ~/dev/vector/Vlib/level_two.c:109

## Vect_get_num_holes

```c
plus_t Vect_get_num_holes(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:220  def: ~/dev/vector/Vlib/level_two.c:145

## Vect_get_num_islands

```c
plus_t Vect_get_num_islands(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:219  def: ~/dev/vector/Vlib/level_two.c:133

## Vect_get_num_kernels

```c
plus_t Vect_get_num_kernels(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:217  def: ~/dev/vector/Vlib/level_two.c:97

## Vect_get_num_line_points

```c
int Vect_get_num_line_points(const struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:17  def: ~/dev/vector/Vlib/line.c:265

## Vect_get_num_lines

```c
plus_t Vect_get_num_lines(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:214  def: ~/dev/vector/Vlib/level_two.c:73

## Vect_get_num_nodes

```c
plus_t Vect_get_num_nodes(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:212  def: ~/dev/vector/Vlib/level_two.c:32

## Vect_get_num_primitives

```c
plus_t Vect_get_num_primitives(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:213  def: ~/dev/vector/Vlib/level_two.c:45

## Vect_get_num_updated_lines

```c
int Vect_get_num_updated_lines(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:306  def: ~/dev/vector/Vlib/level_two.c:173

## Vect_get_num_updated_nodes

```c
int Vect_get_num_updated_nodes(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:309  def: ~/dev/vector/Vlib/level_two.c:217

## Vect_get_num_volumes

```c
plus_t Vect_get_num_volumes(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:218  def: ~/dev/vector/Vlib/level_two.c:121

## Vect_get_organization

```c
const char *Vect_get_organization(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:182  def: ~/dev/vector/Vlib/header.c:288

## Vect_get_person

```c
const char *Vect_get_person(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:186  def: ~/dev/vector/Vlib/header.c:347

## Vect_get_point_in_area

```c
int Vect_get_point_in_area(struct Map_info *, int, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:353  def: ~/dev/vector/Vlib/poly.c:59

## Vect_get_point_in_poly

```c
int Vect_get_point_in_poly(const struct line_pnts *, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:354  def: ~/dev/vector/Vlib/poly.c:236

## Vect_get_point_in_poly_isl

```c
int Vect_get_point_in_poly_isl(const struct line_pnts *, const struct line_pnts **, int, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:355  def: ~/dev/vector/Vlib/poly.c:545

## Vect_get_proj

```c
int Vect_get_proj(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:197  def: ~/dev/vector/Vlib/header.c:524

## Vect_get_proj_name

```c
const char *Vect_get_proj_name(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:199  def: ~/dev/vector/Vlib/header.c:540

## Vect_get_scale

```c
int Vect_get_scale(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:194  def: ~/dev/vector/Vlib/header.c:430

## Vect_get_thresh

```c
double Vect_get_thresh(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:201  def: ~/dev/vector/Vlib/header.c:589

## Vect_get_updated_line

```c
int Vect_get_updated_line(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:307  def: ~/dev/vector/Vlib/level_two.c:189

## Vect_get_updated_line_offset

```c
off_t Vect_get_updated_line_offset(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:308  def: ~/dev/vector/Vlib/level_two.c:205

## Vect_get_updated_node

```c
int Vect_get_updated_node(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:310  def: ~/dev/vector/Vlib/level_two.c:239

## Vect_get_zone

```c
int Vect_get_zone(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:196  def: ~/dev/vector/Vlib/header.c:486

## Vect_graph_add_edge

```c
void Vect_graph_add_edge(dglGraph_s *, int, int, double, int)
```

$GISBASE/include/grass/defs/vector.h:404  def: ~/dev/vector/Vlib/graph.c:122

## Vect_graph_build

```c
void Vect_graph_build(dglGraph_s *)
```

$GISBASE/include/grass/defs/vector.h:403  def: ~/dev/vector/Vlib/graph.c:96

## Vect_graph_init

```c
void Vect_graph_init(dglGraph_s *, int)
```

$GISBASE/include/grass/defs/vector.h:402  def: ~/dev/vector/Vlib/graph.c:70

## Vect_graph_set_node_costs

```c
void Vect_graph_set_node_costs(dglGraph_s *, int, double)
```

$GISBASE/include/grass/defs/vector.h:405  def: ~/dev/vector/Vlib/graph.c:152

## Vect_graph_shortest_path

```c
int Vect_graph_shortest_path(dglGraph_s *, int, int, struct ilist *, double *)
```

$GISBASE/include/grass/defs/vector.h:406  def: ~/dev/vector/Vlib/graph.c:181

## Vect_hist_command

```c
int Vect_hist_command(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:315  def: ~/dev/vector/Vlib/hist.c:27

## Vect_hist_copy

```c
int Vect_hist_copy(struct Map_info *, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:317  def: ~/dev/vector/Vlib/hist.c:129

## Vect_hist_read

```c
char *Vect_hist_read(char *, int, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:319  def: ~/dev/vector/Vlib/hist.c:88

## Vect_hist_rewind

```c
void Vect_hist_rewind(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:318  def: ~/dev/vector/Vlib/hist.c:112

## Vect_hist_write

```c
int Vect_hist_write(struct Map_info *, const char *)
```

$GISBASE/include/grass/defs/vector.h:316  def: ~/dev/vector/Vlib/hist.c:63

## Vect_is_3d

```c
int Vect_is_3d(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:180  def: ~/dev/vector/Vlib/header.c:260

## Vect_isle_alive

```c
int Vect_isle_alive(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:281  def: ~/dev/vector/Vlib/read.c:269

## Vect_isle_find_area

```c
int Vect_isle_find_area(struct Map_info *, int, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:612  def: ~/dev/vector/Vlib/build.c:170

## Vect_legal_filename

```c
int Vect_legal_filename(const char *)
```

$GISBASE/include/grass/defs/vector.h:231  def: ~/dev/vector/Vlib/legal_vname.c:29

## Vect_level

```c
int Vect_level(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:205  def: ~/dev/vector/Vlib/level.c:27

## Vect_line_alive

```c
int Vect_line_alive(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:278  def: ~/dev/vector/Vlib/read.c:197

## Vect_line_box

```c
void Vect_line_box(const struct line_pnts *, struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:39  def: ~/dev/vector/Vlib/line.c:886

## Vect_line_buffer

```c
void Vect_line_buffer(const struct line_pnts *, double, double, struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:44  def: ~/dev/vector/Vlib/buffer.c:377

## Vect_line_buffer2

```c
void Vect_line_buffer2(const struct line_pnts *, double, double, double, int, int, double, struct line_pnts **, struct line_pnts ***, int *)
```

$GISBASE/include/grass/defs/vector.h:46  def: ~/dev/vector/Vlib/buffer2.c:1010

## Vect_line_check_duplicate

```c
int Vect_line_check_duplicate(const struct line_pnts *, const struct line_pnts *, int)
```

$GISBASE/include/grass/defs/vector.h:376  def: ~/dev/vector/Vlib/remove_duplicates.c:217

## Vect_line_check_intersection

```c
int Vect_line_check_intersection(struct line_pnts *, struct line_pnts *, int)
```

$GISBASE/include/grass/defs/vector.h:465  def: ~/dev/vector/Vlib/intersect.c:1466

## Vect_line_check_intersection2

```c
int Vect_line_check_intersection2(struct line_pnts *, struct line_pnts *, int)
```

$GISBASE/include/grass/defs/vector.h:466  def: ~/dev/vector/Vlib/intersect2.c:1540

## Vect_line_delete_point

```c
int Vect_line_delete_point(struct line_pnts *, int)
```

$GISBASE/include/grass/defs/vector.h:14  def: ~/dev/vector/Vlib/line.c:208

## Vect_line_distance

```c
int Vect_line_distance(const struct line_pnts *, double, double, double, int, double *, double *, double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:33  def: ~/dev/vector/Vlib/line.c:646

## Vect_line_geodesic_distance

```c
int Vect_line_geodesic_distance(const struct line_pnts *, double, double, double, int, double *, double *, double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:36  def: ~/dev/vector/Vlib/line.c:749

## Vect_line_geodesic_length

```c
double Vect_line_geodesic_length(const struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:32  def: ~/dev/vector/Vlib/line.c:600

## Vect_line_get_intersections

```c
int Vect_line_get_intersections(struct line_pnts *, struct line_pnts *, struct line_pnts *, int)
```

$GISBASE/include/grass/defs/vector.h:467  def: ~/dev/vector/Vlib/intersect.c:1489

## Vect_line_get_intersections2

```c
int Vect_line_get_intersections2(struct line_pnts *, struct line_pnts *, struct line_pnts *, int)
```

$GISBASE/include/grass/defs/vector.h:469  def: ~/dev/vector/Vlib/intersect2.c:1562

## Vect_line_get_point

```c
int Vect_line_get_point(const struct line_pnts *, int, double *, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:15  def: ~/dev/vector/Vlib/line.c:242

## Vect_line_insert_point

```c
int Vect_line_insert_point(struct line_pnts *, int, double, double, double)
```

$GISBASE/include/grass/defs/vector.h:13  def: ~/dev/vector/Vlib/line.c:174

## Vect_line_intersection

```c
int Vect_line_intersection(struct line_pnts *, struct line_pnts *, struct bound_box *, struct bound_box *, struct line_pnts ***, struct line_pnts ***, int *, int *, int)
```

$GISBASE/include/grass/defs/vector.h:457  def: ~/dev/vector/Vlib/intersect.c:660

## Vect_line_intersection2

```c
int Vect_line_intersection2(struct line_pnts *, struct line_pnts *, struct bound_box *, struct bound_box *, struct line_pnts ***, struct line_pnts ***, int *, int *, int)
```

$GISBASE/include/grass/defs/vector.h:461  def: ~/dev/vector/Vlib/intersect2.c:675

## Vect_line_length

```c
double Vect_line_length(const struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:31  def: ~/dev/vector/Vlib/line.c:573

## Vect_line_parallel

```c
void Vect_line_parallel(struct line_pnts *, double, double, int, struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:40  def: ~/dev/vector/Vlib/buffer.c:349

## Vect_line_parallel2

```c
void Vect_line_parallel2(struct line_pnts *, double, double, double, int, int, double, struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:42  def: ~/dev/vector/Vlib/buffer2.c:1192

## Vect_line_prune

```c
int Vect_line_prune(struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:18  def: ~/dev/vector/Vlib/line.c:277

## Vect_line_prune_thresh

```c
int Vect_line_prune_thresh(struct line_pnts *, double)
```

$GISBASE/include/grass/defs/vector.h:19  def: ~/dev/vector/Vlib/line.c:307

## Vect_line_reverse

```c
void Vect_line_reverse(struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:20  def: ~/dev/vector/Vlib/line.c:896

## Vect_line_segment

```c
int Vect_line_segment(const struct line_pnts *, double, double, struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:29  def: ~/dev/vector/Vlib/line.c:515

## Vect_line_to_geos

```c
GEOSGeometry *Vect_line_to_geos(const struct line_pnts *, int, int)
```

$GISBASE/include/grass/defs/vector.h:620  def: ~/dev/vector/Vlib/geos.c:135

## Vect_line_to_wkb

```c
unsigned char *Vect_line_to_wkb(const struct line_pnts *, int, int, size_t *)
```

$GISBASE/include/grass/defs/vector.h:626  def: ~/dev/vector/Vlib/geos_to_wktb.c:220

## Vect_line_to_wkt

```c
char *Vect_line_to_wkt(const struct line_pnts *, int, bool)
```

$GISBASE/include/grass/defs/vector.h:624  def: ~/dev/vector/Vlib/geos_to_wktb.c:256

## Vect_line_to_wkt2

```c
char *Vect_line_to_wkt2(const struct line_pnts *, int, bool, bool)
```

$GISBASE/include/grass/defs/vector.h:625  def: ~/dev/vector/Vlib/geos_to_wktb.c:282

## Vect_list_append

```c
int Vect_list_append(struct ilist *, int)
```

$GISBASE/include/grass/defs/vector.h:117  def: ~/dev/vector/Vlib/list.c:86

## Vect_list_append_list

```c
int Vect_list_append_list(struct ilist *, const struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:118  def: ~/dev/vector/Vlib/list.c:120

## Vect_list_delete

```c
int Vect_list_delete(struct ilist *, int)
```

$GISBASE/include/grass/defs/vector.h:119  def: ~/dev/vector/Vlib/list.c:142

## Vect_list_delete_list

```c
int Vect_list_delete_list(struct ilist *, const struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:120  def: ~/dev/vector/Vlib/list.c:171

## Vect_map_add_dblink

```c
int Vect_map_add_dblink(struct Map_info *, int, const char *, const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:95  def: ~/dev/vector/Vlib/field.c:113

## Vect_map_check_dblink

```c
int Vect_map_check_dblink(struct Map_info *, int, const char *)
```

$GISBASE/include/grass/defs/vector.h:99  def: ~/dev/vector/Vlib/field.c:230

## Vect_map_del_dblink

```c
int Vect_map_del_dblink(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:97  def: ~/dev/vector/Vlib/field.c:153

## Vect_maptype

```c
int Vect_maptype(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:512  def: ~/dev/vector/Vlib/open.c:1085

## Vect_maptype_info

```c
const char *Vect_maptype_info(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:511  def: ~/dev/vector/Vlib/open.c:1049

## Vect_merge_lines

```c
int Vect_merge_lines(struct Map_info *, int, int *, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:373  def: ~/dev/vector/Vlib/merge_lines.c:74

## Vect_net_build_graph

```c
int Vect_net_build_graph(struct Map_info *, int, int, int, const char *, const char *, const char *, int, int)
```

$GISBASE/include/grass/defs/vector.h:409  def: ~/dev/vector/Vlib/net_build.c:701

## Vect_net_get_graph

```c
dglGraph_s *Vect_net_get_graph(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:418  def: ~/dev/vector/Vlib/net_analyze.c:394

## Vect_net_get_line_cost

```c
int Vect_net_get_line_cost(struct Map_info *, int, int, double *)
```

$GISBASE/include/grass/defs/vector.h:419  def: ~/dev/vector/Vlib/net_analyze.c:411

## Vect_net_get_node_cost

```c
int Vect_net_get_node_cost(struct Map_info *, int, double *)
```

$GISBASE/include/grass/defs/vector.h:420  def: ~/dev/vector/Vlib/net_analyze.c:465

## Vect_net_nearest_nodes

```c
int Vect_net_nearest_nodes(struct Map_info *, double, double, double, int, double, int *, int *, int *, double *, double *, struct line_pnts *, struct line_pnts *, double *)
```

$GISBASE/include/grass/defs/vector.h:421  def: ~/dev/vector/Vlib/net_analyze.c:501

## Vect_net_shortest_path

```c
int Vect_net_shortest_path(struct Map_info *, int, int, struct ilist *, double *)
```

$GISBASE/include/grass/defs/vector.h:414  def: ~/dev/vector/Vlib/net_analyze.c:377

## Vect_net_shortest_path_coor

```c
int Vect_net_shortest_path_coor(struct Map_info *, double, double, double, double, double, double, double, double, double *, struct line_pnts *, struct ilist *, struct ilist *, struct line_pnts *, struct line_pnts *, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:424  def: ~/dev/vector/Vlib/net_analyze.c:1018

## Vect_net_ttb_build_graph

```c
int Vect_net_ttb_build_graph(struct Map_info *, int, int, int, int, int, const char *, const char *, const char *, int, int)
```

$GISBASE/include/grass/defs/vector.h:411  def: ~/dev/vector/Vlib/net_build.c:46

## Vect_net_ttb_shortest_path

```c
int Vect_net_ttb_shortest_path(struct Map_info *, int, int, int, int, int, struct ilist *, double *)
```

$GISBASE/include/grass/defs/vector.h:416  def: ~/dev/vector/Vlib/net_analyze.c:257

## Vect_net_ttb_shortest_path_coor

```c
int Vect_net_ttb_shortest_path_coor(struct Map_info *, double, double, double, double, double, double, double, double, int, double *, struct line_pnts *, struct ilist *, struct ilist *, struct line_pnts *, struct line_pnts *, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:429  def: ~/dev/vector/Vlib/net_analyze.c:1054

## Vect_new_boxlist

```c
struct boxlist *Vect_new_boxlist(int)
```

$GISBASE/include/grass/defs/vector.h:126  def: ~/dev/vector/Vlib/list.c:221

## Vect_new_cat_list

```c
struct cat_list *Vect_new_cat_list(void)
```

$GISBASE/include/grass/defs/vector.h:73  def: ~/dev/vector/Vlib/cats.c:307

## Vect_new_cats_struct

```c
struct line_cats *Vect_new_cats_struct(void)
```

$GISBASE/include/grass/defs/vector.h:56  def: ~/dev/vector/Vlib/cats.c:37

## Vect_new_dblinks_struct

```c
struct dblinks *Vect_new_dblinks_struct(void)
```

$GISBASE/include/grass/defs/vector.h:90  def: ~/dev/vector/Vlib/field.c:45

## Vect_new_line_struct

```c
struct line_pnts *Vect_new_line_struct(void)
```

$GISBASE/include/grass/defs/vector.h:10  def: ~/dev/vector/Vlib/line.c:43

## Vect_new_list

```c
struct ilist *Vect_new_list(void)
```

$GISBASE/include/grass/defs/vector.h:116  def: ~/dev/vector/Vlib/list.c:28

## Vect_new_map_struct

```c
struct Map_info *Vect_new_map_struct(void)
```

$GISBASE/include/grass/defs/vector.h:165  def: ~/dev/vector/Vlib/map.c:39

## Vect_new_varray

```c
struct varray *Vect_new_varray(int)
```

$GISBASE/include/grass/defs/vector.h:81  def: ~/dev/vector/Vlib/array.c:34

## Vect_node_alive

```c
int Vect_node_alive(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:279  def: ~/dev/vector/Vlib/read.c:221

## Vect_open_fidx

```c
int Vect_open_fidx(struct Map_info *, struct Format_info_offset *)
```

$GISBASE/include/grass/defs/vector.h:520  def: ~/dev/vector/Vlib/open_ogr.c:236

## Vect_open_new

```c
int Vect_open_new(struct Map_info *, const char *, int)
```

$GISBASE/include/grass/defs/vector.h:239  def: ~/dev/vector/Vlib/open.c:936

## Vect_open_old

```c
int Vect_open_old(struct Map_info *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:233  def: ~/dev/vector/Vlib/open.c:579

## Vect_open_old2

```c
int Vect_open_old2(struct Map_info *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:235  def: ~/dev/vector/Vlib/open.c:622

## Vect_open_old_head

```c
int Vect_open_old_head(struct Map_info *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:236  def: ~/dev/vector/Vlib/open.c:720

## Vect_open_old_head2

```c
int Vect_open_old_head2(struct Map_info *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:237  def: ~/dev/vector/Vlib/open.c:746

## Vect_open_sidx

```c
int Vect_open_sidx(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:515  def: ~/dev/vector/Vlib/open.c:1193

## Vect_open_tmp_new

```c
int Vect_open_tmp_new(struct Map_info *, const char *, int)
```

$GISBASE/include/grass/defs/vector.h:240  def: ~/dev/vector/Vlib/open.c:967

## Vect_open_tmp_old

```c
int Vect_open_tmp_old(struct Map_info *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:234  def: ~/dev/vector/Vlib/open.c:602

## Vect_open_tmp_update

```c
int Vect_open_tmp_update(struct Map_info *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:242  def: ~/dev/vector/Vlib/open.c:673

## Vect_open_topo

```c
int Vect_open_topo(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:513  def: ~/dev/vector/Vlib/open.c:1112

## Vect_open_update

```c
int Vect_open_update(struct Map_info *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:241  def: ~/dev/vector/Vlib/open.c:647

## Vect_open_update2

```c
int Vect_open_update2(struct Map_info *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:243  def: ~/dev/vector/Vlib/open.c:696

## Vect_open_update_head

```c
int Vect_open_update_head(struct Map_info *, const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:245  def: ~/dev/vector/Vlib/open.c:763

## Vect_option_to_types

```c
int Vect_option_to_types(const struct Option *)
```

$GISBASE/include/grass/defs/vector.h:440  def: ~/dev/vector/Vlib/type.c:24

## Vect_overlay

```c
int Vect_overlay(struct Map_info *, int, struct ilist *, struct ilist *, struct Map_info *, int, struct ilist *, struct ilist *, int, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:394  def: ~/dev/vector/Vlib/overlay.c:60

## Vect_overlay_and

```c
int Vect_overlay_and(struct Map_info *, int, struct ilist *, struct ilist *, struct Map_info *, int, struct ilist *, struct ilist *, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:397  def: ~/dev/vector/Vlib/overlay.c:99

## Vect_overlay_str_to_operator

```c
int Vect_overlay_str_to_operator(const char *)
```

$GISBASE/include/grass/defs/vector.h:393  def: ~/dev/vector/Vlib/overlay.c:33

## Vect_point_buffer2

```c
void Vect_point_buffer2(double, double, double, double, double, int, double, struct line_pnts **)
```

$GISBASE/include/grass/defs/vector.h:52  def: ~/dev/vector/Vlib/buffer2.c:1142

## Vect_point_in_area

```c
int Vect_point_in_area(double, double, struct Map_info *, int, struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:358  def: ~/dev/vector/Vlib/area.c:331

## Vect_point_in_area_outer_ring

```c
int Vect_point_in_area_outer_ring(double, double, struct Map_info *, int, struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:360  def: ~/dev/vector/Vlib/poly.c:1007

## Vect_point_in_box

```c
int Vect_point_in_box(double, double, double, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:136  def: ~/dev/vector/Vlib/box.c:44

## Vect_point_in_box_2d

```c
int Vect_point_in_box_2d(double, double, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:137  def: ~/dev/vector/Vlib/box.c:63

## Vect_point_in_island

```c
int Vect_point_in_island(double, double, struct Map_info *, int, struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:362  def: ~/dev/vector/Vlib/poly.c:1045

## Vect_point_in_poly

```c
int Vect_point_in_poly(double, double, const struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:364  def: ~/dev/vector/Vlib/poly.c:977

## Vect_point_on_line

```c
int Vect_point_on_line(const struct line_pnts *, double, double *, double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:27  def: ~/dev/vector/Vlib/line.c:411

## Vect_points_distance

```c
double Vect_points_distance(double, double, double, double, double, double, int)
```

$GISBASE/include/grass/defs/vector.h:438  def: ~/dev/vector/Vlib/line.c:864

## Vect_print_header

```c
int Vect_print_header(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:506  def: ~/dev/vector/Vlib/header.c:31

## Vect_read_area_geos

```c
GEOSGeometry *Vect_read_area_geos(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:621  def: ~/dev/vector/Vlib/geos.c:82

## Vect_read_area_to_wkb

```c
unsigned char *Vect_read_area_to_wkb(struct Map_info *, int, size_t *)
```

$GISBASE/include/grass/defs/vector.h:629  def: ~/dev/vector/Vlib/geos_to_wktb.c:32

## Vect_read_area_to_wkt

```c
char *Vect_read_area_to_wkt(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:627  def: ~/dev/vector/Vlib/geos_to_wktb.c:69

## Vect_read_area_to_wkt2

```c
char *Vect_read_area_to_wkt2(struct Map_info *, int, bool)
```

$GISBASE/include/grass/defs/vector.h:628  def: ~/dev/vector/Vlib/geos_to_wktb.c:86

## Vect_read_ascii

```c
int Vect_read_ascii(FILE *, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:484  def: ~/dev/vector/Vlib/ascii.c:40

## Vect_read_ascii_head

```c
int Vect_read_ascii_head(FILE *, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:485  def: ~/dev/vector/Vlib/ascii.c:277

## Vect_read_colors

```c
int Vect_read_colors(const char *, const char *, struct Colors *)
```

$GISBASE/include/grass/defs/vector.h:635  def: ~/dev/vector/Vlib/color_read.c:40

## Vect_read_dblinks

```c
int Vect_read_dblinks(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:100  def: ~/dev/vector/Vlib/field.c:835

## Vect_read_header

```c
int Vect_read_header(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:169  def: ~/dev/vector/Vlib/header.c:49

## Vect_read_line

```c
int Vect_read_line(struct Map_info *, struct line_pnts *, struct line_cats *, int)
```

$GISBASE/include/grass/defs/vector.h:275  def: ~/dev/vector/Vlib/read.c:157

## Vect_read_line_geos

```c
GEOSGeometry *Vect_read_line_geos(struct Map_info *, int, int *)
```

$GISBASE/include/grass/defs/vector.h:619  def: ~/dev/vector/Vlib/geos.c:43

## Vect_read_line_to_wkb

```c
unsigned char *Vect_read_line_to_wkb(struct Map_info *, struct line_pnts *, struct line_cats *, int, size_t *, int *)
```

$GISBASE/include/grass/defs/vector.h:630  def: ~/dev/vector/Vlib/geos_to_wktb.c:143

## Vect_read_next_line

```c
int Vect_read_next_line(struct Map_info *, struct line_pnts *, struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:263  def: ~/dev/vector/Vlib/read.c:116

## Vect_region_box

```c
int Vect_region_box(const struct Cell_head *, struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:143  def: ~/dev/vector/Vlib/box.c:459

## Vect_remove_bridges

```c
void Vect_remove_bridges(struct Map_info *, struct Map_info *, int *, int *)
```

$GISBASE/include/grass/defs/vector.h:386  def: ~/dev/vector/Vlib/bridges.c:44

## Vect_remove_colors

```c
int Vect_remove_colors(const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:636  def: ~/dev/vector/Vlib/color_remove.c:27

## Vect_remove_constraints

```c
void Vect_remove_constraints(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:255  def: ~/dev/vector/Vlib/constraint.c:120

## Vect_remove_dangles

```c
void Vect_remove_dangles(struct Map_info *, int, double, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:383  def: ~/dev/vector/Vlib/dangles.c:47

## Vect_remove_duplicates

```c
void Vect_remove_duplicates(struct Map_info *, int, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:375  def: ~/dev/vector/Vlib/remove_duplicates.c:67

## Vect_remove_small_areas

```c
int Vect_remove_small_areas(struct Map_info *, double, struct Map_info *, double *)
```

$GISBASE/include/grass/defs/vector.h:388  def: ~/dev/vector/Vlib/remove_areas.c:38

## Vect_rename

```c
int Vect_rename(const char *, const char *)
```

$GISBASE/include/grass/defs/vector.h:444  def: ~/dev/vector/Vlib/map.c:231

## Vect_reset_boxlist

```c
int Vect_reset_boxlist(struct boxlist *)
```

$GISBASE/include/grass/defs/vector.h:132  def: ~/dev/vector/Vlib/list.c:248

## Vect_reset_cats

```c
int Vect_reset_cats(struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:63  def: ~/dev/vector/Vlib/cats.c:294

## Vect_reset_dblinks

```c
void Vect_reset_dblinks(struct dblinks *)
```

$GISBASE/include/grass/defs/vector.h:91  def: ~/dev/vector/Vlib/field.c:94

## Vect_reset_line

```c
void Vect_reset_line(struct line_pnts *)
```

$GISBASE/include/grass/defs/vector.h:25  def: ~/dev/vector/Vlib/line.c:127

## Vect_reset_list

```c
int Vect_reset_list(struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:122  def: ~/dev/vector/Vlib/list.c:53

## Vect_reset_updated

```c
void Vect_reset_updated(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:312  def: ~/dev/vector/Vlib/level_two.c:468

## Vect_restore_line

```c
int Vect_restore_line(struct Map_info *, off_t, off_t)
```

$GISBASE/include/grass/defs/vector.h:270  def: ~/dev/vector/Vlib/write.c:280

## Vect_rewind

```c
int Vect_rewind(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:256  def: ~/dev/vector/Vlib/rewind.c:53

## Vect_rewrite_line

```c
off_t Vect_rewrite_line(struct Map_info *, off_t, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:267  def: ~/dev/vector/Vlib/write.c:209

## Vect_save_fidx

```c
int Vect_save_fidx(struct Map_info *, struct Format_info_offset *)
```

$GISBASE/include/grass/defs/vector.h:521  def: ~/dev/vector/Vlib/build_ogr.c:107

## Vect_save_frmt

```c
int Vect_save_frmt(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:523  def: ~/dev/vector/Vlib/close.c:235

## Vect_save_sidx

```c
int Vect_save_sidx(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:516  def: ~/dev/vector/Vlib/build.c:1261

## Vect_save_topo

```c
int Vect_save_topo(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:514  def: ~/dev/vector/Vlib/build.c:1007

## Vect_segment_intersection

```c
int Vect_segment_intersection(double, double, double, double, double, double, double, double, double, double, double, double, double *, double *, double *, double *, double *, double *, int)
```

$GISBASE/include/grass/defs/vector.h:453  def: ~/dev/vector/Vlib/intersect.c:109

## Vect_select_areas_by_box

```c
int Vect_select_areas_by_box(struct Map_info *, const struct bound_box *, struct boxlist *)
```

$GISBASE/include/grass/defs/vector.h:324  def: ~/dev/vector/Vlib/sindex.c:119

## Vect_select_areas_by_polygon

```c
int Vect_select_areas_by_polygon(struct Map_info *, struct line_pnts *, int, struct line_pnts **, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:339  def: ~/dev/vector/Vlib/sindex.c:315

## Vect_select_dangles

```c
void Vect_select_dangles(struct Map_info *, int, double, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:385  def: ~/dev/vector/Vlib/dangles.c:96

## Vect_select_isles_by_box

```c
int Vect_select_isles_by_box(struct Map_info *, const struct bound_box *, struct boxlist *)
```

$GISBASE/include/grass/defs/vector.h:326  def: ~/dev/vector/Vlib/sindex.c:163

## Vect_select_lines_by_box

```c
int Vect_select_lines_by_box(struct Map_info *, const struct bound_box *, int, struct boxlist *)
```

$GISBASE/include/grass/defs/vector.h:322  def: ~/dev/vector/Vlib/sindex.c:30

## Vect_select_lines_by_polygon

```c
int Vect_select_lines_by_polygon(struct Map_info *, struct line_pnts *, int, struct line_pnts **, int, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:337  def: ~/dev/vector/Vlib/sindex.c:218

## Vect_select_nodes_by_box

```c
int Vect_select_nodes_by_box(struct Map_info *, const struct bound_box *, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:328  def: ~/dev/vector/Vlib/sindex.c:185

## Vect_set_category_index_update

```c
void Vect_set_category_index_update(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:227  def: ~/dev/vector/Vlib/map.c:559

## Vect_set_comment

```c
int Vect_set_comment(struct Map_info *, const char *)
```

$GISBASE/include/grass/defs/vector.h:191  def: ~/dev/vector/Vlib/header.c:443

## Vect_set_constraint_field

```c
int Vect_set_constraint_field(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:254  def: ~/dev/vector/Vlib/constraint.c:145

## Vect_set_constraint_region

```c
int Vect_set_constraint_region(struct Map_info *, double, double, double, double, double, double)
```

$GISBASE/include/grass/defs/vector.h:251  def: ~/dev/vector/Vlib/constraint.c:46

## Vect_set_constraint_type

```c
int Vect_set_constraint_type(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:253  def: ~/dev/vector/Vlib/constraint.c:104

## Vect_set_date

```c
int Vect_set_date(struct Map_info *, const char *)
```

$GISBASE/include/grass/defs/vector.h:183  def: ~/dev/vector/Vlib/header.c:304

## Vect_set_db_updated

```c
void Vect_set_db_updated(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:109  def: ~/dev/vector/Vlib/field.c:980

## Vect_set_error_handler_io

```c
void Vect_set_error_handler_io(struct Map_info *, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:258  def: ~/dev/vector/Vlib/handler.c:56

## Vect_set_map_date

```c
int Vect_set_map_date(struct Map_info *, const char *)
```

$GISBASE/include/grass/defs/vector.h:189  def: ~/dev/vector/Vlib/header.c:388

## Vect_set_map_name

```c
int Vect_set_map_name(struct Map_info *, const char *)
```

$GISBASE/include/grass/defs/vector.h:187  def: ~/dev/vector/Vlib/header.c:360

## Vect_set_open_level

```c
int Vect_set_open_level(int)
```

$GISBASE/include/grass/defs/vector.h:232  def: ~/dev/vector/Vlib/open.c:122

## Vect_set_organization

```c
int Vect_set_organization(struct Map_info *, const char *)
```

$GISBASE/include/grass/defs/vector.h:181  def: ~/dev/vector/Vlib/header.c:273

## Vect_set_person

```c
int Vect_set_person(struct Map_info *, const char *)
```

$GISBASE/include/grass/defs/vector.h:185  def: ~/dev/vector/Vlib/header.c:332

## Vect_set_proj

```c
int Vect_set_proj(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:198  def: ~/dev/vector/Vlib/header.c:508

## Vect_set_release_support

```c
void Vect_set_release_support(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:226  def: ~/dev/vector/Vlib/map.c:543

## Vect_set_scale

```c
int Vect_set_scale(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:193  def: ~/dev/vector/Vlib/header.c:416

## Vect_set_thresh

```c
int Vect_set_thresh(struct Map_info *, double)
```

$GISBASE/include/grass/defs/vector.h:200  def: ~/dev/vector/Vlib/header.c:575

## Vect_set_updated

```c
void Vect_set_updated(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:311  def: ~/dev/vector/Vlib/level_two.c:453

## Vect_set_varray_from_cat_list

```c
int Vect_set_varray_from_cat_list(struct Map_info *, int, struct cat_list *, int, int, struct varray *)
```

$GISBASE/include/grass/defs/vector.h:84  def: ~/dev/vector/Vlib/array.c:119

## Vect_set_varray_from_cat_string

```c
int Vect_set_varray_from_cat_string(struct Map_info *, int, const char *, int, int, struct varray *)
```

$GISBASE/include/grass/defs/vector.h:82  def: ~/dev/vector/Vlib/array.c:74

## Vect_set_varray_from_db

```c
int Vect_set_varray_from_db(struct Map_info *, int, const char *, int, int, struct varray *)
```

$GISBASE/include/grass/defs/vector.h:86  def: ~/dev/vector/Vlib/array.c:239

## Vect_set_zone

```c
int Vect_set_zone(struct Map_info *, int)
```

$GISBASE/include/grass/defs/vector.h:195  def: ~/dev/vector/Vlib/header.c:471

## Vect_sfa_check_line_type

```c
int Vect_sfa_check_line_type(const struct line_pnts *, int, SF_FeatureType, int)
```

$GISBASE/include/grass/defs/vector.h:494  def: ~/dev/vector/Vlib/simple_features.c:109

## Vect_sfa_get_line_type

```c
SF_FeatureType Vect_sfa_get_line_type(const struct line_pnts *, int, int)
```

$GISBASE/include/grass/defs/vector.h:492  def: ~/dev/vector/Vlib/simple_features.c:60

## Vect_sfa_get_num_features

```c
int Vect_sfa_get_num_features(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:501  def: ~/dev/vector/Vlib/simple_features.c:296

## Vect_sfa_get_type

```c
int Vect_sfa_get_type(SF_FeatureType)
```

$GISBASE/include/grass/defs/vector.h:493  def: ~/dev/vector/Vlib/simple_features.c:74

## Vect_sfa_is_line_closed

```c
int Vect_sfa_is_line_closed(const struct line_pnts *, int, int)
```

$GISBASE/include/grass/defs/vector.h:500  def: ~/dev/vector/Vlib/simple_features.c:267

## Vect_sfa_is_line_simple

```c
int Vect_sfa_is_line_simple(const struct line_pnts *, int, int)
```

$GISBASE/include/grass/defs/vector.h:499  def: ~/dev/vector/Vlib/simple_features.c:243

## Vect_sfa_line_astext

```c
int Vect_sfa_line_astext(const struct line_pnts *, int, int, int, FILE *)
```

$GISBASE/include/grass/defs/vector.h:498  def: ~/dev/vector/Vlib/simple_features.c:182

## Vect_sfa_line_dimension

```c
int Vect_sfa_line_dimension(int)
```

$GISBASE/include/grass/defs/vector.h:496  def: ~/dev/vector/Vlib/simple_features.c:125

## Vect_sfa_line_geometry_type

```c
char *Vect_sfa_line_geometry_type(const struct line_pnts *, int)
```

$GISBASE/include/grass/defs/vector.h:497  def: ~/dev/vector/Vlib/simple_features.c:154

## Vect_sidx_dump

```c
int Vect_sidx_dump(struct Map_info *, FILE *)
```

$GISBASE/include/grass/defs/vector.h:517  def: ~/dev/vector/Vlib/build.c:1315

## Vect_snap_line

```c
int Vect_snap_line(struct Map_info *, struct ilist *, struct line_pnts *, double, int, int *, int *)
```

$GISBASE/include/grass/defs/vector.h:381  def: ~/dev/vector/Vlib/snap.c:960

## Vect_snap_lines

```c
void Vect_snap_lines(struct Map_info *, int, double, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:378  def: ~/dev/vector/Vlib/snap.c:907

## Vect_snap_lines_list

```c
void Vect_snap_lines_list(struct Map_info *, const struct ilist *, double, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:379  def: ~/dev/vector/Vlib/snap.c:170

## Vect_spatial_index_add_item

```c
void Vect_spatial_index_add_item(struct spatial_index *, int, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:476  def: ~/dev/vector/Vlib/select.c:60

## Vect_spatial_index_del_item

```c
void Vect_spatial_index_del_item(struct spatial_index *, int, const struct bound_box *)
```

$GISBASE/include/grass/defs/vector.h:478  def: ~/dev/vector/Vlib/select.c:90

## Vect_spatial_index_destroy

```c
void Vect_spatial_index_destroy(struct spatial_index *)
```

$GISBASE/include/grass/defs/vector.h:475  def: ~/dev/vector/Vlib/select.c:44

## Vect_spatial_index_init

```c
void Vect_spatial_index_init(struct spatial_index *, int)
```

$GISBASE/include/grass/defs/vector.h:474  def: ~/dev/vector/Vlib/select.c:28

## Vect_spatial_index_select

```c
int Vect_spatial_index_select(const struct spatial_index *, const struct bound_box *, struct ilist *)
```

$GISBASE/include/grass/defs/vector.h:480  def: ~/dev/vector/Vlib/select.c:135

## Vect_str_to_cat_list

```c
int Vect_str_to_cat_list(const char *, struct cat_list *)
```

$GISBASE/include/grass/defs/vector.h:74  def: ~/dev/vector/Vlib/cats.c:366

## Vect_subst_var

```c
char *Vect_subst_var(const char *, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:471  def: ~/dev/vector/Vlib/field.c:921

## Vect_tin_get_z

```c
int Vect_tin_get_z(struct Map_info *, double, double, double *, double *, double *)
```

$GISBASE/include/grass/defs/vector.h:343  def: ~/dev/vector/Vlib/tin.c:29

## Vect_topo_check

```c
int Vect_topo_check(struct Map_info *, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:248  def: ~/dev/vector/Vlib/build.c:595

## Vect_topo_dump

```c
int Vect_topo_dump(struct Map_info *, FILE *)
```

$GISBASE/include/grass/defs/vector.h:437  def: ~/dev/vector/Vlib/build.c:1050

## Vect_val_in_boxlist

```c
int Vect_val_in_boxlist(const struct boxlist *, int)
```

$GISBASE/include/grass/defs/vector.h:131  def: ~/dev/vector/Vlib/list.c:414

## Vect_val_in_list

```c
int Vect_val_in_list(const struct ilist *, int)
```

$GISBASE/include/grass/defs/vector.h:121  def: ~/dev/vector/Vlib/list.c:193

## Vect_write_ascii

```c
int Vect_write_ascii(FILE *, FILE *, struct Map_info *, int, int, int, char *, int, int, int, const struct cat_list *, const char *, const char **, int)
```

$GISBASE/include/grass/defs/vector.h:486  def: ~/dev/vector/Vlib/ascii.c:357

## Vect_write_ascii_head

```c
void Vect_write_ascii_head(FILE *, struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:489  def: ~/dev/vector/Vlib/ascii.c:979

## Vect_write_colors

```c
void Vect_write_colors(const char *, const char *, struct Colors *)
```

$GISBASE/include/grass/defs/vector.h:637  def: ~/dev/vector/Vlib/color_write.c:59

## Vect_write_dblinks

```c
int Vect_write_dblinks(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:101  def: ~/dev/vector/Vlib/field.c:867

## Vect_write_header

```c
int Vect_write_header(struct Map_info *)
```

$GISBASE/include/grass/defs/vector.h:170  def: ~/dev/vector/Vlib/header.c:62

## Vect_write_line

```c
off_t Vect_write_line(struct Map_info *, int, const struct line_pnts *, const struct line_cats *)
```

$GISBASE/include/grass/defs/vector.h:265  def: ~/dev/vector/Vlib/write.c:167

