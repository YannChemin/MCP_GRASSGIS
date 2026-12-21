# lib/ogsf - `defs/ogsf.h`

628 documented prototypes. Header: `$GISBASE/include/grass/defs/ogsf.h`.

## GK_add_key

```c
int GK_add_key(float, unsigned long, int, float)
```

$GISBASE/include/grass/defs/ogsf.h:16  def: ~/dev/ogsf/gk2.c:418

## GK_clear_keys

```c
void GK_clear_keys(void)
```

$GISBASE/include/grass/defs/ogsf.h:12  def: ~/dev/ogsf/gk2.c:302

## GK_delete_key

```c
int GK_delete_key(float, float, int)
```

$GISBASE/include/grass/defs/ogsf.h:15  def: ~/dev/ogsf/gk2.c:356

## GK_do_framestep

```c
void GK_do_framestep(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:17  def: ~/dev/ogsf/gk2.c:474

## GK_move_key

```c
int GK_move_key(float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:14  def: ~/dev/ogsf/gk2.c:325

## GK_print_keys

```c
void GK_print_keys(const char *)
```

$GISBASE/include/grass/defs/ogsf.h:13  def: ~/dev/ogsf/gk2.c:203

## GK_set_interpmode

```c
int GK_set_interpmode(int)
```

$GISBASE/include/grass/defs/ogsf.h:5  def: ~/dev/ogsf/gk2.c:134

## GK_set_numsteps

```c
void GK_set_numsteps(int)
```

$GISBASE/include/grass/defs/ogsf.h:11  def: ~/dev/ogsf/gk2.c:289

## GK_set_tension

```c
void GK_set_tension(float)
```

$GISBASE/include/grass/defs/ogsf.h:6  def: ~/dev/ogsf/gk2.c:149

## GK_show_list

```c
void GK_show_list(int)
```

$GISBASE/include/grass/defs/ogsf.h:22  def: ~/dev/ogsf/gk2.c:596

## GK_show_path

```c
void GK_show_path(int)
```

$GISBASE/include/grass/defs/ogsf.h:18  def: ~/dev/ogsf/gk2.c:490

## GK_show_site

```c
void GK_show_site(int)
```

$GISBASE/include/grass/defs/ogsf.h:20  def: ~/dev/ogsf/gk2.c:542

## GK_show_vect

```c
void GK_show_vect(int)
```

$GISBASE/include/grass/defs/ogsf.h:19  def: ~/dev/ogsf/gk2.c:516

## GK_show_vol

```c
void GK_show_vol(int)
```

$GISBASE/include/grass/defs/ogsf.h:21  def: ~/dev/ogsf/gk2.c:569

## GK_showtension_start

```c
void GK_showtension_start(void)
```

$GISBASE/include/grass/defs/ogsf.h:7  def: ~/dev/ogsf/gk2.c:169

## GK_showtension_stop

```c
void GK_showtension_stop(void)
```

$GISBASE/include/grass/defs/ogsf.h:8  def: ~/dev/ogsf/gk2.c:181

## GK_update_frames

```c
void GK_update_frames(void)
```

$GISBASE/include/grass/defs/ogsf.h:10  def: ~/dev/ogsf/gk2.c:239

## GK_update_tension

```c
void GK_update_tension(void)
```

$GISBASE/include/grass/defs/ogsf.h:9  def: ~/dev/ogsf/gk2.c:189

## GP_Get_ClientData

```c
void *GP_Get_ClientData(int)
```

$GISBASE/include/grass/defs/ogsf.h:49  def: ~/dev/ogsf/gp2.c:655

## GP_Set_ClientData

```c
int GP_Set_ClientData(int, void *)
```

$GISBASE/include/grass/defs/ogsf.h:48  def: ~/dev/ogsf/gp2.c:633

## GP_alldraw_site

```c
void GP_alldraw_site(void)
```

$GISBASE/include/grass/defs/ogsf.h:47  def: ~/dev/ogsf/gp2.c:613

## GP_attmode_color

```c
int GP_attmode_color(int, const char *)
```

$GISBASE/include/grass/defs/ogsf.h:37

## GP_attmode_none

```c
int GP_attmode_none(int)
```

$GISBASE/include/grass/defs/ogsf.h:38

## GP_delete_site

```c
int GP_delete_site(int)
```

$GISBASE/include/grass/defs/ogsf.h:29  def: ~/dev/ogsf/gp2.c:130

## GP_draw_site

```c
void GP_draw_site(int)
```

$GISBASE/include/grass/defs/ogsf.h:46  def: ~/dev/ogsf/gp2.c:579

## GP_get_site_list

```c
int *GP_get_site_list(int *)
```

$GISBASE/include/grass/defs/ogsf.h:28  def: ~/dev/ogsf/gp2.c:100

## GP_get_sitename

```c
int GP_get_sitename(int, char **)
```

$GISBASE/include/grass/defs/ogsf.h:31  def: ~/dev/ogsf/gp2.c:207

## GP_get_style

```c
int GP_get_style(int, int *, int *, float *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:32  def: ~/dev/ogsf/gp2.c:234

## GP_get_trans

```c
void GP_get_trans(int, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:42  def: ~/dev/ogsf/gp2.c:459

## GP_get_zmode

```c
int GP_get_zmode(int, int *)
```

$GISBASE/include/grass/defs/ogsf.h:40  def: ~/dev/ogsf/gp2.c:416

## GP_load_site

```c
int GP_load_site(int, const char *)
```

$GISBASE/include/grass/defs/ogsf.h:30  def: ~/dev/ogsf/gp2.c:171

## GP_new_site

```c
int GP_new_site(void)
```

$GISBASE/include/grass/defs/ogsf.h:26  def: ~/dev/ogsf/gp2.c:62

## GP_num_sites

```c
int GP_num_sites(void)
```

$GISBASE/include/grass/defs/ogsf.h:27  def: ~/dev/ogsf/gp2.c:85

## GP_select_surf

```c
int GP_select_surf(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:43  def: ~/dev/ogsf/gp2.c:486

## GP_set_style

```c
int GP_set_style(int, int, int, float, int)
```

$GISBASE/include/grass/defs/ogsf.h:33  def: ~/dev/ogsf/gp2.c:276

## GP_set_style_thematic

```c
int GP_set_style_thematic(int, int, const char *, const char *, const char *, const char *, struct Colors *)
```

$GISBASE/include/grass/defs/ogsf.h:34  def: ~/dev/ogsf/gp2.c:311

## GP_set_trans

```c
void GP_set_trans(int, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:41  def: ~/dev/ogsf/gp2.c:436

## GP_set_zmode

```c
int GP_set_zmode(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:39  def: ~/dev/ogsf/gp2.c:382

## GP_site_exists

```c
int GP_site_exists(int)
```

$GISBASE/include/grass/defs/ogsf.h:25  def: ~/dev/ogsf/gp2.c:35

## GP_str_to_marker

```c
int GP_str_to_marker(const char *)
```

$GISBASE/include/grass/defs/ogsf.h:50  def: ~/dev/ogsf/gp2.c:686

## GP_surf_is_selected

```c
int GP_surf_is_selected(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:45  def: ~/dev/ogsf/gp2.c:554

## GP_unselect_surf

```c
int GP_unselect_surf(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:44  def: ~/dev/ogsf/gp2.c:516

## GP_unset_style_thematic

```c
int GP_unset_style_thematic(int)
```

$GISBASE/include/grass/defs/ogsf.h:36  def: ~/dev/ogsf/gp2.c:354

## GS_Get_ClientData

```c
void *GS_Get_ClientData(int)
```

$GISBASE/include/grass/defs/ogsf.h:96  def: ~/dev/ogsf/gs2.c:1501

## GS_P2distance

```c
float GS_P2distance(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:192  def: ~/dev/ogsf/gs_util.c:156

## GS_Set_ClientData

```c
int GS_Set_ClientData(int, void *)
```

$GISBASE/include/grass/defs/ogsf.h:95  def: ~/dev/ogsf/gs2.c:1479

## GS_alldraw_cplane_fences

```c
void GS_alldraw_cplane_fences(void)
```

$GISBASE/include/grass/defs/ogsf.h:161  def: ~/dev/ogsf/gs2.c:3195

## GS_alldraw_surf

```c
void GS_alldraw_surf(void)
```

$GISBASE/include/grass/defs/ogsf.h:104  def: ~/dev/ogsf/gs2.c:1938

## GS_alldraw_wire

```c
void GS_alldraw_wire(void)
```

$GISBASE/include/grass/defs/ogsf.h:103  def: ~/dev/ogsf/gs2.c:1921

## GS_background_color

```c
unsigned int GS_background_color(void)
```

$GISBASE/include/grass/defs/ogsf.h:124  def: ~/dev/ogsf/gs2.c:2453

## GS_check_cancel

```c
int GS_check_cancel(void)
```

$GISBASE/include/grass/defs/ogsf.h:185  def: ~/dev/ogsf/gsx.c:26

## GS_clear

```c
void GS_clear(int)
```

$GISBASE/include/grass/defs/ogsf.h:171  def: ~/dev/ogsf/gs2.c:3418

## GS_coordpair_repeats

```c
int GS_coordpair_repeats(float *, float *, int)
```

$GISBASE/include/grass/defs/ogsf.h:205  def: ~/dev/ogsf/gs_util.c:436

## GS_default_draw_color

```c
unsigned int GS_default_draw_color(void)
```

$GISBASE/include/grass/defs/ogsf.h:123  def: ~/dev/ogsf/gs2.c:2440

## GS_delete_list

```c
void GS_delete_list(GLuint)
```

$GISBASE/include/grass/defs/ogsf.h:177  def: ~/dev/ogsf/gs2.c:887

## GS_delete_surface

```c
int GS_delete_surface(int)
```

$GISBASE/include/grass/defs/ogsf.h:99  def: ~/dev/ogsf/gs2.c:1560

## GS_distance

```c
float GS_distance(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:191  def: ~/dev/ogsf/gs_util.c:137

## GS_done_draw

```c
void GS_done_draw(void)
```

$GISBASE/include/grass/defs/ogsf.h:127  def: ~/dev/ogsf/gs2.c:2502

## GS_draw_X

```c
void GS_draw_X(int, float *)
```

$GISBASE/include/grass/defs/ogsf.h:72  def: ~/dev/ogsf/gs2.c:635

## GS_draw_all_list

```c
void GS_draw_all_list(void)
```

$GISBASE/include/grass/defs/ogsf.h:176  def: ~/dev/ogsf/gs2.c:875

## GS_draw_cplane

```c
void GS_draw_cplane(int)
```

$GISBASE/include/grass/defs/ogsf.h:159  def: ~/dev/ogsf/gs2.c:3148

## GS_draw_cplane_fence

```c
int GS_draw_cplane_fence(int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:160  def: ~/dev/ogsf/gs2.c:3175

## GS_draw_flowline_at_xy

```c
void GS_draw_flowline_at_xy(int, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:76  def: ~/dev/ogsf/gs2.c:754

## GS_draw_fringe

```c
void GS_draw_fringe(int, unsigned long, float, int *)
```

$GISBASE/include/grass/defs/ogsf.h:179  def: ~/dev/ogsf/gs2.c:821

## GS_draw_legend

```c
int GS_draw_legend(const char *, GLuint, int, int *, float *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:178  def: ~/dev/ogsf/gs2.c:844

## GS_draw_lighting_model

```c
void GS_draw_lighting_model(void)
```

$GISBASE/include/grass/defs/ogsf.h:78  def: ~/dev/ogsf/gs2.c:937

## GS_draw_lighting_model1

```c
void GS_draw_lighting_model1(void)
```

$GISBASE/include/grass/defs/ogsf.h:77  def: ~/dev/ogsf/gs2.c:897

## GS_draw_line_onsurf

```c
void GS_draw_line_onsurf(int, float, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:74  def: ~/dev/ogsf/gs2.c:676

## GS_draw_nline_onsurf

```c
int GS_draw_nline_onsurf(int, float, float, float, float, float *, int)
```

$GISBASE/include/grass/defs/ogsf.h:75  def: ~/dev/ogsf/gs2.c:716

## GS_draw_surf

```c
void GS_draw_surf(int)
```

$GISBASE/include/grass/defs/ogsf.h:101  def: ~/dev/ogsf/gs2.c:1866

## GS_draw_wire

```c
void GS_draw_wire(int)
```

$GISBASE/include/grass/defs/ogsf.h:102  def: ~/dev/ogsf/gs2.c:1901

## GS_dv3norm

```c
int GS_dv3norm(double *)
```

$GISBASE/include/grass/defs/ogsf.h:199  def: ~/dev/ogsf/gs_util.c:291

## GS_geodistance

```c
double GS_geodistance(double *, double *, const char *)
```

$GISBASE/include/grass/defs/ogsf.h:190  def: ~/dev/ogsf/gs_util.c:51

## GS_get_SDscale

```c
int GS_get_SDscale(float *)
```

$GISBASE/include/grass/defs/ogsf.h:85  def: ~/dev/ogsf/gs2.c:1100

## GS_get_SDsurf

```c
int GS_get_SDsurf(int *)
```

$GISBASE/include/grass/defs/ogsf.h:84  def: ~/dev/ogsf/gs2.c:1080

## GS_get_aspect

```c
double GS_get_aspect(void)
```

$GISBASE/include/grass/defs/ogsf.h:172  def: ~/dev/ogsf/gs2.c:3451

## GS_get_att

```c
int GS_get_att(int, int, int *, float *, char *)
```

$GISBASE/include/grass/defs/ogsf.h:87  def: ~/dev/ogsf/gs2.c:1135

## GS_get_cat_at_xy

```c
int GS_get_cat_at_xy(int, int, char *, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:88  def: ~/dev/ogsf/gs2.c:1178

## GS_get_dims

```c
void GS_get_dims(int, int *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:118  def: ~/dev/ogsf/gs2.c:2281

## GS_get_distance_alongsurf

```c
int GS_get_distance_alongsurf(int, float, float, float, float, float *, int)
```

$GISBASE/include/grass/defs/ogsf.h:167  def: ~/dev/ogsf/gs2.c:3285

## GS_get_drawmode

```c
int GS_get_drawmode(int, int *)
```

$GISBASE/include/grass/defs/ogsf.h:112  def: ~/dev/ogsf/gs2.c:2111

## GS_get_drawres

```c
void GS_get_drawres(int, int *, int *, int *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:117  def: ~/dev/ogsf/gs2.c:2257

## GS_get_exag_guess

```c
int GS_get_exag_guess(int, float *)
```

$GISBASE/include/grass/defs/ogsf.h:119  def: ~/dev/ogsf/gs2.c:2308

## GS_get_fencecolor

```c
int GS_get_fencecolor(void)
```

$GISBASE/include/grass/defs/ogsf.h:166  def: ~/dev/ogsf/gs2.c:3268

## GS_get_focus

```c
int GS_get_focus(float *)
```

$GISBASE/include/grass/defs/ogsf.h:129  def: ~/dev/ogsf/gs2.c:2563

## GS_get_fov

```c
int GS_get_fov(void)
```

$GISBASE/include/grass/defs/ogsf.h:148  def: ~/dev/ogsf/gs2.c:2854

## GS_get_from

```c
void GS_get_from(float *)
```

$GISBASE/include/grass/defs/ogsf.h:137  def: ~/dev/ogsf/gs2.c:2725

## GS_get_from_real

```c
void GS_get_from_real(float *)
```

$GISBASE/include/grass/defs/ogsf.h:138  def: ~/dev/ogsf/gs2.c:2739

## GS_get_light_reset

```c
int GS_get_light_reset(void)
```

$GISBASE/include/grass/defs/ogsf.h:62  def: ~/dev/ogsf/gs2.c:258

## GS_get_longdim

```c
int GS_get_longdim(float *)
```

$GISBASE/include/grass/defs/ogsf.h:55  def: ~/dev/ogsf/gs2.c:141

## GS_get_maskmode

```c
int GS_get_maskmode(int, int *)
```

$GISBASE/include/grass/defs/ogsf.h:94  def: ~/dev/ogsf/gs2.c:1455

## GS_get_modelposition

```c
void GS_get_modelposition(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:71  def: ~/dev/ogsf/gs2.c:529

## GS_get_modelposition1

```c
void GS_get_modelposition1(float *)
```

$GISBASE/include/grass/defs/ogsf.h:70  def: ~/dev/ogsf/gs2.c:500

## GS_get_norm_at_xy

```c
int GS_get_norm_at_xy(int, float, float, float *)
```

$GISBASE/include/grass/defs/ogsf.h:89  def: ~/dev/ogsf/gs2.c:1240

## GS_get_nozero

```c
int GS_get_nozero(int, int, int *)
```

$GISBASE/include/grass/defs/ogsf.h:114  def: ~/dev/ogsf/gs2.c:2166

## GS_get_region

```c
int GS_get_region(float *, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:56  def: ~/dev/ogsf/gs2.c:157

## GS_get_rotation_matrix

```c
void GS_get_rotation_matrix(double *)
```

$GISBASE/include/grass/defs/ogsf.h:144  def: ~/dev/ogsf/gs2.c:2928

## GS_get_scale

```c
void GS_get_scale(float *, float *, float *, int)
```

$GISBASE/include/grass/defs/ogsf.h:164  def: ~/dev/ogsf/gs2.c:3240

## GS_get_selected_point_on_surface

```c
int GS_get_selected_point_on_surface(int, int, int *, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:155  def: ~/dev/ogsf/gs2.c:3055

## GS_get_surf_list

```c
int *GS_get_surf_list(int *)
```

$GISBASE/include/grass/defs/ogsf.h:98  def: ~/dev/ogsf/gs2.c:1533

## GS_get_to

```c
void GS_get_to(float *)
```

$GISBASE/include/grass/defs/ogsf.h:139  def: ~/dev/ogsf/gs2.c:2794

## GS_get_to_real

```c
void GS_get_to_real(float *)
```

$GISBASE/include/grass/defs/ogsf.h:134  def: ~/dev/ogsf/gs2.c:2752

## GS_get_trans

```c
void GS_get_trans(int, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:122  def: ~/dev/ogsf/gs2.c:2417

## GS_get_twist

```c
int GS_get_twist(void)
```

$GISBASE/include/grass/defs/ogsf.h:149  def: ~/dev/ogsf/gs2.c:2864

## GS_get_val_at_xy

```c
int GS_get_val_at_xy(int, int, char *, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:90  def: ~/dev/ogsf/gs2.c:1304

## GS_get_viewdir

```c
void GS_get_viewdir(float *)
```

$GISBASE/include/grass/defs/ogsf.h:140  def: ~/dev/ogsf/gs2.c:2808

## GS_get_wire_color

```c
int GS_get_wire_color(int, int *)
```

$GISBASE/include/grass/defs/ogsf.h:109  def: ~/dev/ogsf/gs2.c:2040

## GS_get_zextents

```c
int GS_get_zextents(int, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:135  def: ~/dev/ogsf/gs2.c:2666

## GS_get_zrange

```c
int GS_get_zrange(float *, float *, int)
```

$GISBASE/include/grass/defs/ogsf.h:136  def: ~/dev/ogsf/gs2.c:2689

## GS_get_zrange_nz

```c
void GS_get_zrange_nz(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:120  def: ~/dev/ogsf/gs2.c:2359

## GS_getlight_ambient

```c
void GS_getlight_ambient(int, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:182  def: ~/dev/ogsf/gs2.c:423

## GS_getlight_color

```c
void GS_getlight_color(int, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:181  def: ~/dev/ogsf/gs2.c:379

## GS_getlight_position

```c
void GS_getlight_position(int, float *, float *, float *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:180  def: ~/dev/ogsf/gs2.c:335

## GS_global_exag

```c
float GS_global_exag(void)
```

$GISBASE/include/grass/defs/ogsf.h:107  def: ~/dev/ogsf/gs2.c:2001

## GS_has_transparency

```c
int GS_has_transparency(void)
```

$GISBASE/include/grass/defs/ogsf.h:173  def: ~/dev/ogsf/gs2.c:3479

## GS_init_rotation

```c
void GS_init_rotation(void)
```

$GISBASE/include/grass/defs/ogsf.h:146  def: ~/dev/ogsf/gs2.c:2908

## GS_init_view

```c
void GS_init_view(void)
```

$GISBASE/include/grass/defs/ogsf.h:170  def: ~/dev/ogsf/gs2.c:3347

## GS_is_masked

```c
int GS_is_masked(int, float *)
```

$GISBASE/include/grass/defs/ogsf.h:80  def: ~/dev/ogsf/gs2.c:1010

## GS_libinit

```c
void GS_libinit(void)
```

$GISBASE/include/grass/defs/ogsf.h:54  def: ~/dev/ogsf/gs2.c:99

## GS_lights_off

```c
void GS_lights_off(void)
```

$GISBASE/include/grass/defs/ogsf.h:66  def: ~/dev/ogsf/gs2.c:440

## GS_lights_on

```c
void GS_lights_on(void)
```

$GISBASE/include/grass/defs/ogsf.h:67  def: ~/dev/ogsf/gs2.c:454

## GS_load_3dview

```c
int GS_load_3dview(const char *, int)
```

$GISBASE/include/grass/defs/ogsf.h:169  def: ~/dev/ogsf/gs2.c:3329

## GS_load_att_map

```c
int GS_load_att_map(int, const char *, int)
```

$GISBASE/include/grass/defs/ogsf.h:100  def: ~/dev/ogsf/gs2.c:1601

## GS_look_here

```c
int GS_look_here(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:154  def: ~/dev/ogsf/gs2.c:3006

## GS_moveto

```c
void GS_moveto(float *)
```

$GISBASE/include/grass/defs/ogsf.h:131  def: ~/dev/ogsf/gs2.c:2617

## GS_moveto_real

```c
void GS_moveto_real(float *)
```

$GISBASE/include/grass/defs/ogsf.h:132  def: ~/dev/ogsf/gs2.c:2647

## GS_new_light

```c
int GS_new_light(void)
```

$GISBASE/include/grass/defs/ogsf.h:60  def: ~/dev/ogsf/gs2.c:269

## GS_new_surface

```c
int GS_new_surface(void)
```

$GISBASE/include/grass/defs/ogsf.h:59  def: ~/dev/ogsf/gs2.c:224

## GS_num_surfs

```c
int GS_num_surfs(void)
```

$GISBASE/include/grass/defs/ogsf.h:97  def: ~/dev/ogsf/gs2.c:1518

## GS_ready_draw

```c
void GS_ready_draw(void)
```

$GISBASE/include/grass/defs/ogsf.h:126  def: ~/dev/ogsf/gs2.c:2489

## GS_save_3dview

```c
int GS_save_3dview(const char *, int)
```

$GISBASE/include/grass/defs/ogsf.h:168  def: ~/dev/ogsf/gs2.c:3316

## GS_set_Narrow

```c
void GS_set_Narrow(int *, int, float *)
```

$GISBASE/include/grass/defs/ogsf.h:73  def: ~/dev/ogsf/gs2.c:565

## GS_set_SDscale

```c
int GS_set_SDscale(float)
```

$GISBASE/include/grass/defs/ogsf.h:83  def: ~/dev/ogsf/gs2.c:1065

## GS_set_SDsurf

```c
int GS_set_SDsurf(int)
```

$GISBASE/include/grass/defs/ogsf.h:82  def: ~/dev/ogsf/gs2.c:1044

## GS_set_att_const

```c
int GS_set_att_const(int, int, float)
```

$GISBASE/include/grass/defs/ogsf.h:92  def: ~/dev/ogsf/gs2.c:1406

## GS_set_att_defaults

```c
void GS_set_att_defaults(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:57  def: ~/dev/ogsf/gs2.c:173

## GS_set_cancel

```c
void GS_set_cancel(int)
```

$GISBASE/include/grass/defs/ogsf.h:186  def: ~/dev/ogsf/gsx.c:36

## GS_set_cplane

```c
void GS_set_cplane(int)
```

$GISBASE/include/grass/defs/ogsf.h:162  def: ~/dev/ogsf/gs2.c:3215

## GS_set_cplane_rot

```c
void GS_set_cplane_rot(int, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:157  def: ~/dev/ogsf/gs2.c:3123

## GS_set_cplane_trans

```c
void GS_set_cplane_trans(int, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:158  def: ~/dev/ogsf/gs2.c:3136

## GS_set_cxl_func

```c
void GS_set_cxl_func(void (*)(void))
```

$GISBASE/include/grass/defs/ogsf.h:187  def: ~/dev/ogsf/gsx.c:48

## GS_set_draw

```c
void GS_set_draw(int)
```

$GISBASE/include/grass/defs/ogsf.h:125  def: ~/dev/ogsf/gs2.c:2463

## GS_set_drawmode

```c
int GS_set_drawmode(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:111  def: ~/dev/ogsf/gs2.c:2085

## GS_set_drawres

```c
int GS_set_drawres(int, int, int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:116  def: ~/dev/ogsf/gs2.c:2223

## GS_set_exag

```c
void GS_set_exag(int, float)
```

$GISBASE/include/grass/defs/ogsf.h:105  def: ~/dev/ogsf/gs2.c:1955

## GS_set_fencecolor

```c
void GS_set_fencecolor(int)
```

$GISBASE/include/grass/defs/ogsf.h:165  def: ~/dev/ogsf/gs2.c:3256

## GS_set_focus

```c
void GS_set_focus(float *)
```

$GISBASE/include/grass/defs/ogsf.h:128  def: ~/dev/ogsf/gs2.c:2521

## GS_set_focus_center_map

```c
void GS_set_focus_center_map(int)
```

$GISBASE/include/grass/defs/ogsf.h:130  def: ~/dev/ogsf/gs2.c:2582

## GS_set_focus_real

```c
void GS_set_focus_real(float *)
```

$GISBASE/include/grass/defs/ogsf.h:133  def: ~/dev/ogsf/gs2.c:2539

## GS_set_fov

```c
void GS_set_fov(int)
```

$GISBASE/include/grass/defs/ogsf.h:142  def: ~/dev/ogsf/gs2.c:2842

## GS_set_global_exag

```c
void GS_set_global_exag(float)
```

$GISBASE/include/grass/defs/ogsf.h:106  def: ~/dev/ogsf/gs2.c:1979

## GS_set_infocus

```c
void GS_set_infocus(void)
```

$GISBASE/include/grass/defs/ogsf.h:152  def: ~/dev/ogsf/gs2.c:2966

## GS_set_light_reset

```c
void GS_set_light_reset(int)
```

$GISBASE/include/grass/defs/ogsf.h:61  def: ~/dev/ogsf/gs2.c:251

## GS_set_maskmode

```c
int GS_set_maskmode(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:93  def: ~/dev/ogsf/gs2.c:1430

## GS_set_nofocus

```c
void GS_set_nofocus(void)
```

$GISBASE/include/grass/defs/ogsf.h:151  def: ~/dev/ogsf/gs2.c:2952

## GS_set_nozero

```c
void GS_set_nozero(int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:113  def: ~/dev/ogsf/gs2.c:2133

## GS_set_rotation

```c
void GS_set_rotation(double, double, double, double)
```

$GISBASE/include/grass/defs/ogsf.h:143  def: ~/dev/ogsf/gs2.c:2886

## GS_set_rotation_matrix

```c
void GS_set_rotation_matrix(double *)
```

$GISBASE/include/grass/defs/ogsf.h:145  def: ~/dev/ogsf/gs2.c:2940

## GS_set_trans

```c
void GS_set_trans(int, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:121  def: ~/dev/ogsf/gs2.c:2393

## GS_set_twist

```c
void GS_set_twist(int)
```

$GISBASE/include/grass/defs/ogsf.h:150  def: ~/dev/ogsf/gs2.c:2876

## GS_set_viewdir

```c
void GS_set_viewdir(float *)
```

$GISBASE/include/grass/defs/ogsf.h:141  def: ~/dev/ogsf/gs2.c:2822

## GS_set_viewport

```c
void GS_set_viewport(int, int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:153  def: ~/dev/ogsf/gs2.c:2980

## GS_set_wire_color

```c
void GS_set_wire_color(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:108  def: ~/dev/ogsf/gs2.c:2016

## GS_setall_drawmode

```c
int GS_setall_drawmode(int)
```

$GISBASE/include/grass/defs/ogsf.h:110  def: ~/dev/ogsf/gs2.c:2063

## GS_setall_drawres

```c
int GS_setall_drawres(int, int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:115  def: ~/dev/ogsf/gs2.c:2200

## GS_setlight_ambient

```c
void GS_setlight_ambient(int, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:65  def: ~/dev/ogsf/gs2.c:401

## GS_setlight_color

```c
void GS_setlight_color(int, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:64  def: ~/dev/ogsf/gs2.c:357

## GS_setlight_position

```c
void GS_setlight_position(int, float, float, float, int)
```

$GISBASE/include/grass/defs/ogsf.h:63  def: ~/dev/ogsf/gs2.c:310

## GS_surf_exists

```c
int GS_surf_exists(int)
```

$GISBASE/include/grass/defs/ogsf.h:58  def: ~/dev/ogsf/gs2.c:195

## GS_switchlight

```c
void GS_switchlight(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:68  def: ~/dev/ogsf/gs2.c:471

## GS_transp_is_set

```c
int GS_transp_is_set(void)
```

$GISBASE/include/grass/defs/ogsf.h:69  def: ~/dev/ogsf/gs2.c:490

## GS_unset_SDsurf

```c
void GS_unset_SDsurf(void)
```

$GISBASE/include/grass/defs/ogsf.h:81  def: ~/dev/ogsf/gs2.c:1028

## GS_unset_att

```c
int GS_unset_att(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:91  def: ~/dev/ogsf/gs2.c:1387

## GS_unset_cplane

```c
void GS_unset_cplane(int)
```

$GISBASE/include/grass/defs/ogsf.h:163  def: ~/dev/ogsf/gs2.c:3227

## GS_unset_rotation

```c
void GS_unset_rotation(void)
```

$GISBASE/include/grass/defs/ogsf.h:147  def: ~/dev/ogsf/gs2.c:2900

## GS_update_curmask

```c
int GS_update_curmask(int)
```

$GISBASE/include/grass/defs/ogsf.h:79  def: ~/dev/ogsf/gs2.c:992

## GS_update_normals

```c
int GS_update_normals(int)
```

$GISBASE/include/grass/defs/ogsf.h:86  def: ~/dev/ogsf/gs2.c:1114

## GS_v2dir

```c
void GS_v2dir(float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:202  def: ~/dev/ogsf/gs_util.c:378

## GS_v2norm

```c
int GS_v2norm(float *)
```

$GISBASE/include/grass/defs/ogsf.h:198  def: ~/dev/ogsf/gs_util.c:267

## GS_v3add

```c
void GS_v3add(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:194  def: ~/dev/ogsf/gs_util.c:191

## GS_v3cross

```c
void GS_v3cross(float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:203  def: ~/dev/ogsf/gs_util.c:399

## GS_v3dir

```c
int GS_v3dir(float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:201  def: ~/dev/ogsf/gs_util.c:347

## GS_v3eq

```c
void GS_v3eq(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:193  def: ~/dev/ogsf/gs_util.c:174

## GS_v3mag

```c
void GS_v3mag(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:204  def: ~/dev/ogsf/gs_util.c:414

## GS_v3mult

```c
void GS_v3mult(float *, float)
```

$GISBASE/include/grass/defs/ogsf.h:196  def: ~/dev/ogsf/gs_util.c:225

## GS_v3norm

```c
int GS_v3norm(float *)
```

$GISBASE/include/grass/defs/ogsf.h:197  def: ~/dev/ogsf/gs_util.c:242

## GS_v3normalize

```c
int GS_v3normalize(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:200  def: ~/dev/ogsf/gs_util.c:317

## GS_v3sub

```c
void GS_v3sub(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:195  def: ~/dev/ogsf/gs_util.c:208

## GS_write_ppm

```c
int GS_write_ppm(const char *)
```

$GISBASE/include/grass/defs/ogsf.h:450  def: ~/dev/ogsf/gsd_img_ppm.c:37

## GS_write_tif

```c
int GS_write_tif(const char *)
```

$GISBASE/include/grass/defs/ogsf.h:453  def: ~/dev/ogsf/gsd_img_tif.c:49

## GS_write_zoom

```c
int GS_write_zoom(const char *, unsigned int, unsigned int)
```

$GISBASE/include/grass/defs/ogsf.h:175  def: ~/dev/ogsf/gsd_img_ppm.c:83

## GS_zoom_setup

```c
void GS_zoom_setup(int *, int *, int *, int *, int *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:174  def: ~/dev/ogsf/gs2.c:2771

## GVL_Get_ClientData

```c
void *GVL_Get_ClientData(int)
```

$GISBASE/include/grass/defs/ogsf.h:252  def: ~/dev/ogsf/gvl2.c:500

## GVL_Set_ClientData

```c
int GVL_Set_ClientData(int, void *)
```

$GISBASE/include/grass/defs/ogsf.h:251  def: ~/dev/ogsf/gvl2.c:477

## GVL_alldraw_vol

```c
void GVL_alldraw_vol(void)
```

$GISBASE/include/grass/defs/ogsf.h:249  def: ~/dev/ogsf/gvl2.c:443

## GVL_alldraw_wire

```c
void GVL_alldraw_wire(void)
```

$GISBASE/include/grass/defs/ogsf.h:250  def: ~/dev/ogsf/gvl2.c:457

## GVL_delete_vol

```c
int GVL_delete_vol(int)
```

$GISBASE/include/grass/defs/ogsf.h:241  def: ~/dev/ogsf/gvl2.c:206

## GVL_draw_vol

```c
void GVL_draw_vol(int)
```

$GISBASE/include/grass/defs/ogsf.h:247  def: ~/dev/ogsf/gvl2.c:404

## GVL_draw_wire

```c
void GVL_draw_wire(int)
```

$GISBASE/include/grass/defs/ogsf.h:248  def: ~/dev/ogsf/gvl2.c:425

## GVL_get_dims

```c
void GVL_get_dims(int, int *, int *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:253  def: ~/dev/ogsf/gvl2.c:305

## GVL_get_region

```c
int GVL_get_region(float *, float *, float *, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:235  def: ~/dev/ogsf/gvl2.c:75

## GVL_get_trans

```c
int GVL_get_trans(int, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:245  def: ~/dev/ogsf/gvl2.c:361

## GVL_get_vol_list

```c
int *GVL_get_vol_list(int *)
```

$GISBASE/include/grass/defs/ogsf.h:240  def: ~/dev/ogsf/gvl2.c:177

## GVL_get_volname

```c
int GVL_get_volname(int, char *)
```

$GISBASE/include/grass/defs/ogsf.h:243  def: ~/dev/ogsf/gvl2.c:282

## GVL_get_window

```c
void *GVL_get_window(void)
```

$GISBASE/include/grass/defs/ogsf.h:236  def: ~/dev/ogsf/gvl2.c:94

## GVL_init_region

```c
void GVL_init_region(void)
```

$GISBASE/include/grass/defs/ogsf.h:234  def: ~/dev/ogsf/gvl2.c:53

## GVL_isosurf_add

```c
int GVL_isosurf_add(int)
```

$GISBASE/include/grass/defs/ogsf.h:262  def: ~/dev/ogsf/gvl2.c:663

## GVL_isosurf_del

```c
int GVL_isosurf_del(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:263  def: ~/dev/ogsf/gvl2.c:700

## GVL_isosurf_get_att

```c
int GVL_isosurf_get_att(int, int, int, int *, float *, char *)
```

$GISBASE/include/grass/defs/ogsf.h:264  def: ~/dev/ogsf/gvl2.c:811

## GVL_isosurf_get_drawmode

```c
int GVL_isosurf_get_drawmode(int, int *)
```

$GISBASE/include/grass/defs/ogsf.h:260  def: ~/dev/ogsf/gvl2.c:614

## GVL_isosurf_get_drawres

```c
void GVL_isosurf_get_drawres(int, int *, int *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:258  def: ~/dev/ogsf/gvl2.c:551

## GVL_isosurf_get_flags

```c
int GVL_isosurf_get_flags(int, int, int *)
```

$GISBASE/include/grass/defs/ogsf.h:268  def: ~/dev/ogsf/gvl2.c:953

## GVL_isosurf_get_maskmode

```c
int GVL_isosurf_get_maskmode(int, int, int *)
```

$GISBASE/include/grass/defs/ogsf.h:272  def: ~/dev/ogsf/gvl2.c:1058

## GVL_isosurf_move_down

```c
int GVL_isosurf_move_down(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:257  def: ~/dev/ogsf/gvl2.c:773

## GVL_isosurf_move_up

```c
int GVL_isosurf_move_up(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:256  def: ~/dev/ogsf/gvl2.c:739

## GVL_isosurf_num_isosurfs

```c
int GVL_isosurf_num_isosurfs(int)
```

$GISBASE/include/grass/defs/ogsf.h:270  def: ~/dev/ogsf/gvl2.c:1004

## GVL_isosurf_set_att_const

```c
int GVL_isosurf_set_att_const(int, int, int, float)
```

$GISBASE/include/grass/defs/ogsf.h:266  def: ~/dev/ogsf/gvl2.c:886

## GVL_isosurf_set_att_map

```c
int GVL_isosurf_set_att_map(int, int, int, const char *)
```

$GISBASE/include/grass/defs/ogsf.h:267  def: ~/dev/ogsf/gvl2.c:924

## GVL_isosurf_set_drawmode

```c
int GVL_isosurf_set_drawmode(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:261  def: ~/dev/ogsf/gvl2.c:638

## GVL_isosurf_set_drawres

```c
int GVL_isosurf_set_drawres(int, int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:259  def: ~/dev/ogsf/gvl2.c:577

## GVL_isosurf_set_flags

```c
int GVL_isosurf_set_flags(int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:269  def: ~/dev/ogsf/gvl2.c:979

## GVL_isosurf_set_maskmode

```c
int GVL_isosurf_set_maskmode(int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:271  def: ~/dev/ogsf/gvl2.c:1031

## GVL_isosurf_unset_att

```c
int GVL_isosurf_unset_att(int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:265  def: ~/dev/ogsf/gvl2.c:851

## GVL_libinit

```c
void GVL_libinit(void)
```

$GISBASE/include/grass/defs/ogsf.h:233  def: ~/dev/ogsf/gvl2.c:33

## GVL_load_vol

```c
int GVL_load_vol(int, const char *)
```

$GISBASE/include/grass/defs/ogsf.h:242  def: ~/dev/ogsf/gvl2.c:252

## GVL_new_vol

```c
int GVL_new_vol(void)
```

$GISBASE/include/grass/defs/ogsf.h:238  def: ~/dev/ogsf/gvl2.c:132

## GVL_num_vols

```c
int GVL_num_vols(void)
```

$GISBASE/include/grass/defs/ogsf.h:239  def: ~/dev/ogsf/gvl2.c:162

## GVL_set_draw_wire

```c
void GVL_set_draw_wire(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:246  def: ~/dev/ogsf/gvl2.c:384

## GVL_set_focus_center_map

```c
void GVL_set_focus_center_map(int)
```

$GISBASE/include/grass/defs/ogsf.h:254  def: ~/dev/ogsf/gvl2.c:518

## GVL_set_trans

```c
void GVL_set_trans(int, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:244  def: ~/dev/ogsf/gvl2.c:335

## GVL_slice_add

```c
int GVL_slice_add(int)
```

$GISBASE/include/grass/defs/ogsf.h:282  def: ~/dev/ogsf/gvl2.c:1196

## GVL_slice_del

```c
int GVL_slice_del(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:283  def: ~/dev/ogsf/gvl2.c:1232

## GVL_slice_get_drawmode

```c
int GVL_slice_get_drawmode(int, int *)
```

$GISBASE/include/grass/defs/ogsf.h:280  def: ~/dev/ogsf/gvl2.c:1147

## GVL_slice_get_drawres

```c
void GVL_slice_get_drawres(int, int *, int *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:276  def: ~/dev/ogsf/gvl2.c:1084

## GVL_slice_get_pos

```c
int GVL_slice_get_pos(int, int, float *, float *, float *, float *, float *, float *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:285  def: ~/dev/ogsf/gvl2.c:1365

## GVL_slice_get_transp

```c
int GVL_slice_get_transp(int, int, int *)
```

$GISBASE/include/grass/defs/ogsf.h:277  def: ~/dev/ogsf/gvl2.c:1485

## GVL_slice_move_down

```c
int GVL_slice_move_down(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:275  def: ~/dev/ogsf/gvl2.c:1305

## GVL_slice_move_up

```c
int GVL_slice_move_up(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:274  def: ~/dev/ogsf/gvl2.c:1271

## GVL_slice_num_slices

```c
int GVL_slice_num_slices(int)
```

$GISBASE/include/grass/defs/ogsf.h:284  def: ~/dev/ogsf/gvl2.c:1338

## GVL_slice_set_drawmode

```c
int GVL_slice_set_drawmode(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:281  def: ~/dev/ogsf/gvl2.c:1171

## GVL_slice_set_drawres

```c
int GVL_slice_set_drawres(int, int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:279  def: ~/dev/ogsf/gvl2.c:1110

## GVL_slice_set_pos

```c
int GVL_slice_set_pos(int, int, float, float, float, float, float, float, int)
```

$GISBASE/include/grass/defs/ogsf.h:287  def: ~/dev/ogsf/gvl2.c:1425

## GVL_slice_set_transp

```c
int GVL_slice_set_transp(int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:278  def: ~/dev/ogsf/gvl2.c:1511

## GVL_vol_exists

```c
int GVL_vol_exists(int)
```

$GISBASE/include/grass/defs/ogsf.h:237  def: ~/dev/ogsf/gvl2.c:107

## GV_Get_ClientData

```c
void *GV_Get_ClientData(int)
```

$GISBASE/include/grass/defs/ogsf.h:230  def: ~/dev/ogsf/gv2.c:588

## GV_Set_ClientData

```c
int GV_Set_ClientData(int, void *)
```

$GISBASE/include/grass/defs/ogsf.h:229  def: ~/dev/ogsf/gv2.c:566

## GV_alldraw_fastvect

```c
void GV_alldraw_fastvect(void)
```

$GISBASE/include/grass/defs/ogsf.h:227  def: ~/dev/ogsf/gv2.c:546

## GV_alldraw_vect

```c
void GV_alldraw_vect(void)
```

$GISBASE/include/grass/defs/ogsf.h:226  def: ~/dev/ogsf/gv2.c:504

## GV_delete_vector

```c
int GV_delete_vector(int)
```

$GISBASE/include/grass/defs/ogsf.h:212  def: ~/dev/ogsf/gv2.c:127

## GV_draw_fastvect

```c
void GV_draw_fastvect(int)
```

$GISBASE/include/grass/defs/ogsf.h:228  def: ~/dev/ogsf/gv2.c:522

## GV_draw_vect

```c
void GV_draw_vect(int)
```

$GISBASE/include/grass/defs/ogsf.h:225  def: ~/dev/ogsf/gv2.c:480

## GV_get_style

```c
int GV_get_style(int, int *, int *, int *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:216  def: ~/dev/ogsf/gv2.c:255

## GV_get_trans

```c
int GV_get_trans(int, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:221  def: ~/dev/ogsf/gv2.c:364

## GV_get_vect_list

```c
int *GV_get_vect_list(int *)
```

$GISBASE/include/grass/defs/ogsf.h:211  def: ~/dev/ogsf/gv2.c:97

## GV_get_vectname

```c
int GV_get_vectname(int, char **)
```

$GISBASE/include/grass/defs/ogsf.h:214  def: ~/dev/ogsf/gv2.c:202

## GV_load_vector

```c
int GV_load_vector(int, const char *)
```

$GISBASE/include/grass/defs/ogsf.h:213  def: ~/dev/ogsf/gv2.c:170

## GV_new_vector

```c
int GV_new_vector(void)
```

$GISBASE/include/grass/defs/ogsf.h:209  def: ~/dev/ogsf/gv2.c:59

## GV_num_vects

```c
int GV_num_vects(void)
```

$GISBASE/include/grass/defs/ogsf.h:210  def: ~/dev/ogsf/gv2.c:82

## GV_select_surf

```c
int GV_select_surf(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:222  def: ~/dev/ogsf/gv2.c:391

## GV_set_style

```c
int GV_set_style(int, int, int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:215  def: ~/dev/ogsf/gv2.c:227

## GV_set_style_thematic

```c
int GV_set_style_thematic(int, int, const char *, const char *, struct Colors *)
```

$GISBASE/include/grass/defs/ogsf.h:217  def: ~/dev/ogsf/gv2.c:285

## GV_set_trans

```c
void GV_set_trans(int, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:220  def: ~/dev/ogsf/gv2.c:341

## GV_surf_is_selected

```c
int GV_surf_is_selected(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:224  def: ~/dev/ogsf/gv2.c:457

## GV_unselect_surf

```c
int GV_unselect_surf(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:223  def: ~/dev/ogsf/gv2.c:420

## GV_unset_style_thematic

```c
int GV_unset_style_thematic(int)
```

$GISBASE/include/grass/defs/ogsf.h:219  def: ~/dev/ogsf/gv2.c:318

## GV_vect_exists

```c
int GV_vect_exists(int)
```

$GISBASE/include/grass/defs/ogsf.h:208  def: ~/dev/ogsf/gv2.c:34

## Gp_load_sites

```c
geopoint *Gp_load_sites(const char *, int *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:291  def: ~/dev/ogsf/gp3.c:43

## Gp_load_sites_thematic

```c
int Gp_load_sites_thematic(geosite *, struct Colors *)
```

$GISBASE/include/grass/defs/ogsf.h:292  def: ~/dev/ogsf/gp3.c:179

## Gp_set_color

```c
int Gp_set_color(const char *, geopoint *)
```

$GISBASE/include/grass/defs/ogsf.h:290

## Gs_build_256lookup

```c
int Gs_build_256lookup(const char *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:306  def: ~/dev/ogsf/gs3.c:572

## Gs_distance

```c
double Gs_distance(double *, double *)
```

$GISBASE/include/grass/defs/ogsf.h:295  def: ~/dev/ogsf/gs3.c:75

## Gs_get_cat_label

```c
int Gs_get_cat_label(const char *, int, int, char *)
```

$GISBASE/include/grass/defs/ogsf.h:309  def: ~/dev/ogsf/gs3.c:772

## Gs_load_3dview

```c
int Gs_load_3dview(const char *, geoview *, geodisplay *, struct Cell_head *, const geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:312  def: ~/dev/ogsf/gs3.c:947

## Gs_loadmap_as_bitmap

```c
int Gs_loadmap_as_bitmap(struct Cell_head *, const char *, struct BM *)
```

$GISBASE/include/grass/defs/ogsf.h:305  def: ~/dev/ogsf/gs3.c:512

## Gs_loadmap_as_char

```c
int Gs_loadmap_as_char(struct Cell_head *, const char *, unsigned char *, struct BM *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:303  def: ~/dev/ogsf/gs3.c:411

## Gs_loadmap_as_float

```c
int Gs_loadmap_as_float(struct Cell_head *, const char *, float *, struct BM *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:296  def: ~/dev/ogsf/gs3.c:105

## Gs_loadmap_as_int

```c
int Gs_loadmap_as_int(struct Cell_head *, const char *, int *, struct BM *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:298  def: ~/dev/ogsf/gs3.c:170

## Gs_loadmap_as_short

```c
int Gs_loadmap_as_short(struct Cell_head *, const char *, short *, struct BM *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:301  def: ~/dev/ogsf/gs3.c:305

## Gs_numtype

```c
int Gs_numtype(const char *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:300  def: ~/dev/ogsf/gs3.c:223

## Gs_pack_colors

```c
void Gs_pack_colors(const char *, int *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:307  def: ~/dev/ogsf/gs3.c:633

## Gs_pack_colors_float

```c
void Gs_pack_colors_float(const char *, float *, int *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:308  def: ~/dev/ogsf/gs3.c:701

## Gs_save_3dview

```c
int Gs_save_3dview(const char *, geoview *, geodisplay *, struct Cell_head *, geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:310  def: ~/dev/ogsf/gs3.c:848

## Gs_update_attrange

```c
int Gs_update_attrange(geosurf *, int)
```

$GISBASE/include/grass/defs/ogsf.h:314  def: ~/dev/ogsf/gs3.c:1080

## Gv_load_vect

```c
geoline *Gv_load_vect(const char *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:317  def: ~/dev/ogsf/gv3.c:45

## Gv_load_vect_thematic

```c
int Gv_load_vect_thematic(geovect *, struct Colors *)
```

$GISBASE/include/grass/defs/ogsf.h:318  def: ~/dev/ogsf/gv3.c:317

## Gvl_get_color_for_value

```c
int Gvl_get_color_for_value(void *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:705  def: ~/dev/ogsf/gvl3.c:78

## Gvl_load_colors_data

```c
int Gvl_load_colors_data(void **, const char *)
```

$GISBASE/include/grass/defs/ogsf.h:703  def: ~/dev/ogsf/gvl3.c:30

## Gvl_unload_colors_data

```c
int Gvl_unload_colors_data(void *)
```

$GISBASE/include/grass/defs/ogsf.h:704  def: ~/dev/ogsf/gvl3.c:61

## P3toPlane

```c
int P3toPlane(Point3, Point3, Point3, float *)
```

$GISBASE/include/grass/defs/ogsf.h:603  def: ~/dev/ogsf/gsdrape.c:1331

## P_popmatrix

```c
int P_popmatrix(void)
```

$GISBASE/include/grass/defs/ogsf.h:684  def: ~/dev/ogsf/trans.c:184

## P_pushmatrix

```c
int P_pushmatrix(void)
```

$GISBASE/include/grass/defs/ogsf.h:683  def: ~/dev/ogsf/trans.c:163

## P_rot

```c
void P_rot(float, char)
```

$GISBASE/include/grass/defs/ogsf.h:685  def: ~/dev/ogsf/trans.c:204

## P_scale

```c
void P_scale(float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:681  def: ~/dev/ogsf/trans.c:61

## P_transform

```c
void P_transform(int, float (*)[4], float (*)[4])
```

$GISBASE/include/grass/defs/ogsf.h:682  def: ~/dev/ogsf/trans.c:103

## Point_on_plane

```c
int Point_on_plane(Point3, Point3, Point3, Point3)
```

$GISBASE/include/grass/defs/ogsf.h:601  def: ~/dev/ogsf/gsdrape.c:1286

## RayCvxPolyhedronInt

```c
int RayCvxPolyhedronInt(Point3, Point3, double, Point4 *, int, double *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:424  def: ~/dev/ogsf/gs_query.c:380

## V3Cross

```c
int V3Cross(Point3, Point3, Point3)
```

$GISBASE/include/grass/defs/ogsf.h:604  def: ~/dev/ogsf/gsdrape.c:1361

## XY_intersect_plane

```c
int XY_intersect_plane(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:602  def: ~/dev/ogsf/gsdrape.c:1308

## calc_norm

```c
int calc_norm(geosurf *, int, int, unsigned int)
```

$GISBASE/include/grass/defs/ogsf.h:419  def: ~/dev/ogsf/gs_norms.c:202

## correct_twist

```c
void correct_twist(Keylist *)
```

$GISBASE/include/grass/defs/ogsf.h:335  def: ~/dev/ogsf/gk.c:707

## dir_to_slope_aspect

```c
void dir_to_slope_aspect(float *, float *, float *, int)
```

$GISBASE/include/grass/defs/ogsf.h:475  def: ~/dev/ogsf/gsd_objs.c:772

## do_label_display

```c
void do_label_display(GLuint, float *, const char *)
```

$GISBASE/include/grass/defs/ogsf.h:445  def: ~/dev/ogsf/gsd_fonts.c:93

## free_data_buffs

```c
size_t free_data_buffs(dataset *, int)
```

$GISBASE/include/grass/defs/ogsf.h:613  def: ~/dev/ogsf/gsds.c:389

## get_2key_neighbors

```c
double get_2key_neighbors(int, float, float, int, Keylist **, Keylist **, Keylist **)
```

$GISBASE/include/grass/defs/ogsf.h:332  def: ~/dev/ogsf/gk.c:560

## get_diag_intersects

```c
int get_diag_intersects(geosurf *, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:598  def: ~/dev/ogsf/gsdrape.c:1069

## get_horz_intersects

```c
int get_horz_intersects(geosurf *, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:597  def: ~/dev/ogsf/gsdrape.c:974

## get_key_neighbors

```c
double get_key_neighbors(int, double, double, int, Keylist **, Keylist **, Keylist **, Keylist **, Keylist **, double *, double *)
```

$GISBASE/include/grass/defs/ogsf.h:328  def: ~/dev/ogsf/gk.c:458

## get_mapatt

```c
int get_mapatt(typbuff *, int, float *)
```

$GISBASE/include/grass/defs/ogsf.h:620  def: ~/dev/ogsf/gsget.c:27

## get_txtdescender

```c
int get_txtdescender(void)
```

$GISBASE/include/grass/defs/ogsf.h:446  def: ~/dev/ogsf/gsd_fonts.c:67

## get_txtxoffset

```c
int get_txtxoffset(void)
```

$GISBASE/include/grass/defs/ogsf.h:447  def: ~/dev/ogsf/gsd_fonts.c:81

## get_vert_intersects

```c
int get_vert_intersects(geosurf *, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:596  def: ~/dev/ogsf/gsdrape.c:880

## gk_copy_key

```c
Keylist *gk_copy_key(Keylist *)
```

$GISBASE/include/grass/defs/ogsf.h:322  def: ~/dev/ogsf/gk.c:41

## gk_draw_path

```c
int gk_draw_path(Viewnode *, int, Keylist *)
```

$GISBASE/include/grass/defs/ogsf.h:336  def: ~/dev/ogsf/gk.c:745

## gk_follow_frames

```c
void gk_follow_frames(Viewnode *, int, Keylist *, int, int, int, unsigned long)
```

$GISBASE/include/grass/defs/ogsf.h:325  def: ~/dev/ogsf/gk.c:137

## gk_free_key

```c
void gk_free_key(Keylist *)
```

$GISBASE/include/grass/defs/ogsf.h:326  def: ~/dev/ogsf/gk.c:267

## gk_get_mask_sofar

```c
unsigned long gk_get_mask_sofar(float, Keylist *)
```

$GISBASE/include/grass/defs/ogsf.h:323  def: ~/dev/ogsf/gk.c:75

## gk_make_framesfromkeys

```c
Viewnode *gk_make_framesfromkeys(Keylist *, int, int, int, float)
```

$GISBASE/include/grass/defs/ogsf.h:327  def: ~/dev/ogsf/gk.c:297

## gk_make_linear_framesfromkeys

```c
Viewnode *gk_make_linear_framesfromkeys(Keylist *, int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:334  def: ~/dev/ogsf/gk.c:607

## gk_viable_keys_for_mask

```c
int gk_viable_keys_for_mask(unsigned long, Keylist *, Keylist **)
```

$GISBASE/include/grass/defs/ogsf.h:324  def: ~/dev/ogsf/gk.c:109

## gln_num_points

```c
int gln_num_points(geoline *)
```

$GISBASE/include/grass/defs/ogsf.h:638  def: ~/dev/ogsf/gv_quick.c:193

## gp_delete_site

```c
void gp_delete_site(int)
```

$GISBASE/include/grass/defs/ogsf.h:348  def: ~/dev/ogsf/gp.c:236

## gp_free_site

```c
int gp_free_site(geosite *)
```

$GISBASE/include/grass/defs/ogsf.h:349  def: ~/dev/ogsf/gp.c:259

## gp_free_sitemem

```c
void gp_free_sitemem(geosite *)
```

$GISBASE/include/grass/defs/ogsf.h:350  def: ~/dev/ogsf/gp.c:308

## gp_get_last_site

```c
geosite *gp_get_last_site(void)
```

$GISBASE/include/grass/defs/ogsf.h:342  def: ~/dev/ogsf/gp.c:93

## gp_get_new_site

```c
geosite *gp_get_new_site(void)
```

$GISBASE/include/grass/defs/ogsf.h:343  def: ~/dev/ogsf/gp.c:117

## gp_get_prev_site

```c
geosite *gp_get_prev_site(int)
```

$GISBASE/include/grass/defs/ogsf.h:340  def: ~/dev/ogsf/gp.c:54

## gp_get_site

```c
geosite *gp_get_site(int)
```

$GISBASE/include/grass/defs/ogsf.h:339  def: ~/dev/ogsf/gp.c:31

## gp_init_site

```c
int gp_init_site(geosite *)
```

$GISBASE/include/grass/defs/ogsf.h:347  def: ~/dev/ogsf/gp.c:220

## gp_num_sites

```c
int gp_num_sites(void)
```

$GISBASE/include/grass/defs/ogsf.h:341  def: ~/dev/ogsf/gp.c:74

## gp_set_defaults

```c
int gp_set_defaults(geosite *)
```

$GISBASE/include/grass/defs/ogsf.h:345  def: ~/dev/ogsf/gp.c:187

## gp_set_drapesurfs

```c
void gp_set_drapesurfs(geosite *, int *, int)
```

$GISBASE/include/grass/defs/ogsf.h:351  def: ~/dev/ogsf/gp.c:353

## gp_update_drapesurfs

```c
void gp_update_drapesurfs(void)
```

$GISBASE/include/grass/defs/ogsf.h:344  def: ~/dev/ogsf/gp.c:155

## gpd_2dsite

```c
int gpd_2dsite(geosite *, geosurf *, int)
```

$GISBASE/include/grass/defs/ogsf.h:356  def: ~/dev/ogsf/gpd.c:213

## gpd_3dsite

```c
int gpd_3dsite(geosite *, float, float, int)
```

$GISBASE/include/grass/defs/ogsf.h:357  def: ~/dev/ogsf/gpd.c:310

## gpd_obj

```c
void gpd_obj(geosurf *, gvstyle *, Point3)
```

$GISBASE/include/grass/defs/ogsf.h:355  def: ~/dev/ogsf/gpd.c:68

## gs_att_is_set

```c
int gs_att_is_set(geosurf *, IFLAG)
```

$GISBASE/include/grass/defs/ogsf.h:366  def: ~/dev/ogsf/gs.c:146

## gs_calc_normals

```c
int gs_calc_normals(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:418  def: ~/dev/ogsf/gs_norms.c:120

## gs_clip_segment

```c
int gs_clip_segment(geosurf *, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:643  def: ~/dev/ogsf/gvd.c:38

## gs_delete_surf

```c
void gs_delete_surf(int)
```

$GISBASE/include/grass/defs/ogsf.h:377  def: ~/dev/ogsf/gs.c:459

## gs_distance_onsurf

```c
int gs_distance_onsurf(geosurf *, float *, float *, float *, int)
```

$GISBASE/include/grass/defs/ogsf.h:404  def: ~/dev/ogsf/gs.c:1410

## gs_err

```c
void gs_err(const char *)
```

$GISBASE/include/grass/defs/ogsf.h:360  def: ~/dev/ogsf/gs.c:31

## gs_free_surf

```c
int gs_free_surf(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:378  def: ~/dev/ogsf/gs.c:483

## gs_free_unshared_buffs

```c
void gs_free_unshared_buffs(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:379  def: ~/dev/ogsf/gs.c:553

## gs_get_att_src

```c
int gs_get_att_src(geosurf *, int)
```

$GISBASE/include/grass/defs/ogsf.h:382  def: ~/dev/ogsf/gs.c:652

## gs_get_att_typbuff

```c
typbuff *gs_get_att_typbuff(geosurf *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:383  def: ~/dev/ogsf/gs.c:677

## gs_get_att_type

```c
int gs_get_att_type(geosurf *, int)
```

$GISBASE/include/grass/defs/ogsf.h:381  def: ~/dev/ogsf/gs.c:626

## gs_get_data_avg_zmax

```c
int gs_get_data_avg_zmax(float *)
```

$GISBASE/include/grass/defs/ogsf.h:400  def: ~/dev/ogsf/gs.c:1197

## gs_get_databounds_planes

```c
void gs_get_databounds_planes(Point4 *)
```

$GISBASE/include/grass/defs/ogsf.h:425  def: ~/dev/ogsf/gs_query.c:465

## gs_get_datacenter

```c
int gs_get_datacenter(float *)
```

$GISBASE/include/grass/defs/ogsf.h:401  def: ~/dev/ogsf/gs.c:1226

## gs_get_last_surface

```c
geosurf *gs_get_last_surface(void)
```

$GISBASE/include/grass/defs/ogsf.h:367  def: ~/dev/ogsf/gs.c:169

## gs_get_new_surface

```c
geosurf *gs_get_new_surface(void)
```

$GISBASE/include/grass/defs/ogsf.h:368  def: ~/dev/ogsf/gs.c:190

## gs_get_prev_surface

```c
geosurf *gs_get_prev_surface(int)
```

$GISBASE/include/grass/defs/ogsf.h:363  def: ~/dev/ogsf/gs.c:83

## gs_get_surf

```c
geosurf *gs_get_surf(int)
```

$GISBASE/include/grass/defs/ogsf.h:362  def: ~/dev/ogsf/gs.c:59

## gs_get_xextents

```c
int gs_get_xextents(geosurf *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:394  def: ~/dev/ogsf/gs.c:1011

## gs_get_xrange

```c
int gs_get_xrange(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:398  def: ~/dev/ogsf/gs.c:1120

## gs_get_yextents

```c
int gs_get_yextents(geosurf *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:395  def: ~/dev/ogsf/gs.c:1028

## gs_get_yrange

```c
int gs_get_yrange(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:399  def: ~/dev/ogsf/gs.c:1158

## gs_get_zextents

```c
int gs_get_zextents(geosurf *, float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:393  def: ~/dev/ogsf/gs.c:993

## gs_get_zrange

```c
int gs_get_zrange(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:397  def: ~/dev/ogsf/gs.c:1082

## gs_get_zrange0

```c
int gs_get_zrange0(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:396  def: ~/dev/ogsf/gs.c:1048

## gs_getall_surfaces

```c
int gs_getall_surfaces(geosurf **)
```

$GISBASE/include/grass/defs/ogsf.h:364  def: ~/dev/ogsf/gs.c:105

## gs_init

```c
void gs_init(void)
```

$GISBASE/include/grass/defs/ogsf.h:361  def: ~/dev/ogsf/gs.c:44

## gs_init_normbuff

```c
int gs_init_normbuff(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:370  def: ~/dev/ogsf/gs.c:304

## gs_init_surf

```c
int gs_init_surf(geosurf *, double, double, int, int, double, double)
```

$GISBASE/include/grass/defs/ogsf.h:369  def: ~/dev/ogsf/gs.c:230

## gs_los_intersect

```c
int gs_los_intersect(int, float **, float *)
```

$GISBASE/include/grass/defs/ogsf.h:423  def: ~/dev/ogsf/gs_query.c:188

## gs_los_intersect1

```c
int gs_los_intersect1(int, float (*)[3], float *)
```

$GISBASE/include/grass/defs/ogsf.h:422  def: ~/dev/ogsf/gs_query.c:48

## gs_malloc_att_buff

```c
size_t gs_malloc_att_buff(geosurf *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:384  def: ~/dev/ogsf/gs.c:713

## gs_malloc_lookup

```c
int gs_malloc_lookup(geosurf *, int)
```

$GISBASE/include/grass/defs/ogsf.h:385  def: ~/dev/ogsf/gs.c:742

## gs_mapcolor

```c
int gs_mapcolor(typbuff *, gsurf_att *, int)
```

$GISBASE/include/grass/defs/ogsf.h:392  def: ~/dev/ogsf/gs.c:964

## gs_mask_defined

```c
int gs_mask_defined(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:390  def: ~/dev/ogsf/gs.c:910

## gs_masked

```c
int gs_masked(typbuff *, int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:391  def: ~/dev/ogsf/gs.c:928

## gs_num_datah_reused

```c
int gs_num_datah_reused(int)
```

$GISBASE/include/grass/defs/ogsf.h:380  def: ~/dev/ogsf/gs.c:593

## gs_num_surfaces

```c
int gs_num_surfaces(void)
```

$GISBASE/include/grass/defs/ogsf.h:365  def: ~/dev/ogsf/gs.c:124

## gs_point_in_region

```c
int gs_point_in_region(geosurf *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:354  def: ~/dev/ogsf/gpd.c:37

## gs_point_is_masked

```c
int gs_point_is_masked(geosurf *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:403  def: ~/dev/ogsf/gs.c:1310

## gs_put_label

```c
void gs_put_label(const char *, GLuint, int, unsigned long, int *)
```

$GISBASE/include/grass/defs/ogsf.h:456  def: ~/dev/ogsf/gsd_label.c:37

## gs_set_att_const

```c
int gs_set_att_const(geosurf *, int, float)
```

$GISBASE/include/grass/defs/ogsf.h:388  def: ~/dev/ogsf/gs.c:867

## gs_set_att_src

```c
int gs_set_att_src(geosurf *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:387  def: ~/dev/ogsf/gs.c:822

## gs_set_att_type

```c
int gs_set_att_type(geosurf *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:386  def: ~/dev/ogsf/gs.c:798

## gs_set_defaults

```c
void gs_set_defaults(geosurf *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:376  def: ~/dev/ogsf/gs.c:437

## gs_set_maskmode

```c
void gs_set_maskmode(int)
```

$GISBASE/include/grass/defs/ogsf.h:389  def: ~/dev/ogsf/gs.c:895

## gs_setall_norm_needupdate

```c
int gs_setall_norm_needupdate(void)
```

$GISBASE/include/grass/defs/ogsf.h:402  def: ~/dev/ogsf/gs.c:1283

## gs_setlos_enterdata

```c
int gs_setlos_enterdata(Point3 *)
```

$GISBASE/include/grass/defs/ogsf.h:426  def: ~/dev/ogsf/gs_query.c:525

## gs_update_curmask

```c
int gs_update_curmask(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:413  def: ~/dev/ogsf/gs_bm.c:224

## gsbm_and_masks

```c
int gsbm_and_masks(struct BM *, struct BM *)
```

$GISBASE/include/grass/defs/ogsf.h:411  def: ~/dev/ogsf/gs_bm.c:195

## gsbm_make_mask

```c
struct BM *gsbm_make_mask(typbuff *, float, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:407  def: ~/dev/ogsf/gs_bm.c:31

## gsbm_or_masks

```c
int gsbm_or_masks(struct BM *, struct BM *)
```

$GISBASE/include/grass/defs/ogsf.h:409  def: ~/dev/ogsf/gs_bm.c:163

## gsbm_ornot_masks

```c
int gsbm_ornot_masks(struct BM *, struct BM *)
```

$GISBASE/include/grass/defs/ogsf.h:410  def: ~/dev/ogsf/gs_bm.c:179

## gsbm_xor_masks

```c
int gsbm_xor_masks(struct BM *, struct BM *)
```

$GISBASE/include/grass/defs/ogsf.h:412  def: ~/dev/ogsf/gs_bm.c:211

## gsbm_zero_mask

```c
void gsbm_zero_mask(struct BM *)
```

$GISBASE/include/grass/defs/ogsf.h:408  def: ~/dev/ogsf/gs_bm.c:73

## gsd_3darrow

```c
void gsd_3darrow(float *, unsigned long, float, float, float *, float)
```

$GISBASE/include/grass/defs/ogsf.h:479  def: ~/dev/ogsf/gsd_objs.c:1107

## gsd_3dcursor

```c
void gsd_3dcursor(float *)
```

$GISBASE/include/grass/defs/ogsf.h:474  def: ~/dev/ogsf/gsd_objs.c:715

## gsd_arrow

```c
int gsd_arrow(float *, unsigned long, float, float *, float, geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:477  def: ~/dev/ogsf/gsd_objs.c:944

## gsd_arrow_onsurf

```c
int gsd_arrow_onsurf(float *, float *, unsigned long, int, geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:478  def: ~/dev/ogsf/gsd_objs.c:1018

## gsd_backbuffer

```c
void gsd_backbuffer(void)
```

$GISBASE/include/grass/defs/ogsf.h:512  def: ~/dev/ogsf/gsd_prim.c:469

## gsd_backface

```c
void gsd_backface(int)
```

$GISBASE/include/grass/defs/ogsf.h:493  def: ~/dev/ogsf/gsd_prim.c:253

## gsd_bgn_legend_viewport

```c
void gsd_bgn_legend_viewport(GLint, GLint, GLint, GLint)
```

$GISBASE/include/grass/defs/ogsf.h:733  def: ~/dev/ogsf/gsd_legend.c:62

## gsd_bgnline

```c
void gsd_bgnline(void)
```

$GISBASE/include/grass/defs/ogsf.h:506  def: ~/dev/ogsf/gsd_prim.c:396

## gsd_bgnlist

```c
void gsd_bgnlist(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:536  def: ~/dev/ogsf/gsd_prim.c:1124

## gsd_bgnpolygon

```c
void gsd_bgnpolygon(void)
```

$GISBASE/include/grass/defs/ogsf.h:504  def: ~/dev/ogsf/gsd_prim.c:371

## gsd_bgnqstrip

```c
void gsd_bgnqstrip(void)
```

$GISBASE/include/grass/defs/ogsf.h:495  def: ~/dev/ogsf/gsd_prim.c:276

## gsd_bgntfan

```c
void gsd_bgntfan(void)
```

$GISBASE/include/grass/defs/ogsf.h:501  def: ~/dev/ogsf/gsd_prim.c:336

## gsd_bgntmesh

```c
void gsd_bgntmesh(void)
```

$GISBASE/include/grass/defs/ogsf.h:497  def: ~/dev/ogsf/gsd_prim.c:296

## gsd_bgntstrip

```c
void gsd_bgntstrip(void)
```

$GISBASE/include/grass/defs/ogsf.h:499  def: ~/dev/ogsf/gsd_prim.c:316

## gsd_blend

```c
void gsd_blend(int)
```

$GISBASE/include/grass/defs/ogsf.h:530  def: ~/dev/ogsf/gsd_prim.c:993

## gsd_bothbuffers

```c
void gsd_bothbuffers(void)
```

$GISBASE/include/grass/defs/ogsf.h:510  def: ~/dev/ogsf/gsd_prim.c:445

## gsd_box

```c
void gsd_box(float *, int, float *)
```

$GISBASE/include/grass/defs/ogsf.h:462  def: ~/dev/ogsf/gsd_objs.c:1471

## gsd_call_label

```c
void gsd_call_label(void)
```

$GISBASE/include/grass/defs/ogsf.h:459  def: ~/dev/ogsf/gsd_label.c:115

## gsd_calllist

```c
void gsd_calllist(int)
```

$GISBASE/include/grass/defs/ogsf.h:538  def: ~/dev/ogsf/gsd_prim.c:1172

## gsd_calllists

```c
void gsd_calllists(int)
```

$GISBASE/include/grass/defs/ogsf.h:540  def: ~/dev/ogsf/gsd_prim.c:1184

## gsd_check_focus

```c
void gsd_check_focus(geoview *)
```

$GISBASE/include/grass/defs/ogsf.h:560  def: ~/dev/ogsf/gsd_views.c:217

## gsd_checkpoint

```c
int gsd_checkpoint(float[4], int[4], int[4], double[16], double[16])
```

$GISBASE/include/grass/defs/ogsf.h:520  def: ~/dev/ogsf/gsd_prim.c:584

## gsd_checkwindow

```c
void gsd_checkwindow(int *, int *, double *, double *)
```

$GISBASE/include/grass/defs/ogsf.h:519

## gsd_circ

```c
void gsd_circ(float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:489  def: ~/dev/ogsf/gsd_prim.c:166

## gsd_coarse_surf_map

```c
int gsd_coarse_surf_map(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:574  def: ~/dev/ogsf/gsd_wire.c:568

## gsd_color_func

```c
void gsd_color_func(unsigned int)
```

$GISBASE/include/grass/defs/ogsf.h:524  def: ~/dev/ogsf/gsd_prim.c:697

## gsd_colormode

```c
void gsd_colormode(int)
```

$GISBASE/include/grass/defs/ogsf.h:487  def: ~/dev/ogsf/gsd_prim.c:97

## gsd_cplane_off

```c
void gsd_cplane_off(int)
```

$GISBASE/include/grass/defs/ogsf.h:432  def: ~/dev/ogsf/gsd_cplane.c:122

## gsd_cplane_on

```c
void gsd_cplane_on(int)
```

$GISBASE/include/grass/defs/ogsf.h:431  def: ~/dev/ogsf/gsd_cplane.c:100

## gsd_cplane_setrot

```c
void gsd_cplane_setrot(int, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:436  def: ~/dev/ogsf/gsd_cplane.c:207

## gsd_cplane_settrans

```c
void gsd_cplane_settrans(int, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:437  def: ~/dev/ogsf/gsd_cplane.c:225

## gsd_cube

```c
void gsd_cube(float *, unsigned long, float)
```

$GISBASE/include/grass/defs/ogsf.h:469  def: ~/dev/ogsf/gsd_objs.c:418

## gsd_def_clipplane

```c
void gsd_def_clipplane(int, double *)
```

$GISBASE/include/grass/defs/ogsf.h:531  def: ~/dev/ogsf/gsd_prim.c:1013

## gsd_def_cplane

```c
void gsd_def_cplane(int, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:429  def: ~/dev/ogsf/gsd_cplane.c:51

## gsd_deflight

```c
void gsd_deflight(int, struct lightdefs *)
```

$GISBASE/include/grass/defs/ogsf.h:527  def: ~/dev/ogsf/gsd_prim.c:835

## gsd_deletelist

```c
void gsd_deletelist(GLuint, int)
```

$GISBASE/include/grass/defs/ogsf.h:539  def: ~/dev/ogsf/gsd_prim.c:1152

## gsd_diamond

```c
void gsd_diamond(float *, unsigned long, float)
```

$GISBASE/include/grass/defs/ogsf.h:467  def: ~/dev/ogsf/gsd_objs.c:312

## gsd_diamond_lines

```c
void gsd_diamond_lines(void)
```

$GISBASE/include/grass/defs/ogsf.h:468  def: ~/dev/ogsf/gsd_objs.c:573

## gsd_disc

```c
void gsd_disc(float, float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:490  def: ~/dev/ogsf/gsd_prim.c:186

## gsd_display_fringe

```c
void gsd_display_fringe(geosurf *, unsigned long, float, int[4])
```

$GISBASE/include/grass/defs/ogsf.h:725  def: ~/dev/ogsf/gsd_fringe.c:47

## gsd_do_scale

```c
void gsd_do_scale(int)
```

$GISBASE/include/grass/defs/ogsf.h:563  def: ~/dev/ogsf/gsd_views.c:356

## gsd_draw_asterisk

```c
void gsd_draw_asterisk(float *, unsigned long, float)
```

$GISBASE/include/grass/defs/ogsf.h:472  def: ~/dev/ogsf/gsd_objs.c:604

## gsd_draw_box

```c
void gsd_draw_box(float *, unsigned long, float)
```

$GISBASE/include/grass/defs/ogsf.h:470  def: ~/dev/ogsf/gsd_objs.c:498

## gsd_draw_cplane

```c
void gsd_draw_cplane(int)
```

$GISBASE/include/grass/defs/ogsf.h:439  def: ~/dev/ogsf/gsd_cplane.c:292

## gsd_draw_cplane_fence

```c
void gsd_draw_cplane_fence(geosurf *, geosurf *, int)
```

$GISBASE/include/grass/defs/ogsf.h:438  def: ~/dev/ogsf/gsd_cplane.c:243

## gsd_draw_gyro

```c
void gsd_draw_gyro(float *, unsigned long, float)
```

$GISBASE/include/grass/defs/ogsf.h:473  def: ~/dev/ogsf/gsd_objs.c:663

## gsd_drawsphere

```c
void gsd_drawsphere(float *, unsigned long, float)
```

$GISBASE/include/grass/defs/ogsf.h:471  def: ~/dev/ogsf/gsd_objs.c:561

## gsd_end_legend_viewport

```c
void gsd_end_legend_viewport(void)
```

$GISBASE/include/grass/defs/ogsf.h:734  def: ~/dev/ogsf/gsd_legend.c:92

## gsd_endline

```c
void gsd_endline(void)
```

$GISBASE/include/grass/defs/ogsf.h:507  def: ~/dev/ogsf/gsd_prim.c:406

## gsd_endlist

```c
void gsd_endlist(void)
```

$GISBASE/include/grass/defs/ogsf.h:537  def: ~/dev/ogsf/gsd_prim.c:1139

## gsd_endpolygon

```c
void gsd_endpolygon(void)
```

$GISBASE/include/grass/defs/ogsf.h:505  def: ~/dev/ogsf/gsd_prim.c:386

## gsd_endqstrip

```c
void gsd_endqstrip(void)
```

$GISBASE/include/grass/defs/ogsf.h:496  def: ~/dev/ogsf/gsd_prim.c:286

## gsd_endtfan

```c
void gsd_endtfan(void)
```

$GISBASE/include/grass/defs/ogsf.h:502  def: ~/dev/ogsf/gsd_prim.c:346

## gsd_endtmesh

```c
void gsd_endtmesh(void)
```

$GISBASE/include/grass/defs/ogsf.h:498  def: ~/dev/ogsf/gsd_prim.c:306

## gsd_endtstrip

```c
void gsd_endtstrip(void)
```

$GISBASE/include/grass/defs/ogsf.h:500  def: ~/dev/ogsf/gsd_prim.c:326

## gsd_finish

```c
void gsd_finish(void)
```

$GISBASE/include/grass/defs/ogsf.h:533  def: ~/dev/ogsf/gsd_prim.c:1058

## gsd_flush

```c
void gsd_flush(void)
```

$GISBASE/include/grass/defs/ogsf.h:486  def: ~/dev/ogsf/gsd_prim.c:83

## gsd_fringe_horiz_line

```c
void gsd_fringe_horiz_line(float, geosurf *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:727  def: ~/dev/ogsf/gsd_fringe.c:223

## gsd_fringe_horiz_poly

```c
void gsd_fringe_horiz_poly(float, geosurf *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:726  def: ~/dev/ogsf/gsd_fringe.c:137

## gsd_fringe_vert_line

```c
void gsd_fringe_vert_line(float, geosurf *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:729  def: ~/dev/ogsf/gsd_fringe.c:403

## gsd_fringe_vert_poly

```c
void gsd_fringe_vert_poly(float, geosurf *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:728  def: ~/dev/ogsf/gsd_fringe.c:318

## gsd_frontbuffer

```c
void gsd_frontbuffer(void)
```

$GISBASE/include/grass/defs/ogsf.h:511  def: ~/dev/ogsf/gsd_prim.c:457

## gsd_get_cplanes

```c
int gsd_get_cplanes(Point4 *)
```

$GISBASE/include/grass/defs/ogsf.h:434  def: ~/dev/ogsf/gsd_cplane.c:158

## gsd_get_cplanes_state

```c
void gsd_get_cplanes_state(int *)
```

$GISBASE/include/grass/defs/ogsf.h:433  def: ~/dev/ogsf/gsd_cplane.c:138

## gsd_get_los

```c
int gsd_get_los(float (*)[3], short, short)
```

$GISBASE/include/grass/defs/ogsf.h:558  def: ~/dev/ogsf/gsd_views.c:41

## gsd_get_txtheight

```c
int gsd_get_txtheight(int size)
```

$GISBASE/include/grass/defs/ogsf.h:444  def: ~/dev/ogsf/gsd_fonts.c:49

## gsd_get_txtwidth

```c
int gsd_get_txtwidth(const char *, int)
```

$GISBASE/include/grass/defs/ogsf.h:443  def: ~/dev/ogsf/gsd_fonts.c:32

## gsd_get_zup

```c
void gsd_get_zup(geoview *, double *)
```

$GISBASE/include/grass/defs/ogsf.h:561  def: ~/dev/ogsf/gsd_views.c:241

## gsd_getfc

```c
int gsd_getfc(void)
```

$GISBASE/include/grass/defs/ogsf.h:552  def: ~/dev/ogsf/gsd_surf.c:1213

## gsd_getimage

```c
int gsd_getimage(unsigned char **, unsigned int *, unsigned int *)
```

$GISBASE/include/grass/defs/ogsf.h:529  def: ~/dev/ogsf/gsd_prim.c:901

## gsd_getshademodel

```c
int gsd_getshademodel(void)
```

$GISBASE/include/grass/defs/ogsf.h:509  def: ~/dev/ogsf/gsd_prim.c:437

## gsd_getwindow

```c
void gsd_getwindow(int *, int *, double *, double *)
```

$GISBASE/include/grass/defs/ogsf.h:541  def: ~/dev/ogsf/gsd_prim.c:553

## gsd_init_lightmodel

```c
void gsd_init_lightmodel(void)
```

$GISBASE/include/grass/defs/ogsf.h:525  def: ~/dev/ogsf/gsd_prim.c:718

## gsd_line_onsurf

```c
void gsd_line_onsurf(geosurf *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:464  def: ~/dev/ogsf/gsd_objs.c:167

## gsd_linewidth

```c
void gsd_linewidth(short)
```

$GISBASE/include/grass/defs/ogsf.h:494  def: ~/dev/ogsf/gsd_prim.c:266

## gsd_litvert_func

```c
void gsd_litvert_func(float *, unsigned long, float *)
```

$GISBASE/include/grass/defs/ogsf.h:521  def: ~/dev/ogsf/gsd_prim.c:656

## gsd_litvert_func2

```c
void gsd_litvert_func2(float *, unsigned long, float *)
```

$GISBASE/include/grass/defs/ogsf.h:522  def: ~/dev/ogsf/gsd_prim.c:672

## gsd_make_nice_number

```c
int gsd_make_nice_number(float *)
```

$GISBASE/include/grass/defs/ogsf.h:735  def: ~/dev/ogsf/gsd_legend.c:154

## gsd_makelist

```c
int gsd_makelist(void)
```

$GISBASE/include/grass/defs/ogsf.h:535  def: ~/dev/ogsf/gsd_prim.c:1093

## gsd_model2real

```c
void gsd_model2real(Point3)
```

$GISBASE/include/grass/defs/ogsf.h:565  def: ~/dev/ogsf/gsd_views.c:394

## gsd_model2surf

```c
void gsd_model2surf(geosurf *, Point3)
```

$GISBASE/include/grass/defs/ogsf.h:566  def: ~/dev/ogsf/gsd_views.c:415

## gsd_nline_onsurf

```c
int gsd_nline_onsurf(geosurf *, float *, float *, float *, int)
```

$GISBASE/include/grass/defs/ogsf.h:465  def: ~/dev/ogsf/gsd_objs.c:212

## gsd_norm_arrows

```c
int gsd_norm_arrows(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:555  def: ~/dev/ogsf/gsd_surf.c:1801

## gsd_north_arrow

```c
int gsd_north_arrow(float *, float, GLuint, unsigned long, unsigned long)
```

$GISBASE/include/grass/defs/ogsf.h:476  def: ~/dev/ogsf/gsd_objs.c:847

## gsd_ortho_wall

```c
int gsd_ortho_wall(int, int, geosurf **, Point3 **, float *)
```

$GISBASE/include/grass/defs/ogsf.h:553  def: ~/dev/ogsf/gsd_surf.c:1319

## gsd_plus

```c
void gsd_plus(float *, int, float)
```

$GISBASE/include/grass/defs/ogsf.h:463  def: ~/dev/ogsf/gsd_objs.c:130

## gsd_popmatrix

```c
void gsd_popmatrix(void)
```

$GISBASE/include/grass/defs/ogsf.h:514  def: ~/dev/ogsf/gsd_prim.c:500

## gsd_pushmatrix

```c
void gsd_pushmatrix(void)
```

$GISBASE/include/grass/defs/ogsf.h:515  def: ~/dev/ogsf/gsd_prim.c:510

## gsd_put_legend

```c
GLuint gsd_put_legend(const char *, GLuint, int, int *, float *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:732  def: ~/dev/ogsf/gsd_legend.c:202

## gsd_real2model

```c
void gsd_real2model(Point3)
```

$GISBASE/include/grass/defs/ogsf.h:564  def: ~/dev/ogsf/gsd_views.c:374

## gsd_real2surf

```c
void gsd_real2surf(geosurf *, Point3)
```

$GISBASE/include/grass/defs/ogsf.h:569  def: ~/dev/ogsf/gsd_views.c:482

## gsd_remove_all

```c
void gsd_remove_all(void)
```

$GISBASE/include/grass/defs/ogsf.h:458  def: ~/dev/ogsf/gsd_label.c:103

## gsd_remove_curr

```c
void gsd_remove_curr(void)
```

$GISBASE/include/grass/defs/ogsf.h:457  def: ~/dev/ogsf/gsd_label.c:90

## gsd_rot

```c
void gsd_rot(float, char)
```

$GISBASE/include/grass/defs/ogsf.h:518  def: ~/dev/ogsf/gsd_prim.c:604

## gsd_scale

```c
void gsd_scale(float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:516  def: ~/dev/ogsf/gsd_prim.c:524

## gsd_scalebar

```c
int gsd_scalebar(float *, float, GLuint, unsigned long, unsigned long)
```

$GISBASE/include/grass/defs/ogsf.h:480  def: ~/dev/ogsf/gsd_objs.c:1189

## gsd_scalebar_v2

```c
int gsd_scalebar_v2(float *, float, GLuint, unsigned long, unsigned long)
```

$GISBASE/include/grass/defs/ogsf.h:481  def: ~/dev/ogsf/gsd_objs.c:1278

## gsd_set_clipplane

```c
void gsd_set_clipplane(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:532  def: ~/dev/ogsf/gsd_prim.c:1040

## gsd_set_font

```c
GLuint gsd_set_font(const char *)
```

$GISBASE/include/grass/defs/ogsf.h:442

## gsd_set_material

```c
void gsd_set_material(int, int, float, float, int)
```

$GISBASE/include/grass/defs/ogsf.h:526  def: ~/dev/ogsf/gsd_prim.c:802

## gsd_set_view

```c
void gsd_set_view(geoview *, geodisplay *)
```

$GISBASE/include/grass/defs/ogsf.h:559  def: ~/dev/ogsf/gsd_views.c:101, ~/dev/ogsf/gsd_views.c:147

## gsd_setfc

```c
void gsd_setfc(int)
```

$GISBASE/include/grass/defs/ogsf.h:551  def: ~/dev/ogsf/gsd_surf.c:1201

## gsd_shademodel

```c
void gsd_shademodel(int)
```

$GISBASE/include/grass/defs/ogsf.h:508  def: ~/dev/ogsf/gsd_prim.c:418

## gsd_sphere

```c
void gsd_sphere(float *, float)
```

$GISBASE/include/grass/defs/ogsf.h:491  def: ~/dev/ogsf/gsd_prim.c:206

## gsd_surf

```c
int gsd_surf(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:545  def: ~/dev/ogsf/gsd_surf.c:76

## gsd_surf2model

```c
void gsd_surf2model(Point3)
```

$GISBASE/include/grass/defs/ogsf.h:567  def: ~/dev/ogsf/gsd_views.c:443

## gsd_surf2real

```c
void gsd_surf2real(geosurf *, Point3)
```

$GISBASE/include/grass/defs/ogsf.h:568  def: ~/dev/ogsf/gsd_views.c:466

## gsd_surf_const

```c
int gsd_surf_const(geosurf *, float)
```

$GISBASE/include/grass/defs/ogsf.h:547  def: ~/dev/ogsf/gsd_surf.c:725

## gsd_surf_func

```c
int gsd_surf_func(geosurf *, int (*)(void))
```

$GISBASE/include/grass/defs/ogsf.h:548  def: ~/dev/ogsf/gsd_surf.c:1086

## gsd_surf_map

```c
int gsd_surf_map(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:546  def: ~/dev/ogsf/gsd_surf.c:2057

## gsd_swapbuffers

```c
void gsd_swapbuffers(void)
```

$GISBASE/include/grass/defs/ogsf.h:513  def: ~/dev/ogsf/gsd_prim.c:481

## gsd_swaptmesh

```c
void gsd_swaptmesh(void)
```

$GISBASE/include/grass/defs/ogsf.h:503  def: ~/dev/ogsf/gsd_prim.c:356

## gsd_switchlight

```c
void gsd_switchlight(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:528  def: ~/dev/ogsf/gsd_prim.c:876

## gsd_translate

```c
void gsd_translate(float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:517  def: ~/dev/ogsf/gsd_prim.c:538

## gsd_triangulated_wall

```c
int gsd_triangulated_wall(int, int, geosurf *, geosurf *, Point3 *, Point3 *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:549  def: ~/dev/ogsf/gsd_surf.c:1105

## gsd_update_cplanes

```c
void gsd_update_cplanes(void)
```

$GISBASE/include/grass/defs/ogsf.h:430  def: ~/dev/ogsf/gsd_cplane.c:82

## gsd_update_cpnorm

```c
void gsd_update_cpnorm(int)
```

$GISBASE/include/grass/defs/ogsf.h:435  def: ~/dev/ogsf/gsd_cplane.c:184

## gsd_vert_func

```c
void gsd_vert_func(float *)
```

$GISBASE/include/grass/defs/ogsf.h:523  def: ~/dev/ogsf/gsd_prim.c:685

## gsd_viewport

```c
void gsd_viewport(int, int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:534  def: ~/dev/ogsf/gsd_prim.c:1076

## gsd_wall

```c
int gsd_wall(float *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:554  def: ~/dev/ogsf/gsd_surf.c:1706

## gsd_wire_arrows

```c
int gsd_wire_arrows(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:577  def: ~/dev/ogsf/gsd_wire.c:453

## gsd_wire_surf

```c
int gsd_wire_surf(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:572  def: ~/dev/ogsf/gsd_wire.c:42

## gsd_wire_surf_const

```c
int gsd_wire_surf_const(geosurf *, float)
```

$GISBASE/include/grass/defs/ogsf.h:575  def: ~/dev/ogsf/gsd_wire.c:272

## gsd_wire_surf_func

```c
int gsd_wire_surf_func(geosurf *, int (*)(void))
```

$GISBASE/include/grass/defs/ogsf.h:576  def: ~/dev/ogsf/gsd_wire.c:438

## gsd_wire_surf_map

```c
int gsd_wire_surf_map(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:573  def: ~/dev/ogsf/gsd_wire.c:95

## gsd_writeView

```c
int gsd_writeView(unsigned char **, unsigned int, unsigned int)
```

$GISBASE/include/grass/defs/ogsf.h:542  def: ~/dev/ogsf/gsd_prim.c:968

## gsd_x

```c
void gsd_x(geosurf *, float *, int, float)
```

$GISBASE/include/grass/defs/ogsf.h:466  def: ~/dev/ogsf/gsd_objs.c:259

## gsd_zup_twist

```c
int gsd_zup_twist(geoview *)
```

$GISBASE/include/grass/defs/ogsf.h:562  def: ~/dev/ogsf/gsd_views.c:275

## gsd_zwritemask

```c
void gsd_zwritemask(unsigned long)
```

$GISBASE/include/grass/defs/ogsf.h:492  def: ~/dev/ogsf/gsd_prim.c:240

## gsdiff_do_SD

```c
float gsdiff_do_SD(float, int)
```

$GISBASE/include/grass/defs/ogsf.h:584  def: ~/dev/ogsf/gsdiff.c:90

## gsdiff_get_SDref

```c
geosurf *gsdiff_get_SDref(void)
```

$GISBASE/include/grass/defs/ogsf.h:583  def: ~/dev/ogsf/gsdiff.c:73

## gsdiff_get_SDscale

```c
float gsdiff_get_SDscale(void)
```

$GISBASE/include/grass/defs/ogsf.h:581  def: ~/dev/ogsf/gsdiff.c:50

## gsdiff_set_SDref

```c
void gsdiff_set_SDref(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:582  def: ~/dev/ogsf/gsdiff.c:60

## gsdiff_set_SDscale

```c
void gsdiff_set_SDscale(float)
```

$GISBASE/include/grass/defs/ogsf.h:580  def: ~/dev/ogsf/gsdiff.c:38

## gsdrape_get_allsegments

```c
Point3 *gsdrape_get_allsegments(geosurf *, float *, float *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:590  def: ~/dev/ogsf/gsdrape.c:396

## gsdrape_get_segments

```c
Point3 *gsdrape_get_segments(geosurf *, float *, float *, int *)
```

$GISBASE/include/grass/defs/ogsf.h:589  def: ~/dev/ogsf/gsdrape.c:346

## gsdrape_set_surface

```c
int gsdrape_set_surface(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:587  def: ~/dev/ogsf/gsdrape.c:194

## gsds_alloc_typbuff

```c
size_t gsds_alloc_typbuff(int, int *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:614  def: ~/dev/ogsf/gsds.c:476

## gsds_findh

```c
int gsds_findh(const char *, IFLAG *, IFLAG *, int)
```

$GISBASE/include/grass/defs/ogsf.h:607  def: ~/dev/ogsf/gsds.c:184

## gsds_free_data_buff

```c
int gsds_free_data_buff(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:612  def: ~/dev/ogsf/gsds.c:365

## gsds_free_datah

```c
int gsds_free_datah(int)
```

$GISBASE/include/grass/defs/ogsf.h:611  def: ~/dev/ogsf/gsds.c:325

## gsds_get_changed

```c
int gsds_get_changed(int)
```

$GISBASE/include/grass/defs/ogsf.h:615  def: ~/dev/ogsf/gsds.c:609

## gsds_get_name

```c
char *gsds_get_name(int)
```

$GISBASE/include/grass/defs/ogsf.h:610  def: ~/dev/ogsf/gsds.c:299

## gsds_get_typbuff

```c
typbuff *gsds_get_typbuff(int, IFLAG)
```

$GISBASE/include/grass/defs/ogsf.h:609  def: ~/dev/ogsf/gsds.c:277

## gsds_get_type

```c
int gsds_get_type(int)
```

$GISBASE/include/grass/defs/ogsf.h:617  def: ~/dev/ogsf/gsds.c:647

## gsds_newh

```c
int gsds_newh(const char *)
```

$GISBASE/include/grass/defs/ogsf.h:608  def: ~/dev/ogsf/gsds.c:215

## gsds_set_changed

```c
int gsds_set_changed(int, IFLAG)
```

$GISBASE/include/grass/defs/ogsf.h:616  def: ~/dev/ogsf/gsds.c:629

## gv_decimate_lines

```c
int gv_decimate_lines(geovect *)
```

$GISBASE/include/grass/defs/ogsf.h:640  def: ~/dev/ogsf/gv_quick.c:227

## gv_delete_vect

```c
void gv_delete_vect(int)
```

$GISBASE/include/grass/defs/ogsf.h:631  def: ~/dev/ogsf/gv.c:240

## gv_free_vect

```c
int gv_free_vect(geovect *)
```

$GISBASE/include/grass/defs/ogsf.h:632  def: ~/dev/ogsf/gv.c:263

## gv_free_vectmem

```c
void gv_free_vectmem(geovect *)
```

$GISBASE/include/grass/defs/ogsf.h:633  def: ~/dev/ogsf/gv.c:311

## gv_get_last_vect

```c
geovect *gv_get_last_vect(void)
```

$GISBASE/include/grass/defs/ogsf.h:626  def: ~/dev/ogsf/gv.c:94

## gv_get_new_vect

```c
geovect *gv_get_new_vect(void)
```

$GISBASE/include/grass/defs/ogsf.h:627  def: ~/dev/ogsf/gv.c:116

## gv_get_prev_vect

```c
geovect *gv_get_prev_vect(int)
```

$GISBASE/include/grass/defs/ogsf.h:624  def: ~/dev/ogsf/gv.c:55

## gv_get_vect

```c
geovect *gv_get_vect(int)
```

$GISBASE/include/grass/defs/ogsf.h:623  def: ~/dev/ogsf/gv.c:32

## gv_init_vect

```c
int gv_init_vect(geovect *)
```

$GISBASE/include/grass/defs/ogsf.h:630  def: ~/dev/ogsf/gv.c:224

## gv_line_length

```c
float gv_line_length(geoline *)
```

$GISBASE/include/grass/defs/ogsf.h:637  def: ~/dev/ogsf/gv_quick.c:169

## gv_num_points

```c
int gv_num_points(geovect *)
```

$GISBASE/include/grass/defs/ogsf.h:639  def: ~/dev/ogsf/gv_quick.c:212

## gv_num_vects

```c
int gv_num_vects(void)
```

$GISBASE/include/grass/defs/ogsf.h:625  def: ~/dev/ogsf/gv.c:75

## gv_set_defaults

```c
int gv_set_defaults(geovect *)
```

$GISBASE/include/grass/defs/ogsf.h:629  def: ~/dev/ogsf/gv.c:185

## gv_set_drapesurfs

```c
void gv_set_drapesurfs(geovect *, int *, int)
```

$GISBASE/include/grass/defs/ogsf.h:634  def: ~/dev/ogsf/gv.c:362

## gv_update_drapesurfs

```c
void gv_update_drapesurfs(void)
```

$GISBASE/include/grass/defs/ogsf.h:628  def: ~/dev/ogsf/gv.c:155

## gvd_draw_lineonsurf

```c
void gvd_draw_lineonsurf(geosurf *, float *, float *, int)
```

$GISBASE/include/grass/defs/ogsf.h:645  def: ~/dev/ogsf/gvd.c:297

## gvd_vect

```c
int gvd_vect(geovect *, geosurf *, int)
```

$GISBASE/include/grass/defs/ogsf.h:644  def: ~/dev/ogsf/gvd.c:77

## gvl_align_data

```c
void gvl_align_data(int, unsigned char **)
```

$GISBASE/include/grass/defs/ogsf.h:712  def: ~/dev/ogsf/gvl_calc.c:773

## gvl_delete_vol

```c
void gvl_delete_vol(int)
```

$GISBASE/include/grass/defs/ogsf.h:656  def: ~/dev/ogsf/gvl.c:240

## gvl_file_end_read

```c
int gvl_file_end_read(geovol_file *)
```

$GISBASE/include/grass/defs/ogsf.h:695  def: ~/dev/ogsf/gvl_file.c:1012

## gvl_file_free_datah

```c
int gvl_file_free_datah(int)
```

$GISBASE/include/grass/defs/ogsf.h:693  def: ~/dev/ogsf/gvl_file.c:360

## gvl_file_get_data_type

```c
int gvl_file_get_data_type(geovol_file *)
```

$GISBASE/include/grass/defs/ogsf.h:691  def: ~/dev/ogsf/gvl_file.c:198

## gvl_file_get_file_type

```c
int gvl_file_get_file_type(geovol_file *)
```

$GISBASE/include/grass/defs/ogsf.h:690  def: ~/dev/ogsf/gvl_file.c:186

## gvl_file_get_min_max

```c
void gvl_file_get_min_max(geovol_file *, double *, double *)
```

$GISBASE/include/grass/defs/ogsf.h:700  def: ~/dev/ogsf/gvl_file.c:210

## gvl_file_get_name

```c
char *gvl_file_get_name(int)
```

$GISBASE/include/grass/defs/ogsf.h:689  def: ~/dev/ogsf/gvl_file.c:161

## gvl_file_get_value

```c
int gvl_file_get_value(geovol_file *, int, int, int, void *)
```

$GISBASE/include/grass/defs/ogsf.h:696  def: ~/dev/ogsf/gvl_file.c:1046

## gvl_file_get_volfile

```c
geovol_file *gvl_file_get_volfile(int)
```

$GISBASE/include/grass/defs/ogsf.h:688  def: ~/dev/ogsf/gvl_file.c:113

## gvl_file_is_null_value

```c
int gvl_file_is_null_value(geovol_file *, void *)
```

$GISBASE/include/grass/defs/ogsf.h:697  def: ~/dev/ogsf/gvl_file.c:1083

## gvl_file_newh

```c
int gvl_file_newh(const char *, IFLAG)
```

$GISBASE/include/grass/defs/ogsf.h:692  def: ~/dev/ogsf/gvl_file.c:265

## gvl_file_set_mode

```c
int gvl_file_set_mode(geovol_file *, IFLAG)
```

$GISBASE/include/grass/defs/ogsf.h:698  def: ~/dev/ogsf/gvl_file.c:1112

## gvl_file_set_slices_param

```c
int gvl_file_set_slices_param(geovol_file *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:699  def: ~/dev/ogsf/gvl_file.c:1162

## gvl_file_start_read

```c
int gvl_file_start_read(geovol_file *)
```

$GISBASE/include/grass/defs/ogsf.h:694  def: ~/dev/ogsf/gvl_file.c:961

## gvl_free_vol

```c
int gvl_free_vol(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:657  def: ~/dev/ogsf/gvl.c:263

## gvl_free_volmem

```c
void gvl_free_volmem(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:658  def: ~/dev/ogsf/gvl.c:312

## gvl_get_last_vol

```c
geovol *gvl_get_last_vol(void)
```

$GISBASE/include/grass/defs/ogsf.h:652  def: ~/dev/ogsf/gvl.c:120

## gvl_get_new_vol

```c
geovol *gvl_get_new_vol(void)
```

$GISBASE/include/grass/defs/ogsf.h:653  def: ~/dev/ogsf/gvl.c:144

## gvl_get_prev_vol

```c
geovol *gvl_get_prev_vol(int)
```

$GISBASE/include/grass/defs/ogsf.h:649  def: ~/dev/ogsf/gvl.c:60

## gvl_get_vol

```c
geovol *gvl_get_vol(int)
```

$GISBASE/include/grass/defs/ogsf.h:648  def: ~/dev/ogsf/gvl.c:36

## gvl_get_xextents

```c
int gvl_get_xextents(geovol *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:660  def: ~/dev/ogsf/gvl.c:350

## gvl_get_xrange

```c
int gvl_get_xrange(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:663  def: ~/dev/ogsf/gvl.c:400

## gvl_get_yextents

```c
int gvl_get_yextents(geovol *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:661  def: ~/dev/ogsf/gvl.c:367

## gvl_get_yrange

```c
int gvl_get_yrange(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:664  def: ~/dev/ogsf/gvl.c:437

## gvl_get_zextents

```c
int gvl_get_zextents(geovol *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:662  def: ~/dev/ogsf/gvl.c:384

## gvl_get_zrange

```c
int gvl_get_zrange(float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:665  def: ~/dev/ogsf/gvl.c:474

## gvl_getall_vols

```c
int gvl_getall_vols(geovol **)
```

$GISBASE/include/grass/defs/ogsf.h:650  def: ~/dev/ogsf/gvl.c:82

## gvl_init_vol

```c
int gvl_init_vol(geovol *, double, double, double, int, int, int, double, double, double)
```

$GISBASE/include/grass/defs/ogsf.h:654  def: ~/dev/ogsf/gvl.c:183

## gvl_isosurf_calc

```c
int gvl_isosurf_calc(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:708  def: ~/dev/ogsf/gvl_calc.c:581

## gvl_isosurf_freemem

```c
int gvl_isosurf_freemem(geovol_isosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:668  def: ~/dev/ogsf/gvl.c:549

## gvl_isosurf_get_att_src

```c
int gvl_isosurf_get_att_src(geovol_isosurf *, int)
```

$GISBASE/include/grass/defs/ogsf.h:670  def: ~/dev/ogsf/gvl.c:603

## gvl_isosurf_get_isosurf

```c
geovol_isosurf *gvl_isosurf_get_isosurf(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:669  def: ~/dev/ogsf/gvl.c:576

## gvl_isosurf_init

```c
int gvl_isosurf_init(geovol_isosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:667  def: ~/dev/ogsf/gvl.c:516

## gvl_isosurf_set_att_changed

```c
int gvl_isosurf_set_att_changed(geovol_isosurf *, int)
```

$GISBASE/include/grass/defs/ogsf.h:674  def: ~/dev/ogsf/gvl.c:719

## gvl_isosurf_set_att_const

```c
int gvl_isosurf_set_att_const(geovol_isosurf *, int, float)
```

$GISBASE/include/grass/defs/ogsf.h:672  def: ~/dev/ogsf/gvl.c:661

## gvl_isosurf_set_att_map

```c
int gvl_isosurf_set_att_map(geovol_isosurf *, int, const char *)
```

$GISBASE/include/grass/defs/ogsf.h:673  def: ~/dev/ogsf/gvl.c:686

## gvl_isosurf_set_att_src

```c
int gvl_isosurf_set_att_src(geovol_isosurf *, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:671  def: ~/dev/ogsf/gvl.c:628

## gvl_num_vols

```c
int gvl_num_vols(void)
```

$GISBASE/include/grass/defs/ogsf.h:651  def: ~/dev/ogsf/gvl.c:101

## gvl_read_char

```c
unsigned char gvl_read_char(int, const unsigned char *)
```

$GISBASE/include/grass/defs/ogsf.h:711  def: ~/dev/ogsf/gvl_calc.c:759

## gvl_slice_freemem

```c
int gvl_slice_freemem(geovol_slice *)
```

$GISBASE/include/grass/defs/ogsf.h:678  def: ~/dev/ogsf/gvl.c:778

## gvl_slice_get_slice

```c
geovol_slice *gvl_slice_get_slice(int, int)
```

$GISBASE/include/grass/defs/ogsf.h:677  def: ~/dev/ogsf/gvl.c:799

## gvl_slice_init

```c
int gvl_slice_init(geovol_slice *)
```

$GISBASE/include/grass/defs/ogsf.h:676  def: ~/dev/ogsf/gvl.c:752

## gvl_slices_calc

```c
int gvl_slices_calc(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:709  def: ~/dev/ogsf/gvl_calc.c:1034

## gvl_write_char

```c
void gvl_write_char(int, unsigned char **, unsigned char)
```

$GISBASE/include/grass/defs/ogsf.h:710  def: ~/dev/ogsf/gvl_calc.c:732

## gvld_isosurf

```c
int gvld_isosurf(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:717  def: ~/dev/ogsf/gvld.c:88

## gvld_slice

```c
int gvld_slice(geovol *, int)
```

$GISBASE/include/grass/defs/ogsf.h:720  def: ~/dev/ogsf/gvld.c:496

## gvld_slices

```c
int gvld_slices(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:719  def: ~/dev/ogsf/gvld.c:439

## gvld_vol

```c
int gvld_vol(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:715  def: ~/dev/ogsf/gvld.c:34

## gvld_wind3_box

```c
int gvld_wind3_box(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:722  def: ~/dev/ogsf/gvld.c:783

## gvld_wire_isosurf

```c
int gvld_wire_isosurf(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:718  def: ~/dev/ogsf/gvld.c:419

## gvld_wire_slices

```c
int gvld_wire_slices(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:721  def: ~/dev/ogsf/gvld.c:674

## gvld_wire_vol

```c
int gvld_wire_vol(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:716  def: ~/dev/ogsf/gvld.c:65

## in_vregion

```c
int in_vregion(geosurf *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:594  def: ~/dev/ogsf/gsdrape.c:694

## init_vars

```c
void init_vars(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:417  def: ~/dev/ogsf/gs_norms.c:69

## interp_first_last

```c
void interp_first_last(geosurf *, float *, float *, Point3, Point3)
```

$GISBASE/include/grass/defs/ogsf.h:591  def: ~/dev/ogsf/gsdrape.c:435

## lin_interp

```c
double lin_interp(float, float, float)
```

$GISBASE/include/grass/defs/ogsf.h:331  def: ~/dev/ogsf/gk.c:541

## order_intersects

```c
int order_intersects(geosurf *, Point3, Point3, int, int, int)
```

$GISBASE/include/grass/defs/ogsf.h:595  def: ~/dev/ogsf/gsdrape.c:727

## primitive_cone

```c
void primitive_cone(unsigned long)
```

$GISBASE/include/grass/defs/ogsf.h:482  def: ~/dev/ogsf/gsd_objs.c:1341

## primitive_cylinder

```c
void primitive_cylinder(unsigned long, int)
```

$GISBASE/include/grass/defs/ogsf.h:483  def: ~/dev/ogsf/gsd_objs.c:1378

## print_256lookup

```c
void print_256lookup(int *)
```

$GISBASE/include/grass/defs/ogsf.h:373  def: ~/dev/ogsf/gs.c:365

## print_bm

```c
void print_bm(struct BM *)
```

$GISBASE/include/grass/defs/ogsf.h:414  def: ~/dev/ogsf/gs_bm.c:354

## print_frto

```c
void print_frto(float (*)[4])
```

$GISBASE/include/grass/defs/ogsf.h:371  def: ~/dev/ogsf/gs.c:335

## print_realto

```c
void print_realto(float *)
```

$GISBASE/include/grass/defs/ogsf.h:372  def: ~/dev/ogsf/gs.c:351

## print_site_fields

```c
void print_site_fields(geosite *)
```

$GISBASE/include/grass/defs/ogsf.h:346

## print_surf_fields

```c
void print_surf_fields(geosurf *)
```

$GISBASE/include/grass/defs/ogsf.h:374  def: ~/dev/ogsf/gs.c:389

## print_view_fields

```c
void print_view_fields(geoview *)
```

$GISBASE/include/grass/defs/ogsf.h:375  def: ~/dev/ogsf/gs.c:415

## print_vol_fields

```c
void print_vol_fields(geovol *)
```

$GISBASE/include/grass/defs/ogsf.h:659  def: ~/dev/ogsf/gvl.c:325

## seg_intersect_vregion

```c
int seg_intersect_vregion(geosurf *, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:588  def: ~/dev/ogsf/gsdrape.c:229

## segs_intersect

```c
int segs_intersect(float, float, float, float, float, float, float, float, float *, float *)
```

$GISBASE/include/grass/defs/ogsf.h:599  def: ~/dev/ogsf/gsdrape.c:1206

## show_colormode

```c
void show_colormode(void)
```

$GISBASE/include/grass/defs/ogsf.h:488  def: ~/dev/ogsf/gsd_prim.c:150

## sub_Vectmem

```c
void sub_Vectmem(int)
```

$GISBASE/include/grass/defs/ogsf.h:319  def: ~/dev/ogsf/gv3.c:296

## viewcell_tri_interp

```c
int viewcell_tri_interp(geosurf *, typbuff *, Point3, int)
```

$GISBASE/include/grass/defs/ogsf.h:593  def: ~/dev/ogsf/gsdrape.c:505

## void_func

```c
void void_func(void)
```

$GISBASE/include/grass/defs/ogsf.h:53  def: ~/dev/ogsf/gs2.c:87

