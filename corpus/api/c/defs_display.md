# lib/display - `defs/display.h`

125 documented prototypes. Header: `$GISBASE/include/grass/defs/display.h`.

## D_RGB_color

```c
void D_RGB_color(int, int, int)
```

$GISBASE/include/grass/defs/display.h:140  def: ~/dev/display/tran_colr.c:213

## D__erase

```c
void D__erase(void)
```

$GISBASE/include/grass/defs/display.h:151  def: ~/dev/display/r_raster.c:184

## D_a_to_d_col

```c
double D_a_to_d_col(double)
```

$GISBASE/include/grass/defs/display.h:62  def: ~/dev/display/cnversions.c:486

## D_a_to_d_row

```c
double D_a_to_d_row(double)
```

$GISBASE/include/grass/defs/display.h:61  def: ~/dev/display/cnversions.c:471

## D_a_to_u_col

```c
double D_a_to_u_col(double)
```

$GISBASE/include/grass/defs/display.h:60  def: ~/dev/display/cnversions.c:457

## D_a_to_u_row

```c
double D_a_to_u_row(double)
```

$GISBASE/include/grass/defs/display.h:59  def: ~/dev/display/cnversions.c:442

## D_begin

```c
void D_begin(void)
```

$GISBASE/include/grass/defs/display.h:95  def: ~/dev/display/draw2.c:292

## D_box_abs

```c
void D_box_abs(double, double, double, double)
```

$GISBASE/include/grass/defs/display.h:92  def: ~/dev/display/draw2.c:409

## D_box_rel

```c
void D_box_rel(double, double)
```

$GISBASE/include/grass/defs/display.h:93  def: ~/dev/display/draw2.c:486

## D_c_color

```c
int D_c_color(CELL, struct Colors *)
```

$GISBASE/include/grass/defs/display.h:119  def: ~/dev/display/raster2.c:71

## D_clip_to_map

```c
void D_clip_to_map(void)
```

$GISBASE/include/grass/defs/display.h:71  def: ~/dev/display/draw2.c:168

## D_close

```c
void D_close(void)
```

$GISBASE/include/grass/defs/display.h:97  def: ~/dev/display/draw2.c:319

## D_close_driver

```c
void D_close_driver(void)
```

$GISBASE/include/grass/defs/display.h:148  def: ~/dev/display/r_raster.c:161

## D_color

```c
int D_color(CELL, struct Colors *)
```

$GISBASE/include/grass/defs/display.h:118  def: ~/dev/display/raster2.c:65

## D_color_number_to_RGB

```c
int D_color_number_to_RGB(int, int *, int *, int *)
```

$GISBASE/include/grass/defs/display.h:139  def: ~/dev/display/tran_colr.c:179

## D_color_of_type

```c
int D_color_of_type(const void *, struct Colors *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/display.h:122  def: ~/dev/display/raster2.c:124

## D_cont_abs

```c
void D_cont_abs(double, double)
```

$GISBASE/include/grass/defs/display.h:82  def: ~/dev/display/draw2.c:311

## D_cont_rel

```c
void D_cont_rel(double, double)
```

$GISBASE/include/grass/defs/display.h:83  def: ~/dev/display/draw2.c:445

## D_d_color

```c
int D_d_color(DCELL, struct Colors *)
```

$GISBASE/include/grass/defs/display.h:120  def: ~/dev/display/raster2.c:87

## D_d_to_a_col

```c
double D_d_to_a_col(double)
```

$GISBASE/include/grass/defs/display.h:56  def: ~/dev/display/cnversions.c:400

## D_d_to_a_row

```c
double D_d_to_a_row(double)
```

$GISBASE/include/grass/defs/display.h:55  def: ~/dev/display/cnversions.c:386

## D_d_to_u_col

```c
double D_d_to_u_col(double)
```

$GISBASE/include/grass/defs/display.h:58  def: ~/dev/display/cnversions.c:428

## D_d_to_u_row

```c
double D_d_to_u_row(double)
```

$GISBASE/include/grass/defs/display.h:57  def: ~/dev/display/cnversions.c:414

## D_do_conversions

```c
void D_do_conversions(const struct Cell_head *, double, double, double, double)
```

$GISBASE/include/grass/defs/display.h:10  def: ~/dev/display/cnversions.c:143

## D_dots

```c
void D_dots(void)
```

$GISBASE/include/grass/defs/display.h:100  def: ~/dev/display/draw2.c:336

## D_draw_c_raster

```c
int D_draw_c_raster(int, const CELL *, struct Colors *)
```

$GISBASE/include/grass/defs/display.h:109  def: ~/dev/display/raster.c:102

## D_draw_d_raster

```c
int D_draw_d_raster(int, const DCELL *, struct Colors *)
```

$GISBASE/include/grass/defs/display.h:107  def: ~/dev/display/raster.c:64

## D_draw_f_raster

```c
int D_draw_f_raster(int, const FCELL *, struct Colors *)
```

$GISBASE/include/grass/defs/display.h:108  def: ~/dev/display/raster.c:79

## D_draw_raster

```c
int D_draw_raster(int, const void *, struct Colors *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/display.h:106  def: ~/dev/display/raster.c:49

## D_draw_raster_RGB

```c
int D_draw_raster_RGB(int, const void *, const void *, const void *, struct Colors *, struct Colors *, struct Colors *, RASTER_MAP_TYPE, RASTER_MAP_TYPE, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/display.h:111  def: ~/dev/display/raster.c:171

## D_encoding

```c
void D_encoding(const char *)
```

$GISBASE/include/grass/defs/display.h:158  def: ~/dev/display/r_raster.c:240

## D_end

```c
void D_end(void)
```

$GISBASE/include/grass/defs/display.h:96  def: ~/dev/display/draw2.c:297

## D_erase

```c
void D_erase(const char *)
```

$GISBASE/include/grass/defs/display.h:143  def: ~/dev/display/window.c:12

## D_f_color

```c
int D_f_color(FCELL, struct Colors *)
```

$GISBASE/include/grass/defs/display.h:121  def: ~/dev/display/raster2.c:104

## D_fill

```c
void D_fill(void)
```

$GISBASE/include/grass/defs/display.h:99  def: ~/dev/display/draw2.c:330

## D_fit_d_to_u

```c
void D_fit_d_to_u(void)
```

$GISBASE/include/grass/defs/display.h:6  def: ~/dev/display/cnversions.c:97

## D_fit_u_to_d

```c
void D_fit_u_to_d(void)
```

$GISBASE/include/grass/defs/display.h:7  def: ~/dev/display/cnversions.c:102

## D_font

```c
void D_font(const char *)
```

$GISBASE/include/grass/defs/display.h:157  def: ~/dev/display/r_raster.c:230

## D_font_info

```c
void D_font_info(char ***, int *)
```

$GISBASE/include/grass/defs/display.h:160  def: ~/dev/display/r_raster.c:262

## D_font_list

```c
void D_font_list(char ***, int *)
```

$GISBASE/include/grass/defs/display.h:159  def: ~/dev/display/r_raster.c:251

## D_get_a

```c
void D_get_a(int[2][2])
```

$GISBASE/include/grass/defs/display.h:52  def: ~/dev/display/cnversions.c:361

## D_get_a_east

```c
double D_get_a_east(void)
```

$GISBASE/include/grass/defs/display.h:35  def: ~/dev/display/cnversions.c:239

## D_get_a_north

```c
double D_get_a_north(void)
```

$GISBASE/include/grass/defs/display.h:36  def: ~/dev/display/cnversions.c:243

## D_get_a_south

```c
double D_get_a_south(void)
```

$GISBASE/include/grass/defs/display.h:37  def: ~/dev/display/cnversions.c:247

## D_get_a_to_d_xconv

```c
double D_get_a_to_d_xconv(void)
```

$GISBASE/include/grass/defs/display.h:20  def: ~/dev/display/cnversions.c:184

## D_get_a_to_d_yconv

```c
double D_get_a_to_d_yconv(void)
```

$GISBASE/include/grass/defs/display.h:21  def: ~/dev/display/cnversions.c:188

## D_get_a_to_u_xconv

```c
double D_get_a_to_u_xconv(void)
```

$GISBASE/include/grass/defs/display.h:18  def: ~/dev/display/cnversions.c:176

## D_get_a_to_u_yconv

```c
double D_get_a_to_u_yconv(void)
```

$GISBASE/include/grass/defs/display.h:19  def: ~/dev/display/cnversions.c:180

## D_get_a_west

```c
double D_get_a_west(void)
```

$GISBASE/include/grass/defs/display.h:34  def: ~/dev/display/cnversions.c:235

## D_get_clip_window

```c
void D_get_clip_window(double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/display.h:162  def: ~/dev/display/r_raster.c:278

## D_get_d

```c
void D_get_d(double[2][2])
```

$GISBASE/include/grass/defs/display.h:53  def: ~/dev/display/cnversions.c:369

## D_get_d_east

```c
double D_get_d_east(void)
```

$GISBASE/include/grass/defs/display.h:39  def: ~/dev/display/cnversions.c:256

## D_get_d_north

```c
double D_get_d_north(void)
```

$GISBASE/include/grass/defs/display.h:40  def: ~/dev/display/cnversions.c:260

## D_get_d_south

```c
double D_get_d_south(void)
```

$GISBASE/include/grass/defs/display.h:41  def: ~/dev/display/cnversions.c:264

## D_get_d_to_a_xconv

```c
double D_get_d_to_a_xconv(void)
```

$GISBASE/include/grass/defs/display.h:14  def: ~/dev/display/cnversions.c:160

## D_get_d_to_a_yconv

```c
double D_get_d_to_a_yconv(void)
```

$GISBASE/include/grass/defs/display.h:15  def: ~/dev/display/cnversions.c:164

## D_get_d_to_u_xconv

```c
double D_get_d_to_u_xconv(void)
```

$GISBASE/include/grass/defs/display.h:16  def: ~/dev/display/cnversions.c:168

## D_get_d_to_u_yconv

```c
double D_get_d_to_u_yconv(void)
```

$GISBASE/include/grass/defs/display.h:17  def: ~/dev/display/cnversions.c:172

## D_get_d_west

```c
double D_get_d_west(void)
```

$GISBASE/include/grass/defs/display.h:38  def: ~/dev/display/cnversions.c:252

## D_get_dst

```c
void D_get_dst(double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/display.h:49  def: ~/dev/display/cnversions.c:345

## D_get_ew_resolution

```c
double D_get_ew_resolution(void)
```

$GISBASE/include/grass/defs/display.h:28  def: ~/dev/display/cnversions.c:213

## D_get_file

```c
const char *D_get_file(void)
```

$GISBASE/include/grass/defs/display.h:169  def: ~/dev/display/setup.c:139

## D_get_frame

```c
void D_get_frame(double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/display.h:164  def: ~/dev/display/r_raster.c:320

## D_get_grid

```c
void D_get_grid(int *, int *, int *, int *)
```

$GISBASE/include/grass/defs/display.h:47  def: ~/dev/display/cnversions.c:314

## D_get_ns_resolution

```c
double D_get_ns_resolution(void)
```

$GISBASE/include/grass/defs/display.h:27  def: ~/dev/display/cnversions.c:209

## D_get_screen

```c
void D_get_screen(double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/display.h:165  def: ~/dev/display/r_raster.c:339

## D_get_src

```c
void D_get_src(double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/display.h:45  def: ~/dev/display/cnversions.c:297

## D_get_text_box

```c
void D_get_text_box(const char *, double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/display.h:76  def: ~/dev/display/draw2.c:191

## D_get_u

```c
void D_get_u(double[2][2])
```

$GISBASE/include/grass/defs/display.h:51  def: ~/dev/display/cnversions.c:353

## D_get_u_east

```c
double D_get_u_east(void)
```

$GISBASE/include/grass/defs/display.h:31  def: ~/dev/display/cnversions.c:222

## D_get_u_north

```c
double D_get_u_north(void)
```

$GISBASE/include/grass/defs/display.h:32  def: ~/dev/display/cnversions.c:226

## D_get_u_south

```c
double D_get_u_south(void)
```

$GISBASE/include/grass/defs/display.h:33  def: ~/dev/display/cnversions.c:230

## D_get_u_to_a_xconv

```c
double D_get_u_to_a_xconv(void)
```

$GISBASE/include/grass/defs/display.h:24  def: ~/dev/display/cnversions.c:200

## D_get_u_to_a_yconv

```c
double D_get_u_to_a_yconv(void)
```

$GISBASE/include/grass/defs/display.h:25  def: ~/dev/display/cnversions.c:204

## D_get_u_to_d_xconv

```c
double D_get_u_to_d_xconv(void)
```

$GISBASE/include/grass/defs/display.h:22  def: ~/dev/display/cnversions.c:192

## D_get_u_to_d_yconv

```c
double D_get_u_to_d_yconv(void)
```

$GISBASE/include/grass/defs/display.h:23  def: ~/dev/display/cnversions.c:196

## D_get_u_west

```c
double D_get_u_west(void)
```

$GISBASE/include/grass/defs/display.h:30  def: ~/dev/display/cnversions.c:218

## D_is_lat_lon

```c
int D_is_lat_lon(void)
```

$GISBASE/include/grass/defs/display.h:12  def: ~/dev/display/cnversions.c:155

## D_line_abs

```c
void D_line_abs(double, double, double, double)
```

$GISBASE/include/grass/defs/display.h:84  def: ~/dev/display/draw2.c:400

## D_line_rel

```c
void D_line_rel(double, double, double, double)
```

$GISBASE/include/grass/defs/display.h:85  def: ~/dev/display/draw2.c:469

## D_line_width

```c
void D_line_width(double)
```

$GISBASE/include/grass/defs/display.h:75  def: ~/dev/display/draw2.c:186

## D_move_abs

```c
void D_move_abs(double, double)
```

$GISBASE/include/grass/defs/display.h:80  def: ~/dev/display/draw2.c:303

## D_move_rel

```c
void D_move_rel(double, double)
```

$GISBASE/include/grass/defs/display.h:81  def: ~/dev/display/draw2.c:440

## D_open_driver

```c
int D_open_driver(void)
```

$GISBASE/include/grass/defs/display.h:147  def: ~/dev/display/r_raster.c:80

## D_parse_color

```c
int D_parse_color(const char *, int)
```

$GISBASE/include/grass/defs/display.h:137  def: ~/dev/display/tran_colr.c:103

## D_plot_icon

```c
void D_plot_icon(double, double, int, double, double)
```

$GISBASE/include/grass/defs/display.h:103  def: ~/dev/display/icon.c:41

## D_polydots_abs

```c
void D_polydots_abs(const double *, const double *, int)
```

$GISBASE/include/grass/defs/display.h:86  def: ~/dev/display/draw2.c:394

## D_polydots_rel

```c
void D_polydots_rel(const double *, const double *, int)
```

$GISBASE/include/grass/defs/display.h:87  def: ~/dev/display/draw2.c:450

## D_polygon_abs

```c
void D_polygon_abs(const double *, const double *, int)
```

$GISBASE/include/grass/defs/display.h:90  def: ~/dev/display/draw2.c:387

## D_polygon_rel

```c
void D_polygon_rel(const double *, const double *, int)
```

$GISBASE/include/grass/defs/display.h:91  def: ~/dev/display/draw2.c:462

## D_polyline_abs

```c
void D_polyline_abs(const double *, const double *, int)
```

$GISBASE/include/grass/defs/display.h:88  def: ~/dev/display/draw2.c:381

## D_polyline_rel

```c
void D_polyline_rel(const double *, const double *, int)
```

$GISBASE/include/grass/defs/display.h:89  def: ~/dev/display/draw2.c:456

## D_pos_abs

```c
void D_pos_abs(double, double)
```

$GISBASE/include/grass/defs/display.h:78  def: ~/dev/display/draw2.c:220

## D_pos_rel

```c
void D_pos_rel(double, double)
```

$GISBASE/include/grass/defs/display.h:79  def: ~/dev/display/draw2.c:231

## D_raster_draw_begin

```c
void D_raster_draw_begin(void)
```

$GISBASE/include/grass/defs/display.h:110  def: ~/dev/display/raster.c:146

## D_raster_draw_end

```c
void D_raster_draw_end(void)
```

$GISBASE/include/grass/defs/display.h:114  def: ~/dev/display/raster.c:223

## D_save_command

```c
int D_save_command(const char *)
```

$GISBASE/include/grass/defs/display.h:149  def: ~/dev/display/r_raster.c:176

## D_set_clip

```c
void D_set_clip(double, double, double, double)
```

$GISBASE/include/grass/defs/display.h:70  def: ~/dev/display/draw2.c:150

## D_set_clip_mode

```c
void D_set_clip_mode(int)
```

$GISBASE/include/grass/defs/display.h:72  def: ~/dev/display/draw2.c:176

## D_set_clip_window

```c
void D_set_clip_window(double, double, double, double)
```

$GISBASE/include/grass/defs/display.h:163  def: ~/dev/display/r_raster.c:295

## D_set_clip_window_to_map_window

```c
void D_set_clip_window_to_map_window(void)
```

$GISBASE/include/grass/defs/display.h:166  def: ~/dev/display/r_raster.c:356

## D_set_clip_window_to_screen_window

```c
void D_set_clip_window_to_screen_window(void)
```

$GISBASE/include/grass/defs/display.h:167  def: ~/dev/display/r_raster.c:371

## D_set_dst

```c
void D_set_dst(double, double, double, double)
```

$GISBASE/include/grass/defs/display.h:48  def: ~/dev/display/cnversions.c:322

## D_set_grid

```c
void D_set_grid(int, int, int, int)
```

$GISBASE/include/grass/defs/display.h:46  def: ~/dev/display/cnversions.c:305

## D_set_overlay_mode

```c
int D_set_overlay_mode(int)
```

$GISBASE/include/grass/defs/display.h:117  def: ~/dev/display/raster2.c:48

## D_set_reduction

```c
void D_set_reduction(double)
```

$GISBASE/include/grass/defs/display.h:73  def: ~/dev/display/draw2.c:181

## D_set_region

```c
void D_set_region(const struct Cell_head *)
```

$GISBASE/include/grass/defs/display.h:43  def: ~/dev/display/cnversions.c:269

## D_set_src

```c
void D_set_src(double, double, double, double)
```

$GISBASE/include/grass/defs/display.h:44  def: ~/dev/display/cnversions.c:276

## D_setup

```c
void D_setup(int)
```

$GISBASE/include/grass/defs/display.h:125  def: ~/dev/display/setup.c:44

## D_setup2

```c
void D_setup2(int, int, double, double, double, double)
```

$GISBASE/include/grass/defs/display.h:127  def: ~/dev/display/setup.c:112

## D_setup_unity

```c
void D_setup_unity(int)
```

$GISBASE/include/grass/defs/display.h:126  def: ~/dev/display/setup.c:76

## D_show_conversions

```c
void D_show_conversions(void)
```

$GISBASE/include/grass/defs/display.h:8  def: ~/dev/display/cnversions.c:107

## D_stroke

```c
void D_stroke(void)
```

$GISBASE/include/grass/defs/display.h:98  def: ~/dev/display/draw2.c:324

## D_symbol

```c
void D_symbol(const SYMBOL *, double, double, const RGBA_Color *, const RGBA_Color *)
```

$GISBASE/include/grass/defs/display.h:130  def: ~/dev/display/symbol.c:146

## D_symbol2

```c
void D_symbol2(const SYMBOL *, double, double, const RGBA_Color *, const RGBA_Color *)
```

$GISBASE/include/grass/defs/display.h:132  def: ~/dev/display/symbol.c:168

## D_text

```c
void D_text(const char *)
```

$GISBASE/include/grass/defs/display.h:155  def: ~/dev/display/r_raster.c:218

## D_text_rotation

```c
void D_text_rotation(double)
```

$GISBASE/include/grass/defs/display.h:154  def: ~/dev/display/r_raster.c:205

## D_text_size

```c
void D_text_size(double, double)
```

$GISBASE/include/grass/defs/display.h:153  def: ~/dev/display/r_raster.c:195

## D_translate_color

```c
int D_translate_color(const char *)
```

$GISBASE/include/grass/defs/display.h:136  def: ~/dev/display/tran_colr.c:126

## D_u_to_a_col

```c
double D_u_to_a_col(double)
```

$GISBASE/include/grass/defs/display.h:66  def: ~/dev/display/cnversions.c:542

## D_u_to_a_row

```c
double D_u_to_a_row(double)
```

$GISBASE/include/grass/defs/display.h:65  def: ~/dev/display/cnversions.c:528

## D_u_to_d_col

```c
double D_u_to_d_col(double)
```

$GISBASE/include/grass/defs/display.h:64  def: ~/dev/display/cnversions.c:514

## D_u_to_d_row

```c
double D_u_to_d_row(double)
```

$GISBASE/include/grass/defs/display.h:63  def: ~/dev/display/cnversions.c:500

## D_update_conversions

```c
void D_update_conversions(void)
```

$GISBASE/include/grass/defs/display.h:5  def: ~/dev/display/cnversions.c:90

## D_use_color

```c
int D_use_color(int)
```

$GISBASE/include/grass/defs/display.h:138  def: ~/dev/display/tran_colr.c:141

