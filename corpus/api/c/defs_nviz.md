# lib/nviz - `defs/nviz.h`

82 documented prototypes. Header: `$GISBASE/include/grass/defs/nviz.h`.

## Nviz_change_exag

```c
int Nviz_change_exag(nv_data *, double)
```

$GISBASE/include/grass/defs/nviz.h:13  def: ~/dev/nviz/change_view.c:237

## Nviz_color_from_str

```c
int Nviz_color_from_str(const char *)
```

$GISBASE/include/grass/defs/nviz.h:74  def: ~/dev/nviz/nviz.c:124

## Nviz_create_render_window

```c
int Nviz_create_render_window(struct render_window *, void *, int, int)
```

$GISBASE/include/grass/defs/nviz.h:105  def: ~/dev/nviz/render.c:156

## Nviz_del_texture

```c
void Nviz_del_texture(int)
```

$GISBASE/include/grass/defs/nviz.h:45  def: ~/dev/nviz/draw.c:407

## Nviz_delete_arrow

```c
void Nviz_delete_arrow(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:82  def: ~/dev/nviz/nviz.c:314

## Nviz_delete_scalebar

```c
void Nviz_delete_scalebar(nv_data *, int)
```

$GISBASE/include/grass/defs/nviz.h:88  def: ~/dev/nviz/nviz.c:434

## Nviz_destroy_data

```c
void Nviz_destroy_data(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:71  def: ~/dev/nviz/nviz.c:67

## Nviz_destroy_render_window

```c
void Nviz_destroy_render_window(struct render_window *)
```

$GISBASE/include/grass/defs/nviz.h:104  def: ~/dev/nviz/render.c:122

## Nviz_draw_all

```c
int Nviz_draw_all(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:40  def: ~/dev/nviz/draw.c:203

## Nviz_draw_all_site

```c
int Nviz_draw_all_site(void)
```

$GISBASE/include/grass/defs/nviz.h:38  def: ~/dev/nviz/draw.c:145

## Nviz_draw_all_surf

```c
int Nviz_draw_all_surf(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:36  def: ~/dev/nviz/draw.c:31

## Nviz_draw_all_vect

```c
int Nviz_draw_all_vect(void)
```

$GISBASE/include/grass/defs/nviz.h:37  def: ~/dev/nviz/draw.c:120

## Nviz_draw_all_vol

```c
int Nviz_draw_all_vol(void)
```

$GISBASE/include/grass/defs/nviz.h:39  def: ~/dev/nviz/draw.c:174

## Nviz_draw_arrow

```c
int Nviz_draw_arrow(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:80  def: ~/dev/nviz/nviz.c:297

## Nviz_draw_cplane

```c
int Nviz_draw_cplane(nv_data *, int, int)
```

$GISBASE/include/grass/defs/nviz.h:25  def: ~/dev/nviz/cplanes_obj.c:77

## Nviz_draw_fringe

```c
void Nviz_draw_fringe(nv_data *data)
```

$GISBASE/include/grass/defs/nviz.h:79  def: ~/dev/nviz/nviz.c:233

## Nviz_draw_image

```c
void Nviz_draw_image(int, int, int, int, int)
```

$GISBASE/include/grass/defs/nviz.h:43  def: ~/dev/nviz/draw.c:378

## Nviz_draw_model

```c
void Nviz_draw_model(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:59  def: ~/dev/nviz/lights.c:185

## Nviz_draw_quick

```c
int Nviz_draw_quick(nv_data *, int)
```

$GISBASE/include/grass/defs/nviz.h:41  def: ~/dev/nviz/draw.c:280

## Nviz_draw_scalebar

```c
void Nviz_draw_scalebar(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:87  def: ~/dev/nviz/nviz.c:411

## Nviz_flythrough

```c
void Nviz_flythrough(nv_data *, float *, int *, int)
```

$GISBASE/include/grass/defs/nviz.h:19  def: ~/dev/nviz/change_view.c:323

## Nviz_get_bgcolor

```c
int Nviz_get_bgcolor(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:73  def: ~/dev/nviz/nviz.c:112

## Nviz_get_cplane_rotation

```c
int Nviz_get_cplane_rotation(nv_data *, int, float *, float *, float *)
```

$GISBASE/include/grass/defs/nviz.h:29  def: ~/dev/nviz/cplanes_obj.c:195

## Nviz_get_cplane_translation

```c
int Nviz_get_cplane_translation(nv_data *, int, float *, float *, float *)
```

$GISBASE/include/grass/defs/nviz.h:31  def: ~/dev/nviz/cplanes_obj.c:235

## Nviz_get_current_cplane

```c
int Nviz_get_current_cplane(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:27  def: ~/dev/nviz/cplanes_obj.c:156

## Nviz_get_exag

```c
double Nviz_get_exag(void)
```

$GISBASE/include/grass/defs/nviz.h:50  def: ~/dev/nviz/exag.c:78

## Nviz_get_exag_height

```c
int Nviz_get_exag_height(double *, double *, double *)
```

$GISBASE/include/grass/defs/nviz.h:49  def: ~/dev/nviz/exag.c:28

## Nviz_get_focus

```c
int Nviz_get_focus(nv_data *, float *, float *, float *)
```

$GISBASE/include/grass/defs/nviz.h:96  def: ~/dev/nviz/position.c:119

## Nviz_get_longdim

```c
float Nviz_get_longdim(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:99  def: ~/dev/nviz/position.c:196

## Nviz_get_max_texture

```c
void Nviz_get_max_texture(int *)
```

$GISBASE/include/grass/defs/nviz.h:46  def: ~/dev/nviz/draw.c:419

## Nviz_get_modelview

```c
void Nviz_get_modelview(double *)
```

$GISBASE/include/grass/defs/nviz.h:15  def: ~/dev/nviz/change_view.c:271

## Nviz_get_viewpoint_height

```c
void Nviz_get_viewpoint_height(double *)
```

$GISBASE/include/grass/defs/nviz.h:10  def: ~/dev/nviz/change_view.c:180

## Nviz_get_viewpoint_position

```c
void Nviz_get_viewpoint_position(double *, double *)
```

$GISBASE/include/grass/defs/nviz.h:8  def: ~/dev/nviz/change_view.c:130

## Nviz_get_xyrange

```c
float Nviz_get_xyrange(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:97  def: ~/dev/nviz/position.c:174

## Nviz_get_zrange

```c
int Nviz_get_zrange(nv_data *, float *, float *)
```

$GISBASE/include/grass/defs/nviz.h:98  def: ~/dev/nviz/position.c:185

## Nviz_has_focus

```c
int Nviz_has_focus(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:94  def: ~/dev/nviz/position.c:159

## Nviz_init_data

```c
void Nviz_init_data(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:70  def: ~/dev/nviz/nviz.c:25

## Nviz_init_light

```c
int Nviz_init_light(nv_data *, int)
```

$GISBASE/include/grass/defs/nviz.h:57  def: ~/dev/nviz/lights.c:133

## Nviz_init_render_window

```c
void Nviz_init_render_window(struct render_window *)
```

$GISBASE/include/grass/defs/nviz.h:103  def: ~/dev/nviz/render.c:93

## Nviz_init_rotation

```c
void Nviz_init_rotation(void)
```

$GISBASE/include/grass/defs/nviz.h:18  def: ~/dev/nviz/change_view.c:305

## Nviz_init_view

```c
void Nviz_init_view(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:91  def: ~/dev/nviz/position.c:23

## Nviz_load_image

```c
int Nviz_load_image(GLubyte *, int, int, int)
```

$GISBASE/include/grass/defs/nviz.h:42  def: ~/dev/nviz/draw.c:317

## Nviz_look_here

```c
int Nviz_look_here(double, double)
```

$GISBASE/include/grass/defs/nviz.h:14  def: ~/dev/nviz/change_view.c:261

## Nviz_make_current_render_window

```c
int Nviz_make_current_render_window(const struct render_window *)
```

$GISBASE/include/grass/defs/nviz.h:106  def: ~/dev/nviz/render.c:324

## Nviz_new_cplane

```c
int Nviz_new_cplane(nv_data *, int)
```

$GISBASE/include/grass/defs/nviz.h:22  def: ~/dev/nviz/cplanes_obj.c:30

## Nviz_new_fringe

```c
struct fringe_data *Nviz_new_fringe(nv_data *, int, unsigned long, double, int, int, int, int)
```

$GISBASE/include/grass/defs/nviz.h:75  def: ~/dev/nviz/nviz.c:149

## Nviz_new_light

```c
int Nviz_new_light(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:58  def: ~/dev/nviz/lights.c:164

## Nviz_new_map_obj

```c
int Nviz_new_map_obj(int, const char *, double, nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:62  def: ~/dev/nviz/map_obj.c:45

## Nviz_new_render_window

```c
struct render_window *Nviz_new_render_window(void)
```

$GISBASE/include/grass/defs/nviz.h:102  def: ~/dev/nviz/render.c:78

## Nviz_new_scalebar

```c
struct scalebar_data *Nviz_new_scalebar(nv_data *, int, float *, float, unsigned int)
```

$GISBASE/include/grass/defs/nviz.h:83  def: ~/dev/nviz/nviz.c:332

## Nviz_num_cplanes

```c
int Nviz_num_cplanes(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:26  def: ~/dev/nviz/cplanes_obj.c:146

## Nviz_off_cplane

```c
int Nviz_off_cplane(nv_data *, int)
```

$GISBASE/include/grass/defs/nviz.h:24  def: ~/dev/nviz/cplanes_obj.c:62

## Nviz_on_cplane

```c
int Nviz_on_cplane(nv_data *, int)
```

$GISBASE/include/grass/defs/nviz.h:23  def: ~/dev/nviz/cplanes_obj.c:47

## Nviz_resize_window

```c
int Nviz_resize_window(int, int)
```

$GISBASE/include/grass/defs/nviz.h:5  def: ~/dev/nviz/change_view.c:29

## Nviz_set_2D

```c
void Nviz_set_2D(int, int)
```

$GISBASE/include/grass/defs/nviz.h:44  def: ~/dev/nviz/draw.c:354

## Nviz_set_arrow

```c
int Nviz_set_arrow(nv_data *, int, int, float, unsigned int)
```

$GISBASE/include/grass/defs/nviz.h:81  def: ~/dev/nviz/nviz.c:252

## Nviz_set_attr

```c
int Nviz_set_attr(int, int, int, int, const char *, double, nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:63  def: ~/dev/nviz/map_obj.c:181

## Nviz_set_bgcolor

```c
void Nviz_set_bgcolor(nv_data *, int)
```

$GISBASE/include/grass/defs/nviz.h:72  def: ~/dev/nviz/nviz.c:98

## Nviz_set_cplane_here

```c
int Nviz_set_cplane_here(nv_data *, int, float, float)
```

$GISBASE/include/grass/defs/nviz.h:33  def: ~/dev/nviz/cplanes_obj.c:257

## Nviz_set_cplane_rotation

```c
int Nviz_set_cplane_rotation(nv_data *, int, float, float, float)
```

$GISBASE/include/grass/defs/nviz.h:28  def: ~/dev/nviz/cplanes_obj.c:171

## Nviz_set_cplane_translation

```c
int Nviz_set_cplane_translation(nv_data *, int, float, float, float)
```

$GISBASE/include/grass/defs/nviz.h:30  def: ~/dev/nviz/cplanes_obj.c:214

## Nviz_set_fence_color

```c
int Nviz_set_fence_color(nv_data *, int)
```

$GISBASE/include/grass/defs/nviz.h:32  def: ~/dev/nviz/cplanes_obj.c:250

## Nviz_set_focus

```c
int Nviz_set_focus(nv_data *, float, float, float)
```

$GISBASE/include/grass/defs/nviz.h:95  def: ~/dev/nviz/position.c:140

## Nviz_set_focus_map

```c
int Nviz_set_focus_map(int, int)
```

$GISBASE/include/grass/defs/nviz.h:93  def: ~/dev/nviz/position.c:75

## Nviz_set_focus_state

```c
int Nviz_set_focus_state(int)
```

$GISBASE/include/grass/defs/nviz.h:92  def: ~/dev/nviz/position.c:49

## Nviz_set_fringe

```c
struct fringe_data *Nviz_set_fringe(nv_data *, int, unsigned long, double, int, int, int, int)
```

$GISBASE/include/grass/defs/nviz.h:77  def: ~/dev/nviz/nviz.c:193

## Nviz_set_light_ambient

```c
int Nviz_set_light_ambient(nv_data *, int, double)
```

$GISBASE/include/grass/defs/nviz.h:56  def: ~/dev/nviz/lights.c:115

## Nviz_set_light_bright

```c
int Nviz_set_light_bright(nv_data *, int, double)
```

$GISBASE/include/grass/defs/nviz.h:54  def: ~/dev/nviz/lights.c:64

## Nviz_set_light_color

```c
int Nviz_set_light_color(nv_data *, int, int, int, int)
```

$GISBASE/include/grass/defs/nviz.h:55  def: ~/dev/nviz/lights.c:89

## Nviz_set_light_position

```c
int Nviz_set_light_position(nv_data *, int, double, double, double, double)
```

$GISBASE/include/grass/defs/nviz.h:53  def: ~/dev/nviz/lights.c:27

## Nviz_set_rotation

```c
void Nviz_set_rotation(double, double, double, double)
```

$GISBASE/include/grass/defs/nviz.h:16  def: ~/dev/nviz/change_view.c:287

## Nviz_set_scalebar

```c
struct scalebar_data *Nviz_set_scalebar(nv_data *, int, int, int, float, unsigned int)
```

$GISBASE/include/grass/defs/nviz.h:85  def: ~/dev/nviz/nviz.c:366

## Nviz_set_surface_attr_default

```c
void Nviz_set_surface_attr_default(void)
```

$GISBASE/include/grass/defs/nviz.h:64  def: ~/dev/nviz/map_obj.c:278

## Nviz_set_viewpoint_height

```c
int Nviz_set_viewpoint_height(double)
```

$GISBASE/include/grass/defs/nviz.h:9  def: ~/dev/nviz/change_view.c:156

## Nviz_set_viewpoint_persp

```c
int Nviz_set_viewpoint_persp(int)
```

$GISBASE/include/grass/defs/nviz.h:11  def: ~/dev/nviz/change_view.c:198

## Nviz_set_viewpoint_position

```c
int Nviz_set_viewpoint_position(double, double)
```

$GISBASE/include/grass/defs/nviz.h:7  def: ~/dev/nviz/change_view.c:96

## Nviz_set_viewpoint_twist

```c
int Nviz_set_viewpoint_twist(int)
```

$GISBASE/include/grass/defs/nviz.h:12  def: ~/dev/nviz/change_view.c:219

## Nviz_set_volume_attr_default

```c
int Nviz_set_volume_attr_default(int)
```

$GISBASE/include/grass/defs/nviz.h:66  def: ~/dev/nviz/map_obj.c:322

## Nviz_set_vpoint_attr_default

```c
int Nviz_set_vpoint_attr_default(int)
```

$GISBASE/include/grass/defs/nviz.h:65  def: ~/dev/nviz/map_obj.c:302

## Nviz_unset_attr

```c
int Nviz_unset_attr(int, int, int)
```

$GISBASE/include/grass/defs/nviz.h:67  def: ~/dev/nviz/map_obj.c:362

## Nviz_unset_rotation

```c
void Nviz_unset_rotation(void)
```

$GISBASE/include/grass/defs/nviz.h:17  def: ~/dev/nviz/change_view.c:297

## Nviz_update_ranges

```c
int Nviz_update_ranges(nv_data *)
```

$GISBASE/include/grass/defs/nviz.h:6  def: ~/dev/nviz/change_view.c:60

