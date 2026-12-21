# lib/gis - `defs/gis.h`

481 documented prototypes. Header: `$GISBASE/include/grass/defs/gis.h`.

## G_3dview_warning

```c
void G_3dview_warning(int)
```

$GISBASE/include/grass/defs/gis.h:880  def: ~/dev/gis/view.c:42

## G__gisinit

```c
void G__gisinit(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:435  def: ~/dev/gis/gisinit.c:60

## G__init_window

```c
void G__init_window(void)
```

$GISBASE/include/grass/defs/gis.h:921  def: ~/dev/gis/window_map.c:74

## G__make_mapset_element_misc

```c
int G__make_mapset_element_misc(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:597  def: ~/dev/gis/mapset_msc.c:259

## G__no_gisinit

```c
void G__no_gisinit(const char *)
```

$GISBASE/include/grass/defs/gis.h:436  def: ~/dev/gis/gisinit.c:114

## G__read_Cell_head

```c
void G__read_Cell_head(FILE *, struct Cell_head *)
```

$GISBASE/include/grass/defs/gis.h:754  def: ~/dev/gis/rd_cellhd.c:54

## G__read_Cell_head_array

```c
void G__read_Cell_head_array(char **, struct Cell_head *)
```

$GISBASE/include/grass/defs/gis.h:755  def: ~/dev/gis/rd_cellhd.c:94

## G__read_gisrc_env

```c
void G__read_gisrc_env(void)
```

$GISBASE/include/grass/defs/gis.h:341  def: ~/dev/gis/env.c:110

## G__read_gisrc_path

```c
void G__read_gisrc_path(void)
```

$GISBASE/include/grass/defs/gis.h:342  def: ~/dev/gis/env.c:123

## G__read_mapset_env

```c
void G__read_mapset_env(void)
```

$GISBASE/include/grass/defs/gis.h:340  def: ~/dev/gis/env.c:96

## G__temp_element

```c
void G__temp_element(char *, int)
```

$GISBASE/include/grass/defs/gis.h:817  def: ~/dev/gis/tempfile.c:158

## G__temp_element_basedir

```c
void G__temp_element_basedir(char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:818  def: ~/dev/gis/tempfile.c:183

## G__write_Cell_head

```c
void G__write_Cell_head(FILE *, const struct Cell_head *, int)
```

$GISBASE/include/grass/defs/gis.h:930  def: ~/dev/gis/wr_cellhd.c:25

## G__write_Cell_head3

```c
void G__write_Cell_head3(FILE *, const struct Cell_head *, int)
```

$GISBASE/include/grass/defs/gis.h:931  def: ~/dev/gis/wr_cellhd.c:70

## G_add_error_handler

```c
void G_add_error_handler(void (*)(void *), void *)
```

$GISBASE/include/grass/defs/gis.h:447  def: ~/dev/gis/handler.c:68

## G_add_keyword

```c
void G_add_keyword(const char *)
```

$GISBASE/include/grass/defs/gis.h:665  def: ~/dev/gis/parser.c:889

## G_add_mapset_to_search_path

```c
void G_add_mapset_to_search_path(const char *)
```

$GISBASE/include/grass/defs/gis.h:607  def: ~/dev/gis/mapset_nme.c:201

## G_adjust_Cell_head

```c
void G_adjust_Cell_head(struct Cell_head *, int, int)
```

$GISBASE/include/grass/defs/gis.h:73  def: ~/dev/gis/adj_cellhd.c:49

## G_adjust_Cell_head3

```c
void G_adjust_Cell_head3(struct Cell_head *, int, int, int)
```

$GISBASE/include/grass/defs/gis.h:74  def: ~/dev/gis/adj_cellhd.c:161

## G_adjust_east_longitude

```c
double G_adjust_east_longitude(double, double)
```

$GISBASE/include/grass/defs/gis.h:919  def: ~/dev/gis/window_map.c:30

## G_adjust_easting

```c
double G_adjust_easting(double, const struct Cell_head *)
```

$GISBASE/include/grass/defs/gis.h:920  def: ~/dev/gis/window_map.c:56

## G_adjust_window_ll

```c
int G_adjust_window_ll(struct Cell_head *cellhd)
```

$GISBASE/include/grass/defs/gis.h:75  def: ~/dev/gis/adj_cellhd.c:550

## G_adjust_window_to_box

```c
void G_adjust_window_to_box(const struct Cell_head *, struct Cell_head *, int, int)
```

$GISBASE/include/grass/defs/gis.h:890  def: ~/dev/gis/wind_2_box.c:28

## G_aprintf

```c
int G_aprintf(const char *, ...)
```

$GISBASE/include/grass/defs/gis.h:188  def: ~/dev/gis/aprintf.c:473

## G_area_for_zone_on_ellipsoid

```c
double G_area_for_zone_on_ellipsoid(double, double)
```

$GISBASE/include/grass/defs/gis.h:154  def: ~/dev/gis/area_ellipse.c:87

## G_area_for_zone_on_sphere

```c
double G_area_for_zone_on_sphere(double, double)
```

$GISBASE/include/grass/defs/gis.h:166  def: ~/dev/gis/area_sphere.c:66

## G_area_of_cell_at_row

```c
double G_area_of_cell_at_row(int)
```

$GISBASE/include/grass/defs/gis.h:147  def: ~/dev/gis/area.c:85

## G_area_of_polygon

```c
double G_area_of_polygon(const double *, const double *, int)
```

$GISBASE/include/grass/defs/gis.h:149  def: ~/dev/gis/area.c:149

## G_ascii_check

```c
void G_ascii_check(char *)
```

$GISBASE/include/grass/defs/gis.h:169  def: ~/dev/gis/ascii_chk.c:28

## G_asprintf

```c
int G_asprintf(char **, const char *, ...) __attribute__((format(printf, 2, 3)))
```

$GISBASE/include/grass/defs/gis.h:181  def: ~/dev/gis/asprintf.c:66

## G_basename

```c
char *G_basename(char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:204  def: ~/dev/gis/basename.c:34

## G_begin_cell_area_calculations

```c
int G_begin_cell_area_calculations(void)
```

$GISBASE/include/grass/defs/gis.h:146  def: ~/dev/gis/area.c:40

## G_begin_distance_calculations

```c
int G_begin_distance_calculations(void)
```

$GISBASE/include/grass/defs/gis.h:310  def: ~/dev/gis/distance.c:40

## G_begin_ellipsoid_polygon_area

```c
void G_begin_ellipsoid_polygon_area(double, double)
```

$GISBASE/include/grass/defs/gis.h:157  def: ~/dev/gis/area_poly1.c:73

## G_begin_execute

```c
void G_begin_execute(void (*func)(void *), void *, void **, int)
```

$GISBASE/include/grass/defs/gis.h:924  def: ~/dev/gis/worker.c:78, ~/dev/gis/worker.c:169

## G_begin_geodesic_distance

```c
void G_begin_geodesic_distance(double, double)
```

$GISBASE/include/grass/defs/gis.h:397  def: ~/dev/gis/geodist.c:49

## G_begin_geodesic_equation

```c
int G_begin_geodesic_equation(double, double, double, double)
```

$GISBASE/include/grass/defs/gis.h:393  def: ~/dev/gis/geodesic.c:38

## G_begin_polygon_area_calculations

```c
int G_begin_polygon_area_calculations(void)
```

$GISBASE/include/grass/defs/gis.h:148  def: ~/dev/gis/area.c:106

## G_begin_rhumbline_equation

```c
int G_begin_rhumbline_equation(double, double, double, double)
```

$GISBASE/include/grass/defs/gis.h:767  def: ~/dev/gis/rhumbline.c:55

## G_begin_zone_area_on_ellipsoid

```c
void G_begin_zone_area_on_ellipsoid(double, double, double)
```

$GISBASE/include/grass/defs/gis.h:152  def: ~/dev/gis/area_ellipse.c:45

## G_begin_zone_area_on_sphere

```c
void G_begin_zone_area_on_sphere(double, double)
```

$GISBASE/include/grass/defs/gis.h:164  def: ~/dev/gis/area_sphere.c:33

## G_bresenham_line

```c
void G_bresenham_line(int, int, int, int, int (*)(int, int))
```

$GISBASE/include/grass/defs/gis.h:212  def: ~/dev/gis/bres_line.c:28

## G_bz2_compress

```c
int G_bz2_compress(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:269  def: ~/dev/gis/cmprbzip.c:91

## G_bz2_expand

```c
int G_bz2_expand(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:271  def: ~/dev/gis/cmprbzip.c:178

## G_check_compressor

```c
int G_check_compressor(int)
```

$GISBASE/include/grass/defs/gis.h:236  def: ~/dev/gis/compress.c:137

## G_check_input_output_name

```c
int G_check_input_output_name(const char *, const char *, int)
```

$GISBASE/include/grass/defs/gis.h:490  def: ~/dev/gis/legal_name.c:69

## G_check_overwrite

```c
int G_check_overwrite(int argc, char **argv)
```

$GISBASE/include/grass/defs/gis.h:647  def: ~/dev/gis/overwrite.c:31

## G_chop

```c
char *G_chop(char *)
```

$GISBASE/include/grass/defs/gis.h:803  def: ~/dev/gis/strings.c:331

## G_clicker

```c
void G_clicker(void)
```

$GISBASE/include/grass/defs/gis.h:215  def: ~/dev/gis/clicker.c:17

## G_close_mail

```c
void G_close_mail(struct Popen *)
```

$GISBASE/include/grass/defs/gis.h:653  def: ~/dev/gis/pager.c:65

## G_close_option_file

```c
void G_close_option_file(FILE *)
```

$GISBASE/include/grass/defs/gis.h:670  def: ~/dev/gis/parser.c:2021

## G_close_pager

```c
void G_close_pager(struct Popen *)
```

$GISBASE/include/grass/defs/gis.h:651  def: ~/dev/gis/pager.c:35

## G_color_name

```c
const char *G_color_name(int)
```

$GISBASE/include/grass/defs/gis.h:615  def: ~/dev/gis/named_colr.c:35

## G_color_rules_description_type

```c
char *G_color_rules_description_type(void)
```

$GISBASE/include/grass/defs/gis.h:220  def: ~/dev/gis/color_rules.c:125

## G_color_rules_descriptions

```c
char *G_color_rules_descriptions(void)
```

$GISBASE/include/grass/defs/gis.h:219  def: ~/dev/gis/color_rules.c:80

## G_color_rules_options

```c
char *G_color_rules_options(void)
```

$GISBASE/include/grass/defs/gis.h:218  def: ~/dev/gis/color_rules.c:41

## G_color_values

```c
int G_color_values(const char *, float *, float *, float *)
```

$GISBASE/include/grass/defs/gis.h:614  def: ~/dev/gis/named_colr.c:20

## G_colors_dir

```c
const char *G_colors_dir(void)
```

$GISBASE/include/grass/defs/gis.h:440  def: ~/dev/gis/resource_dirs.c:20

## G_compare_projections

```c
int G_compare_projections(const struct Key_Value *, const struct Key_Value *, const struct Key_Value *, const struct Key_Value *)
```

$GISBASE/include/grass/defs/gis.h:576  def: ~/dev/gis/make_loc.c:227

## G_compress

```c
int G_compress(unsigned char *, int, unsigned char *, int, int)
```

$GISBASE/include/grass/defs/gis.h:241  def: ~/dev/gis/compress.c:220

## G_compress_bound

```c
int G_compress_bound(int, int)
```

$GISBASE/include/grass/defs/gis.h:240  def: ~/dev/gis/compress.c:204

## G_compressor_name

```c
char *G_compressor_name(int)
```

$GISBASE/include/grass/defs/gis.h:234  def: ~/dev/gis/compress.c:115

## G_compressor_number

```c
int G_compressor_number(char *)
```

$GISBASE/include/grass/defs/gis.h:233  def: ~/dev/gis/compress.c:97

## G_config_path

```c
const char *G_config_path(void)
```

$GISBASE/include/grass/defs/gis.h:452  def: ~/dev/gis/home.c:97

## G_convert_dirseps_from_host

```c
char *G_convert_dirseps_from_host(char *)
```

$GISBASE/include/grass/defs/gis.h:686  def: ~/dev/gis/paths.c:105

## G_convert_dirseps_to_host

```c
char *G_convert_dirseps_to_host(char *)
```

$GISBASE/include/grass/defs/gis.h:685  def: ~/dev/gis/paths.c:83

## G_copy_file

```c
int G_copy_file(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:286  def: ~/dev/gis/copy_file.c:30

## G_counter_next

```c
int G_counter_next(struct Counter *)
```

$GISBASE/include/grass/defs/gis.h:292  def: ~/dev/gis/counter.c:46

## G_create_alt_env

```c
void G_create_alt_env(void)
```

$GISBASE/include/grass/defs/gis.h:338  def: ~/dev/gis/env.c:567

## G_create_alt_search_path

```c
void G_create_alt_search_path(void)
```

$GISBASE/include/grass/defs/gis.h:603  def: ~/dev/gis/mapset_nme.c:104

## G_create_key_value

```c
struct Key_Value *G_create_key_value(void)
```

$GISBASE/include/grass/defs/gis.h:471  def: ~/dev/gis/key_value1.c:21

## G_darea0_on_ellipsoid

```c
double G_darea0_on_ellipsoid(double)
```

$GISBASE/include/grass/defs/gis.h:153  def: ~/dev/gis/area_ellipse.c:61

## G_darea0_on_sphere

```c
double G_darea0_on_sphere(double)
```

$GISBASE/include/grass/defs/gis.h:165  def: ~/dev/gis/area_sphere.c:45

## G_database_datum_name

```c
const char *G_database_datum_name(void)
```

$GISBASE/include/grass/defs/gis.h:736  def: ~/dev/gis/proj3.c:184

## G_database_ellipse_name

```c
const char *G_database_ellipse_name(void)
```

$GISBASE/include/grass/defs/gis.h:737  def: ~/dev/gis/proj3.c:210

## G_database_epsg_code

```c
const char *G_database_epsg_code(void)
```

$GISBASE/include/grass/defs/gis.h:739  def: ~/dev/gis/proj3.c:234

## G_database_projection_name

```c
const char *G_database_projection_name(void)
```

$GISBASE/include/grass/defs/gis.h:735  def: ~/dev/gis/proj3.c:116

## G_database_unit

```c
int G_database_unit(void)
```

$GISBASE/include/grass/defs/gis.h:734  def: ~/dev/gis/proj3.c:64

## G_database_unit_name

```c
const char *G_database_unit_name(int)
```

$GISBASE/include/grass/defs/gis.h:733  def: ~/dev/gis/proj3.c:51

## G_database_units_to_meters_factor

```c
double G_database_units_to_meters_factor(void)
```

$GISBASE/include/grass/defs/gis.h:738  def: ~/dev/gis/proj3.c:144

## G_date

```c
const char *G_date(void)
```

$GISBASE/include/grass/defs/gis.h:295  def: ~/dev/gis/date.c:24

## G_datum_description

```c
const char *G_datum_description(int)
```

$GISBASE/include/grass/defs/gis.h:300  def: ~/dev/gis/datum.c:63

## G_datum_ellipsoid

```c
const char *G_datum_ellipsoid(int)
```

$GISBASE/include/grass/defs/gis.h:301  def: ~/dev/gis/datum.c:73

## G_datum_name

```c
const char *G_datum_name(int)
```

$GISBASE/include/grass/defs/gis.h:299  def: ~/dev/gis/datum.c:53

## G_debug

```c
int G_debug(int, const char *, ...) __attribute__((format(printf, 2, 3)))
```

$GISBASE/include/grass/defs/gis.h:307  def: ~/dev/gis/debug.c:64

## G_default_compressor

```c
int G_default_compressor(void)
```

$GISBASE/include/grass/defs/gis.h:235  def: ~/dev/gis/compress.c:123

## G_define_flag

```c
struct Flag *G_define_flag(void)
```

$GISBASE/include/grass/defs/gis.h:658  def: ~/dev/gis/parser.c:155

## G_define_module

```c
struct GModule *G_define_module(void)
```

$GISBASE/include/grass/defs/gis.h:657  def: ~/dev/gis/parser.c:254

## G_define_option

```c
struct Option *G_define_option(void)
```

$GISBASE/include/grass/defs/gis.h:659  def: ~/dev/gis/parser.c:209

## G_define_standard_flag

```c
struct Flag *G_define_standard_flag(int)
```

$GISBASE/include/grass/defs/gis.h:661  def: ~/dev/gis/parser_standard_options.c:1023

## G_define_standard_option

```c
struct Option *G_define_standard_option(int)
```

$GISBASE/include/grass/defs/gis.h:660  def: ~/dev/gis/parser_standard_options.c:141

## G_disable_interactive

```c
void G_disable_interactive(void)
```

$GISBASE/include/grass/defs/gis.h:656  def: ~/dev/gis/parser.c:138

## G_distance

```c
double G_distance(double, double, double, double)
```

$GISBASE/include/grass/defs/gis.h:311  def: ~/dev/gis/distance.c:75

## G_distance2_point_to_line

```c
double G_distance2_point_to_line(double, double, double, double, double, double)
```

$GISBASE/include/grass/defs/gis.h:494  def: ~/dev/gis/line_dist.c:15

## G_distance_between_line_segments

```c
double G_distance_between_line_segments(double, double, double, double, double, double, double, double)
```

$GISBASE/include/grass/defs/gis.h:312  def: ~/dev/gis/distance.c:91

## G_distance_point_to_line_segment

```c
double G_distance_point_to_line_segment(double, double, double, double, double, double)
```

$GISBASE/include/grass/defs/gis.h:314  def: ~/dev/gis/distance.c:119

## G_done_msg

```c
void G_done_msg(const char *, ...) __attribute__((format(printf, 1, 2)))
```

$GISBASE/include/grass/defs/gis.h:318  def: ~/dev/gis/done_msg.c:25

## G_double_to_basename_format

```c
char *G_double_to_basename_format(double, size_t, size_t)
```

$GISBASE/include/grass/defs/gis.h:206  def: ~/dev/gis/basename.c:74

## G_drand48

```c
double G_drand48(void)
```

$GISBASE/include/grass/defs/gis.h:527  def: ~/dev/gis/lrand48.c:366

## G_ellipsoid_description

```c
const char *G_ellipsoid_description(int)
```

$GISBASE/include/grass/defs/gis.h:408  def: ~/dev/gis/get_ellipse.c:180

## G_ellipsoid_name

```c
const char *G_ellipsoid_name(int)
```

$GISBASE/include/grass/defs/gis.h:407  def: ~/dev/gis/get_ellipse.c:130

## G_ellipsoid_polygon_area

```c
double G_ellipsoid_polygon_area(const double *, const double *, int)
```

$GISBASE/include/grass/defs/gis.h:158  def: ~/dev/gis/area_poly1.c:152

## G_end_execute

```c
void G_end_execute(void **)
```

$GISBASE/include/grass/defs/gis.h:925  def: ~/dev/gis/worker.c:107, ~/dev/gis/worker.c:175

## G_etc_dir

```c
const char *G_etc_dir(void)
```

$GISBASE/include/grass/defs/gis.h:442  def: ~/dev/gis/resource_dirs.c:30

## G_etcbin_dir

```c
const char *G_etcbin_dir(void)
```

$GISBASE/include/grass/defs/gis.h:441  def: ~/dev/gis/resource_dirs.c:25

## G_expand

```c
int G_expand(unsigned char *, int, unsigned char *, int, int)
```

$GISBASE/include/grass/defs/gis.h:242  def: ~/dev/gis/compress.c:235

## G_faprintf

```c
int G_faprintf(FILE *, const char *, ...)
```

$GISBASE/include/grass/defs/gis.h:189  def: ~/dev/gis/aprintf.c:493

## G_fatal_error

```c
void G_fatal_error(const char *, ...) __attribute__((format(printf, 1, 2))) __attribute__((noreturn))
```

$GISBASE/include/grass/defs/gis.h:354  def: ~/dev/gis/error.c:156

## G_fatal_longjmp

```c
jmp_buf *G_fatal_longjmp(int)
```

$GISBASE/include/grass/defs/gis.h:346  def: ~/dev/gis/error.c:63

## G_file_name

```c
char *G_file_name(char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:364  def: ~/dev/gis/file_name.c:59

## G_file_name_basedir

```c
char *G_file_name_basedir(char *, const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:368  def: ~/dev/gis/file_name.c:153

## G_file_name_misc

```c
char *G_file_name_misc(char *, const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:365  def: ~/dev/gis/file_name.c:99

## G_file_name_tmp

```c
char *G_file_name_tmp(char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:367  def: ~/dev/gis/file_name.c:123

## G_find_color_rule

```c
int G_find_color_rule(const char *)
```

$GISBASE/include/grass/defs/gis.h:223  def: ~/dev/gis/color_rules.c:247

## G_find_etc

```c
char *G_find_etc(const char *)
```

$GISBASE/include/grass/defs/gis.h:379  def: ~/dev/gis/find_etc.c:62

## G_find_file

```c
const char *G_find_file(const char *, char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:372  def: ~/dev/gis/find_file.c:182

## G_find_file2

```c
const char *G_find_file2(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:373  def: ~/dev/gis/find_file.c:230

## G_find_file2_misc

```c
const char *G_find_file2_misc(const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:375  def: ~/dev/gis/find_file.c:253

## G_find_file_misc

```c
const char *G_find_file_misc(const char *, const char *, char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:374  def: ~/dev/gis/find_file.c:204

## G_find_key_value

```c
const char *G_find_key_value(const char *, const struct Key_Value *)
```

$GISBASE/include/grass/defs/gis.h:473  def: ~/dev/gis/key_value1.c:83

## G_find_raster

```c
const char *G_find_raster(char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:382  def: ~/dev/gis/find_rast.c:52

## G_find_raster2

```c
const char *G_find_raster2(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:383  def: ~/dev/gis/find_rast.c:73

## G_find_raster3d

```c
const char *G_find_raster3d(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:386  def: ~/dev/gis/find_rast3d.c:26

## G_find_vector

```c
const char *G_find_vector(char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:389  def: ~/dev/gis/find_vect.c:39

## G_find_vector2

```c
const char *G_find_vector2(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:390  def: ~/dev/gis/find_vect.c:60

## G_finish_workers

```c
void G_finish_workers(void)
```

$GISBASE/include/grass/defs/gis.h:927  def: ~/dev/gis/worker.c:140, ~/dev/gis/worker.c:183

## G_fonts_dir

```c
const char *G_fonts_dir(void)
```

$GISBASE/include/grass/defs/gis.h:443  def: ~/dev/gis/resource_dirs.c:35

## G_fopen_append

```c
FILE *G_fopen_append(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:634  def: ~/dev/gis/open.c:277

## G_fopen_append_misc

```c
FILE *G_fopen_append_misc(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:643  def: ~/dev/gis/open_misc.c:214

## G_fopen_modify

```c
FILE *G_fopen_modify(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:635  def: ~/dev/gis/open.c:310

## G_fopen_modify_misc

```c
FILE *G_fopen_modify_misc(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:644  def: ~/dev/gis/open_misc.c:232

## G_fopen_new

```c
FILE *G_fopen_new(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:632  def: ~/dev/gis/open.c:218

## G_fopen_new_misc

```c
FILE *G_fopen_new_misc(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:641  def: ~/dev/gis/open_misc.c:175

## G_fopen_old

```c
FILE *G_fopen_old(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:633  def: ~/dev/gis/open.c:250

## G_fopen_old_misc

```c
FILE *G_fopen_old_misc(const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:642  def: ~/dev/gis/open_misc.c:202

## G_format_easting

```c
void G_format_easting(double, char *, int)
```

$GISBASE/include/grass/defs/gis.h:895  def: ~/dev/gis/wind_format.c:47

## G_format_northing

```c
void G_format_northing(double, char *, int)
```

$GISBASE/include/grass/defs/gis.h:894  def: ~/dev/gis/wind_format.c:27

## G_format_resolution

```c
void G_format_resolution(double, char *, int)
```

$GISBASE/include/grass/defs/gis.h:896  def: ~/dev/gis/wind_format.c:67

## G_format_timestamp

```c
int G_format_timestamp(const struct TimeStamp *, char *)
```

$GISBASE/include/grass/defs/gis.h:833  def: ~/dev/gis/timestamp.c:181

## G_fread_key_value

```c
struct Key_Value *G_fread_key_value(FILE *)
```

$GISBASE/include/grass/defs/gis.h:478  def: ~/dev/gis/key_value2.c:47

## G_free_ilist

```c
void G_free_ilist(struct ilist *)
```

$GISBASE/include/grass/defs/gis.h:456  def: ~/dev/gis/ilist.c:24

## G_free_key_value

```c
void G_free_key_value(struct Key_Value *)
```

$GISBASE/include/grass/defs/gis.h:474  def: ~/dev/gis/key_value1.c:102

## G_free_list

```c
void G_free_list(char **)
```

$GISBASE/include/grass/defs/gis.h:501  def: ~/dev/gis/list.c:247

## G_free_ls_filter

```c
void G_free_ls_filter(void *)
```

$GISBASE/include/grass/defs/gis.h:562  def: ~/dev/gis/ls_filter.c:266

## G_free_tokens

```c
void G_free_tokens(char **)
```

$GISBASE/include/grass/defs/gis.h:854  def: ~/dev/gis/token.c:195

## G_fseek

```c
void G_fseek(FILE *, off_t, int)
```

$GISBASE/include/grass/defs/gis.h:776  def: ~/dev/gis/seek.c:48

## G_ftell

```c
off_t G_ftell(FILE *)
```

$GISBASE/include/grass/defs/gis.h:775  def: ~/dev/gis/seek.c:27

## G_fully_qualified_name

```c
char *G_fully_qualified_name(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:622  def: ~/dev/gis/nme_in_mps.c:99

## G_fwrite_key_value

```c
int G_fwrite_key_value(FILE *, const struct Key_Value *)
```

$GISBASE/include/grass/defs/gis.h:477  def: ~/dev/gis/key_value2.c:23

## G_generate_basename

```c
char *G_generate_basename(const char *, double, size_t, size_t)
```

$GISBASE/include/grass/defs/gis.h:209  def: ~/dev/gis/basename.c:161

## G_geodesic_distance

```c
double G_geodesic_distance(double, double, double, double)
```

$GISBASE/include/grass/defs/gis.h:401  def: ~/dev/gis/geodist.c:195

## G_geodesic_distance_lon_to_lon

```c
double G_geodesic_distance_lon_to_lon(double, double)
```

$GISBASE/include/grass/defs/gis.h:400  def: ~/dev/gis/geodist.c:121

## G_geodesic_lat_from_lon

```c
double G_geodesic_lat_from_lon(double)
```

$GISBASE/include/grass/defs/gis.h:394  def: ~/dev/gis/geodesic.c:78

## G_get_3dview

```c
int G_get_3dview(const char *, const char *, struct G_3dview *)
```

$GISBASE/include/grass/defs/gis.h:884  def: ~/dev/gis/view.c:237

## G_get_3dview_defaults

```c
int G_get_3dview_defaults(struct G_3dview *, struct Cell_head *)
```

$GISBASE/include/grass/defs/gis.h:881  def: ~/dev/gis/view.c:54

## G_get_available_mapsets

```c
char **G_get_available_mapsets(void)
```

$GISBASE/include/grass/defs/gis.h:606  def: ~/dev/gis/mapset_nme.c:145

## G_get_basename_separator

```c
char *G_get_basename_separator(void)
```

$GISBASE/include/grass/defs/gis.h:207  def: ~/dev/gis/basename.c:108

## G_get_datum_by_name

```c
int G_get_datum_by_name(const char *)
```

$GISBASE/include/grass/defs/gis.h:298  def: ~/dev/gis/datum.c:40

## G_get_datumparams_from_projinfo

```c
int G_get_datumparams_from_projinfo(const struct Key_Value *, char *, char *)
```

$GISBASE/include/grass/defs/gis.h:302  def: ~/dev/gis/datum.c:104

## G_get_default_window

```c
void G_get_default_window(struct Cell_head *)
```

$GISBASE/include/grass/defs/gis.h:420  def: ~/dev/gis/get_window.c:97

## G_get_element_window

```c
void G_get_element_window(struct Cell_head *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:421  def: ~/dev/gis/get_window.c:112

## G_get_ellipsoid_by_name

```c
int G_get_ellipsoid_by_name(const char *, double *, double *)
```

$GISBASE/include/grass/defs/gis.h:406  def: ~/dev/gis/get_ellipse.c:102

## G_get_ellipsoid_parameters

```c
int G_get_ellipsoid_parameters(double *, double *)
```

$GISBASE/include/grass/defs/gis.h:404  def: ~/dev/gis/get_ellipse.c:64

## G_get_env_name

```c
const char *G_get_env_name(int)
```

$GISBASE/include/grass/defs/gis.h:335  def: ~/dev/gis/env.c:544

## G_get_gisrc_mode

```c
int G_get_gisrc_mode(void)
```

$GISBASE/include/grass/defs/gis.h:337  def: ~/dev/gis/env.c:71

## G_get_mapset_name

```c
const char *G_get_mapset_name(int)
```

$GISBASE/include/grass/defs/gis.h:602  def: ~/dev/gis/mapset_nme.c:42

## G_get_num_decimals

```c
size_t G_get_num_decimals(const char *)
```

$GISBASE/include/grass/defs/gis.h:205  def: ~/dev/gis/basename.c:52

## G_get_overwrite

```c
int G_get_overwrite(void)
```

$GISBASE/include/grass/defs/gis.h:667  def: ~/dev/gis/parser.c:980

## G_get_projepsg

```c
struct Key_Value *G_get_projepsg(void)
```

$GISBASE/include/grass/defs/gis.h:414  def: ~/dev/gis/get_projinfo.c:100

## G_get_projinfo

```c
struct Key_Value *G_get_projinfo(void)
```

$GISBASE/include/grass/defs/gis.h:413  def: ~/dev/gis/get_projinfo.c:59

## G_get_projsrid

```c
char *G_get_projsrid(void)
```

$GISBASE/include/grass/defs/gis.h:416  def: ~/dev/gis/get_projinfo.c:233

## G_get_projunits

```c
struct Key_Value *G_get_projunits(void)
```

$GISBASE/include/grass/defs/gis.h:412  def: ~/dev/gis/get_projinfo.c:30

## G_get_projwkt

```c
char *G_get_projwkt(void)
```

$GISBASE/include/grass/defs/gis.h:415  def: ~/dev/gis/get_projinfo.c:124

## G_get_set_window

```c
void G_get_set_window(struct Cell_head *)
```

$GISBASE/include/grass/defs/gis.h:779  def: ~/dev/gis/set_window.c:33

## G_get_spheroid_by_name

```c
int G_get_spheroid_by_name(const char *, double *, double *, double *)
```

$GISBASE/include/grass/defs/gis.h:405  def: ~/dev/gis/get_ellipse.c:151

## G_get_timestamps

```c
void G_get_timestamps(const struct TimeStamp *, struct DateTime *, struct DateTime *, int *)
```

$GISBASE/include/grass/defs/gis.h:831  def: ~/dev/gis/timestamp.c:258

## G_get_units_name

```c
const char *G_get_units_name(int, int, int)
```

$GISBASE/include/grass/defs/gis.h:862  def: ~/dev/gis/units.c:200

## G_get_window

```c
void G_get_window(struct Cell_head *)
```

$GISBASE/include/grass/defs/gis.h:419  def: ~/dev/gis/get_window.c:45

## G_getenv

```c
const char *G_getenv(const char *)
```

$GISBASE/include/grass/defs/gis.h:325  def: ~/dev/gis/env.c:358

## G_getenv2

```c
const char *G_getenv2(const char *, int)
```

$GISBASE/include/grass/defs/gis.h:326  def: ~/dev/gis/env.c:384

## G_getenv_nofatal

```c
const char *G_getenv_nofatal(const char *)
```

$GISBASE/include/grass/defs/gis.h:327  def: ~/dev/gis/env.c:403

## G_getenv_nofatal2

```c
const char *G_getenv_nofatal2(const char *, int)
```

$GISBASE/include/grass/defs/gis.h:328  def: ~/dev/gis/env.c:422

## G_getl

```c
int G_getl(char *, int, FILE *)
```

$GISBASE/include/grass/defs/gis.h:425  def: ~/dev/gis/getl.c:31

## G_getl2

```c
int G_getl2(char *, int, FILE *)
```

$GISBASE/include/grass/defs/gis.h:426  def: ~/dev/gis/getl.c:58

## G_gisbase

```c
const char *G_gisbase(void)
```

$GISBASE/include/grass/defs/gis.h:429  def: ~/dev/gis/gisbase.c:39

## G_gisdbase

```c
const char *G_gisdbase(void)
```

$GISBASE/include/grass/defs/gis.h:432  def: ~/dev/gis/gisdbase.c:22

## G_has_raster3d_timestamp

```c
int G_has_raster3d_timestamp(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:845  def: ~/dev/gis/timestamp.c:574

## G_has_raster_timestamp

```c
int G_has_raster_timestamp(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:835  def: ~/dev/gis/timestamp.c:354

## G_has_vector_timestamp

```c
int G_has_vector_timestamp(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:839  def: ~/dev/gis/timestamp.c:420

## G_home

```c
const char *G_home(void)
```

$GISBASE/include/grass/defs/gis.h:451  def: ~/dev/gis/home.c:30

## G_ilist_add

```c
void G_ilist_add(struct ilist *, int)
```

$GISBASE/include/grass/defs/gis.h:458  def: ~/dev/gis/ilist.c:75

## G_important_message

```c
void G_important_message(const char *, ...) __attribute__((format(printf, 1, 2)))
```

$GISBASE/include/grass/defs/gis.h:352  def: ~/dev/gis/error.c:127

## G_incr_void_ptr

```c
void *G_incr_void_ptr(const void *, size_t)
```

$GISBASE/include/grass/defs/gis.h:132  def: ~/dev/gis/alloc.c:182

## G_info_format

```c
int G_info_format(void)
```

$GISBASE/include/grass/defs/gis.h:349  def: ~/dev/gis/error.c:537

## G_init_all

```c
void G_init_all(void)
```

$GISBASE/include/grass/defs/gis.h:437  def: ~/dev/gis/gisinit.c:189

## G_init_counter

```c
void G_init_counter(struct Counter *, int)
```

$GISBASE/include/grass/defs/gis.h:291  def: ~/dev/gis/counter.c:38

## G_init_debug

```c
void G_init_debug(void)
```

$GISBASE/include/grass/defs/gis.h:306  def: ~/dev/gis/debug.c:25

## G_init_env

```c
void G_init_env(void)
```

$GISBASE/include/grass/defs/gis.h:324  def: ~/dev/gis/env.c:81

## G_init_ilist

```c
void G_init_ilist(struct ilist *)
```

$GISBASE/include/grass/defs/gis.h:455  def: ~/dev/gis/ilist.c:55

## G_init_logging

```c
void G_init_logging(void)
```

$GISBASE/include/grass/defs/gis.h:361  def: ~/dev/gis/error.c:352

## G_init_tempfile

```c
void G_init_tempfile(void)
```

$GISBASE/include/grass/defs/gis.h:811  def: ~/dev/gis/tempfile.c:27

## G_init_timestamp

```c
void G_init_timestamp(struct TimeStamp *)
```

$GISBASE/include/grass/defs/gis.h:826  def: ~/dev/gis/timestamp.c:93

## G_init_workers

```c
void G_init_workers(void)
```

$GISBASE/include/grass/defs/gis.h:926  def: ~/dev/gis/worker.c:120, ~/dev/gis/worker.c:179

## G_initialize_done

```c
void G_initialize_done(int *)
```

$GISBASE/include/grass/defs/gis.h:290  def: ~/dev/gis/counter.c:77

## G_insert_commas

```c
int G_insert_commas(char *)
```

$GISBASE/include/grass/defs/gis.h:229  def: ~/dev/gis/commas.c:33

## G_intersect_line_segments

```c
int G_intersect_line_segments(double, double, double, double, double, double, double, double, double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/gis.h:461  def: ~/dev/gis/intersect.c:84

## G_is_absolute_path

```c
int G_is_absolute_path(const char *)
```

$GISBASE/include/grass/defs/gis.h:684  def: ~/dev/gis/paths.c:62

## G_is_dirsep

```c
int G_is_dirsep(char)
```

$GISBASE/include/grass/defs/gis.h:683  def: ~/dev/gis/paths.c:45

## G_is_gisbase

```c
int G_is_gisbase(const char *)
```

$GISBASE/include/grass/defs/gis.h:466  def: ~/dev/gis/is.c:47

## G_is_initialized

```c
int G_is_initialized(int *)
```

$GISBASE/include/grass/defs/gis.h:289  def: ~/dev/gis/counter.c:60

## G_is_little_endian

```c
int G_is_little_endian(void)
```

$GISBASE/include/grass/defs/gis.h:321  def: ~/dev/gis/endian.c:22

## G_is_location

```c
int G_is_location(const char *)
```

$GISBASE/include/grass/defs/gis.h:467  def: ~/dev/gis/is.c:59

## G_is_mapset

```c
int G_is_mapset(const char *)
```

$GISBASE/include/grass/defs/gis.h:468  def: ~/dev/gis/is.c:71

## G_is_mapset_in_search_path

```c
int G_is_mapset_in_search_path(const char *)
```

$GISBASE/include/grass/defs/gis.h:608  def: ~/dev/gis/mapset_nme.c:215

## G_is_units_type_spatial

```c
int G_is_units_type_spatial(int)
```

$GISBASE/include/grass/defs/gis.h:864  def: ~/dev/gis/units.c:131

## G_is_units_type_temporal

```c
int G_is_units_type_temporal(int)
```

$GISBASE/include/grass/defs/gis.h:865  def: ~/dev/gis/units.c:162

## G_join_basename_strings

```c
char *G_join_basename_strings(const char **, size_t)
```

$GISBASE/include/grass/defs/gis.h:208  def: ~/dev/gis/basename.c:125

## G_lat_format

```c
void G_lat_format(double, char *)
```

$GISBASE/include/grass/defs/gis.h:504  def: ~/dev/gis/ll_format.c:40

## G_lat_format_string

```c
const char *G_lat_format_string(void)
```

$GISBASE/include/grass/defs/gis.h:505  def: ~/dev/gis/ll_format.c:50

## G_lat_parts

```c
void G_lat_parts(double, int *, int *, double *, char *)
```

$GISBASE/include/grass/defs/gis.h:510  def: ~/dev/gis/ll_format.c:116

## G_lat_scan

```c
int G_lat_scan(const char *, double *)
```

$GISBASE/include/grass/defs/gis.h:514  def: ~/dev/gis/ll_scan.c:45

## G_legal_filename

```c
int G_legal_filename(const char *)
```

$GISBASE/include/grass/defs/gis.h:489  def: ~/dev/gis/legal_name.c:32

## G_limit_east

```c
int G_limit_east(double *, int)
```

$GISBASE/include/grass/defs/gis.h:903  def: ~/dev/gis/wind_limits.c:30

## G_limit_north

```c
int G_limit_north(double *, int)
```

$GISBASE/include/grass/defs/gis.h:905  def: ~/dev/gis/wind_limits.c:66

## G_limit_south

```c
int G_limit_south(double *, int)
```

$GISBASE/include/grass/defs/gis.h:906  def: ~/dev/gis/wind_limits.c:94

## G_limit_west

```c
int G_limit_west(double *, int)
```

$GISBASE/include/grass/defs/gis.h:904  def: ~/dev/gis/wind_limits.c:49

## G_list

```c
char **G_list(int, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:500  def: ~/dev/gis/list.c:171

## G_list_color_rules

```c
void G_list_color_rules(FILE *)
```

$GISBASE/include/grass/defs/gis.h:221  def: ~/dev/gis/color_rules.c:176

## G_list_color_rules_description_type

```c
void G_list_color_rules_description_type(FILE *, char *)
```

$GISBASE/include/grass/defs/gis.h:222  def: ~/dev/gis/color_rules.c:199

## G_list_element

```c
void G_list_element(const char *, const char *, const char *, int (*)(const char *, const char *, char *))
```

$GISBASE/include/grass/defs/gis.h:498  def: ~/dev/gis/list.c:49

## G_llres_format

```c
void G_llres_format(double, char *)
```

$GISBASE/include/grass/defs/gis.h:508  def: ~/dev/gis/ll_format.c:70

## G_llres_format_string

```c
const char *G_llres_format_string(void)
```

$GISBASE/include/grass/defs/gis.h:509  def: ~/dev/gis/ll_format.c:81

## G_llres_scan

```c
int G_llres_scan(const char *, double *)
```

$GISBASE/include/grass/defs/gis.h:516  def: ~/dev/gis/ll_scan.c:55

## G_locale_dir

```c
const char *G_locale_dir(void)
```

$GISBASE/include/grass/defs/gis.h:444  def: ~/dev/gis/resource_dirs.c:40

## G_location

```c
const char *G_location(void)
```

$GISBASE/include/grass/defs/gis.h:519  def: ~/dev/gis/location.c:30

## G_location_path

```c
char *G_location_path(void)
```

$GISBASE/include/grass/defs/gis.h:520  def: ~/dev/gis/location.c:52

## G_lon_format

```c
void G_lon_format(double, char *)
```

$GISBASE/include/grass/defs/gis.h:506  def: ~/dev/gis/ll_format.c:55

## G_lon_format_string

```c
const char *G_lon_format_string(void)
```

$GISBASE/include/grass/defs/gis.h:507  def: ~/dev/gis/ll_format.c:65

## G_lon_parts

```c
void G_lon_parts(double, int *, int *, double *, char *)
```

$GISBASE/include/grass/defs/gis.h:511  def: ~/dev/gis/ll_format.c:132

## G_lon_scan

```c
int G_lon_scan(const char *, double *)
```

$GISBASE/include/grass/defs/gis.h:515  def: ~/dev/gis/ll_scan.c:50

## G_lookup_key_value_from_file

```c
int G_lookup_key_value_from_file(const char *, const char *, char[], int)
```

$GISBASE/include/grass/defs/gis.h:486  def: ~/dev/gis/key_value4.c:44

## G_lrand48

```c
long G_lrand48(void)
```

$GISBASE/include/grass/defs/gis.h:525  def: ~/dev/gis/lrand48.c:322

## G_ls

```c
void G_ls(const char *, FILE *)
```

$GISBASE/include/grass/defs/gis.h:555  def: ~/dev/gis/ls.c:134

## G_ls2

```c
char **G_ls2(const char *, int *)
```

$GISBASE/include/grass/defs/gis.h:554  def: ~/dev/gis/ls.c:91

## G_ls_format

```c
void G_ls_format(char **, int, int, FILE *)
```

$GISBASE/include/grass/defs/gis.h:556  def: ~/dev/gis/ls.c:162

## G_ls_glob_filter

```c
void *G_ls_glob_filter(const char *, int, int)
```

$GISBASE/include/grass/defs/gis.h:561  def: ~/dev/gis/ls_filter.c:232

## G_ls_regex_filter

```c
void *G_ls_regex_filter(const char *, int, int, int)
```

$GISBASE/include/grass/defs/gis.h:560  def: ~/dev/gis/ls_filter.c:172

## G_lstat

```c
int G_lstat(const char *, struct stat *)
```

$GISBASE/include/grass/defs/gis.h:687  def: ~/dev/gis/paths.c:145

## G_lz4_compress

```c
int G_lz4_compress(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:262  def: ~/dev/gis/cmprlz4.c:78

## G_lz4_expand

```c
int G_lz4_expand(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:264  def: ~/dev/gis/cmprlz4.c:150

## G_make_location

```c
int G_make_location(const char *, struct Cell_head *, const struct Key_Value *, const struct Key_Value *)
```

$GISBASE/include/grass/defs/gis.h:566  def: ~/dev/gis/make_loc.c:51

## G_make_location_crs

```c
int G_make_location_crs(const char *, struct Cell_head *, const struct Key_Value *, const struct Key_Value *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:571  def: ~/dev/gis/make_loc.c:181

## G_make_location_epsg

```c
int G_make_location_epsg(const char *, struct Cell_head *, const struct Key_Value *, const struct Key_Value *, const struct Key_Value *)
```

$GISBASE/include/grass/defs/gis.h:568  def: ~/dev/gis/make_loc.c:125

## G_make_mapset

```c
int G_make_mapset(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:580  def: ~/dev/gis/make_mapset.c:41

## G_make_mapset_dir_object

```c
int G_make_mapset_dir_object(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:594  def: ~/dev/gis/mapset_msc.c:107

## G_make_mapset_element

```c
int G_make_mapset_element(const char *)
```

$GISBASE/include/grass/defs/gis.h:591  def: ~/dev/gis/mapset_msc.c:43

## G_make_mapset_element_tmp

```c
int G_make_mapset_element_tmp(const char *)
```

$GISBASE/include/grass/defs/gis.h:592  def: ~/dev/gis/mapset_msc.c:130

## G_make_mapset_object_group

```c
int G_make_mapset_object_group(const char *)
```

$GISBASE/include/grass/defs/gis.h:593  def: ~/dev/gis/mapset_msc.c:73

## G_make_mapset_object_group_basedir

```c
int G_make_mapset_object_group_basedir(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:596  def: ~/dev/gis/mapset_msc.c:174

## G_make_mapset_object_group_tmp

```c
int G_make_mapset_object_group_tmp(const char *)
```

$GISBASE/include/grass/defs/gis.h:595  def: ~/dev/gis/mapset_msc.c:152

## G_mapset

```c
const char *G_mapset(void)
```

$GISBASE/include/grass/defs/gis.h:587  def: ~/dev/gis/mapset.c:31

## G_mapset_path

```c
char *G_mapset_path(void)
```

$GISBASE/include/grass/defs/gis.h:588  def: ~/dev/gis/mapset.c:71

## G_mapset_permissions

```c
int G_mapset_permissions(const char *)
```

$GISBASE/include/grass/defs/gis.h:598  def: ~/dev/gis/mapset_msc.c:290

## G_mapset_permissions2

```c
int G_mapset_permissions2(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:599  def: ~/dev/gis/mapset_msc.c:319

## G_meridional_radius_of_curvature

```c
double G_meridional_radius_of_curvature(double, double, double)
```

$GISBASE/include/grass/defs/gis.h:749  def: ~/dev/gis/radii.c:78

## G_message

```c
void G_message(const char *, ...) __attribute__((format(printf, 1, 2)))
```

$GISBASE/include/grass/defs/gis.h:350  def: ~/dev/gis/error.c:86

## G_meters_to_units_factor

```c
double G_meters_to_units_factor(int)
```

$GISBASE/include/grass/defs/gis.h:860  def: ~/dev/gis/units.c:36

## G_meters_to_units_factor_sq

```c
double G_meters_to_units_factor_sq(int)
```

$GISBASE/include/grass/defs/gis.h:861  def: ~/dev/gis/units.c:86

## G_mkdir

```c
int G_mkdir(const char *)
```

$GISBASE/include/grass/defs/gis.h:682  def: ~/dev/gis/paths.c:27

## G_mkstemp

```c
int G_mkstemp(char *, int, int)
```

$GISBASE/include/grass/defs/gis.h:822  def: ~/dev/gis/mkstemp.c:125

## G_mkstemp_fp

```c
FILE *G_mkstemp_fp(char *, int, int)
```

$GISBASE/include/grass/defs/gis.h:823  def: ~/dev/gis/mkstemp.c:159

## G_mktemp

```c
char *G_mktemp(char *)
```

$GISBASE/include/grass/defs/gis.h:821  def: ~/dev/gis/mkstemp.c:103

## G_mrand48

```c
long G_mrand48(void)
```

$GISBASE/include/grass/defs/gis.h:526  def: ~/dev/gis/lrand48.c:343

## G_myname

```c
char *G_myname(void)
```

$GISBASE/include/grass/defs/gis.h:611  def: ~/dev/gis/myname.c:28

## G_name_is_fully_qualified

```c
int G_name_is_fully_qualified(const char *, char *, char *)
```

$GISBASE/include/grass/defs/gis.h:621  def: ~/dev/gis/nme_in_mps.c:34

## G_new_ilist

```c
struct ilist *G_new_ilist(void)
```

$GISBASE/include/grass/defs/gis.h:457  def: ~/dev/gis/ilist.c:40

## G_newlines_to_spaces

```c
void G_newlines_to_spaces(char *)
```

$GISBASE/include/grass/defs/gis.h:618  def: ~/dev/gis/nl_to_spaces.c:3

## G_no_compress

```c
int G_no_compress(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:245  def: ~/dev/gis/compress.c:152

## G_no_expand

```c
int G_no_expand(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:247  def: ~/dev/gis/compress.c:173

## G_number_of_tokens

```c
int G_number_of_tokens(char **)
```

$GISBASE/include/grass/defs/gis.h:853  def: ~/dev/gis/token.c:176

## G_open_mail

```c
FILE *G_open_mail(struct Popen *)
```

$GISBASE/include/grass/defs/gis.h:652  def: ~/dev/gis/pager.c:45

## G_open_new

```c
int G_open_new(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:629  def: ~/dev/gis/open.c:145

## G_open_new_misc

```c
int G_open_new_misc(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:638  def: ~/dev/gis/open_misc.c:103

## G_open_old

```c
int G_open_old(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:630  def: ~/dev/gis/open.c:166

## G_open_old_misc

```c
int G_open_old_misc(const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:639  def: ~/dev/gis/open_misc.c:124

## G_open_option_file

```c
FILE *G_open_option_file(const struct Option *)
```

$GISBASE/include/grass/defs/gis.h:669  def: ~/dev/gis/parser.c:1982

## G_open_pager

```c
FILE *G_open_pager(struct Popen *)
```

$GISBASE/include/grass/defs/gis.h:650  def: ~/dev/gis/pager.c:13

## G_open_update

```c
int G_open_update(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:631  def: ~/dev/gis/open.c:186

## G_open_update_misc

```c
int G_open_update_misc(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:640  def: ~/dev/gis/open_misc.c:144

## G_option_collective

```c
void G_option_collective(void *, ...)
```

$GISBASE/include/grass/defs/gis.h:679  def: ~/dev/gis/parser_dependencies.c:382

## G_option_excludes

```c
void G_option_excludes(void *, ...)
```

$GISBASE/include/grass/defs/gis.h:678  def: ~/dev/gis/parser_dependencies.c:351

## G_option_exclusive

```c
void G_option_exclusive(void *, ...)
```

$GISBASE/include/grass/defs/gis.h:674  def: ~/dev/gis/parser_dependencies.c:216

## G_option_required

```c
void G_option_required(void *, ...)
```

$GISBASE/include/grass/defs/gis.h:675  def: ~/dev/gis/parser_dependencies.c:244

## G_option_requires

```c
void G_option_requires(void *, ...)
```

$GISBASE/include/grass/defs/gis.h:676  def: ~/dev/gis/parser_dependencies.c:280

## G_option_requires_all

```c
void G_option_requires_all(void *, ...)
```

$GISBASE/include/grass/defs/gis.h:677  def: ~/dev/gis/parser_dependencies.c:320

## G_option_rule

```c
void G_option_rule(int, int, void **)
```

$GISBASE/include/grass/defs/gis.h:673  def: ~/dev/gis/parser_dependencies.c:76

## G_option_to_separator

```c
char *G_option_to_separator(const struct Option *)
```

$GISBASE/include/grass/defs/gis.h:668  def: ~/dev/gis/parser.c:1920

## G_original_program_name

```c
const char *G_original_program_name(void)
```

$GISBASE/include/grass/defs/gis.h:722  def: ~/dev/gis/progrm_nme.c:44

## G_owner

```c
int G_owner(const char *)
```

$GISBASE/include/grass/defs/gis.h:689  def: ~/dev/gis/paths.c:164

## G_parser

```c
int G_parser(int, char **)
```

$GISBASE/include/grass/defs/gis.h:662  def: ~/dev/gis/parser.c:319

## G_percent

```c
void G_percent(long, long, int)
```

$GISBASE/include/grass/defs/gis.h:692  def: ~/dev/gis/percent.c:59

## G_percent_reset

```c
void G_percent_reset(void)
```

$GISBASE/include/grass/defs/gis.h:693  def: ~/dev/gis/percent.c:115

## G_planimetric_polygon_area

```c
double G_planimetric_polygon_area(const double *, const double *, int)
```

$GISBASE/include/grass/defs/gis.h:161  def: ~/dev/gis/area_poly2.c:23

## G_plot_area

```c
int G_plot_area(double *const *, double *const *, int *, int)
```

$GISBASE/include/grass/defs/gis.h:714  def: ~/dev/gis/plot.c:533

## G_plot_fx

```c
void G_plot_fx(double (*)(double), double, double)
```

$GISBASE/include/grass/defs/gis.h:715  def: ~/dev/gis/plot.c:814

## G_plot_line

```c
void G_plot_line(double, double, double, double)
```

$GISBASE/include/grass/defs/gis.h:711  def: ~/dev/gis/plot.c:206

## G_plot_line2

```c
void G_plot_line2(double, double, double, double)
```

$GISBASE/include/grass/defs/gis.h:712  def: ~/dev/gis/plot.c:221

## G_plot_point

```c
void G_plot_point(double, double)
```

$GISBASE/include/grass/defs/gis.h:710  def: ~/dev/gis/plot.c:187

## G_plot_polygon

```c
int G_plot_polygon(const double *, const double *, int)
```

$GISBASE/include/grass/defs/gis.h:713  def: ~/dev/gis/plot.c:401

## G_plot_where_en

```c
void G_plot_where_en(int, int, double *, double *)
```

$GISBASE/include/grass/defs/gis.h:709  def: ~/dev/gis/plot.c:175

## G_plot_where_xy

```c
void G_plot_where_xy(double, double, int *, int *)
```

$GISBASE/include/grass/defs/gis.h:708  def: ~/dev/gis/plot.c:158

## G_point_in_region

```c
int G_point_in_region(double, double)
```

$GISBASE/include/grass/defs/gis.h:899  def: ~/dev/gis/wind_in.c:24

## G_point_in_window

```c
int G_point_in_window(double, double, const struct Cell_head *)
```

$GISBASE/include/grass/defs/gis.h:900  def: ~/dev/gis/wind_in.c:46

## G_pole_in_polygon

```c
int G_pole_in_polygon(const double *, const double *, int)
```

$GISBASE/include/grass/defs/gis.h:718  def: ~/dev/gis/pole_in_poly.c:33

## G_popen_clear

```c
void G_popen_clear(struct Popen *)
```

$GISBASE/include/grass/defs/gis.h:699  def: ~/dev/gis/popen.c:56

## G_popen_close

```c
int G_popen_close(struct Popen *)
```

$GISBASE/include/grass/defs/gis.h:702  def: ~/dev/gis/popen.c:84

## G_popen_read

```c
FILE *G_popen_read(struct Popen *, const char *, const char **)
```

$GISBASE/include/grass/defs/gis.h:701  def: ~/dev/gis/popen.c:67

## G_popen_write

```c
FILE *G_popen_write(struct Popen *, const char *, const char **)
```

$GISBASE/include/grass/defs/gis.h:700  def: ~/dev/gis/popen.c:62

## G_program_name

```c
const char *G_program_name(void)
```

$GISBASE/include/grass/defs/gis.h:721  def: ~/dev/gis/progrm_nme.c:26

## G_progress

```c
void G_progress(long, int)
```

$GISBASE/include/grass/defs/gis.h:694  def: ~/dev/gis/percent.c:156

## G_projection

```c
int G_projection(void)
```

$GISBASE/include/grass/defs/gis.h:726  def: ~/dev/gis/proj1.c:30

## G_projection_name

```c
const char *G_projection_name(int)
```

$GISBASE/include/grass/defs/gis.h:730  def: ~/dev/gis/proj2.c:53

## G_projection_units

```c
int G_projection_units(int)
```

$GISBASE/include/grass/defs/gis.h:729  def: ~/dev/gis/proj2.c:30

## G_put_3dview

```c
int G_put_3dview(const char *, const struct G_3dview *, const struct Cell_head *)
```

$GISBASE/include/grass/defs/gis.h:882  def: ~/dev/gis/view.c:158

## G_put_element_window

```c
int G_put_element_window(const struct Cell_head *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:743  def: ~/dev/gis/put_window.c:72

## G_put_window

```c
int G_put_window(const struct Cell_head *)
```

$GISBASE/include/grass/defs/gis.h:742  def: ~/dev/gis/put_window.c:44

## G_putenv

```c
void G_putenv(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:746  def: ~/dev/gis/putenv.c:29

## G_radius_of_conformal_tangent_sphere

```c
double G_radius_of_conformal_tangent_sphere(double, double, double)
```

$GISBASE/include/grass/defs/gis.h:751  def: ~/dev/gis/radii.c:131

## G_random_advance

```c
void G_random_advance(struct G_random_state *, int64_t)
```

$GISBASE/include/grass/defs/gis.h:540  def: ~/dev/gis/lrand48.c:774

## G_random_double

```c
double G_random_double(struct G_random_state *)
```

$GISBASE/include/grass/defs/gis.h:541  def: ~/dev/gis/lrand48.c:797

## G_random_generate_seed

```c
int64_t G_random_generate_seed(void)
```

$GISBASE/include/grass/defs/gis.h:545  def: ~/dev/gis/lrand48.c:211

## G_random_init_layout

```c
void G_random_init_layout(struct G_random_layout *, int64_t, int64_t)
```

$GISBASE/include/grass/defs/gis.h:533  def: ~/dev/gis/lrand48.c:632

## G_random_init_layout_bounded

```c
void G_random_init_layout_bounded(struct G_random_layout *, int64_t, int64_t, int64_t)
```

$GISBASE/include/grass/defs/gis.h:531  def: ~/dev/gis/lrand48.c:577

## G_random_init_layout_exact

```c
void G_random_init_layout_exact(struct G_random_layout *, int64_t, int64_t, int64_t)
```

$GISBASE/include/grass/defs/gis.h:529  def: ~/dev/gis/lrand48.c:536

## G_random_int

```c
int G_random_int(struct G_random_state *)
```

$GISBASE/include/grass/defs/gis.h:542  def: ~/dev/gis/lrand48.c:849

## G_random_int32

```c
int32_t G_random_int32(struct G_random_state *)
```

$GISBASE/include/grass/defs/gis.h:543  def: ~/dev/gis/lrand48.c:832

## G_random_layout_batches

```c
int64_t G_random_layout_batches(const struct G_random_layout *)
```

$GISBASE/include/grass/defs/gis.h:534  def: ~/dev/gis/lrand48.c:663

## G_random_layout_length

```c
int64_t G_random_layout_length(const struct G_random_layout *)
```

$GISBASE/include/grass/defs/gis.h:535  def: ~/dev/gis/lrand48.c:676

## G_random_parse_seed

```c
const char *G_random_parse_seed(const char *, int64_t *)
```

$GISBASE/include/grass/defs/gis.h:546  def: ~/dev/gis/lrand48.c:156

## G_random_seed_from_option

```c
int64_t G_random_seed_from_option(const struct Option *)
```

$GISBASE/include/grass/defs/gis.h:549  def: ~/dev/gis/random_options.c:32

## G_random_state_for_batch

```c
void G_random_state_for_batch(struct G_random_state *, const struct G_random_layout *, int64_t, int64_t)
```

$GISBASE/include/grass/defs/gis.h:538  def: ~/dev/gis/lrand48.c:708

## G_random_state_for_unit

```c
void G_random_state_for_unit(struct G_random_state *, const struct G_random_layout *, int64_t)
```

$GISBASE/include/grass/defs/gis.h:536  def: ~/dev/gis/lrand48.c:756

## G_random_state_from_seed

```c
void G_random_state_from_seed(struct G_random_state *, int64_t)
```

$GISBASE/include/grass/defs/gis.h:528  def: ~/dev/gis/lrand48.c:503

## G_random_uint32

```c
uint32_t G_random_uint32(struct G_random_state *)
```

$GISBASE/include/grass/defs/gis.h:544  def: ~/dev/gis/lrand48.c:815

## G_rasprintf

```c
int G_rasprintf(char **, size_t *, const char *, ...) __attribute__((format(printf, 3, 4)))
```

$GISBASE/include/grass/defs/gis.h:184  def: ~/dev/gis/asprintf.c:96

## G_rc_path

```c
char *G_rc_path(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:869  def: ~/dev/gis/user_config.c:286

## G_read_compressed

```c
int G_read_compressed(int, int, unsigned char *, int, int)
```

$GISBASE/include/grass/defs/gis.h:239  def: ~/dev/gis/compress.c:246

## G_read_datum_table

```c
void G_read_datum_table(void)
```

$GISBASE/include/grass/defs/gis.h:303  def: ~/dev/gis/datum.c:138

## G_read_ellipsoid_table

```c
int G_read_ellipsoid_table(int)
```

$GISBASE/include/grass/defs/gis.h:409  def: ~/dev/gis/get_ellipse.c:244

## G_read_key_value_file

```c
struct Key_Value *G_read_key_value_file(const char *)
```

$GISBASE/include/grass/defs/gis.h:482  def: ~/dev/gis/key_value3.c:53

## G_read_raster3d_timestamp

```c
int G_read_raster3d_timestamp(const char *, const char *, struct TimeStamp *)
```

$GISBASE/include/grass/defs/gis.h:846  def: ~/dev/gis/timestamp.c:592

## G_read_raster_timestamp

```c
int G_read_raster_timestamp(const char *, const char *, struct TimeStamp *)
```

$GISBASE/include/grass/defs/gis.h:836  def: ~/dev/gis/timestamp.c:372

## G_read_vector_timestamp

```c
int G_read_vector_timestamp(const char *, const char *, const char *, struct TimeStamp *)
```

$GISBASE/include/grass/defs/gis.h:840  def: ~/dev/gis/timestamp.c:456

## G_recreate_command

```c
char *G_recreate_command(void)
```

$GISBASE/include/grass/defs/gis.h:664  def: ~/dev/gis/parser.c:861

## G_recursive_copy

```c
int G_recursive_copy(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:283  def: ~/dev/gis/copy_dir.c:67

## G_recursive_remove

```c
int G_recursive_remove(const char *)
```

$GISBASE/include/grass/defs/gis.h:760  def: ~/dev/gis/remove.c:110

## G_remove

```c
int G_remove(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:758  def: ~/dev/gis/remove.c:41

## G_remove_commas

```c
void G_remove_commas(char *)
```

$GISBASE/include/grass/defs/gis.h:230  def: ~/dev/gis/commas.c:81

## G_remove_error_handler

```c
void G_remove_error_handler(void (*)(void *), void *)
```

$GISBASE/include/grass/defs/gis.h:448  def: ~/dev/gis/handler.c:82

## G_remove_misc

```c
int G_remove_misc(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:759  def: ~/dev/gis/remove.c:62

## G_remove_raster3d_timestamp

```c
int G_remove_raster3d_timestamp(const char *)
```

$GISBASE/include/grass/defs/gis.h:847  def: ~/dev/gis/timestamp.c:625

## G_remove_raster_timestamp

```c
int G_remove_raster_timestamp(const char *)
```

$GISBASE/include/grass/defs/gis.h:838  def: ~/dev/gis/timestamp.c:405

## G_remove_vector_timestamp

```c
int G_remove_vector_timestamp(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:844  def: ~/dev/gis/timestamp.c:551

## G_rename

```c
int G_rename(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:764  def: ~/dev/gis/rename.c:67

## G_rename_file

```c
int G_rename_file(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:763  def: ~/dev/gis/rename.c:29

## G_reset_mapsets

```c
void G_reset_mapsets(void)
```

$GISBASE/include/grass/defs/gis.h:605  def: ~/dev/gis/mapset_nme.c:133

## G_rhumbline_lat_from_lon

```c
double G_rhumbline_lat_from_lon(double)
```

$GISBASE/include/grass/defs/gis.h:768  def: ~/dev/gis/rhumbline.c:93

## G_rle_compress

```c
int G_rle_compress(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:250  def: ~/dev/gis/cmprrle.c:70

## G_rle_expand

```c
int G_rle_expand(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:252  def: ~/dev/gis/cmprrle.c:136

## G_rotate_around_point

```c
void G_rotate_around_point(double, double, double *, double *, double)
```

$GISBASE/include/grass/defs/gis.h:771  def: ~/dev/gis/rotate.c:30

## G_rotate_around_point_int

```c
void G_rotate_around_point_int(int, int, int *, int *, double)
```

$GISBASE/include/grass/defs/gis.h:772  def: ~/dev/gis/rotate.c:57

## G_saprintf

```c
int G_saprintf(char *, const char *, ...)
```

$GISBASE/include/grass/defs/gis.h:190  def: ~/dev/gis/aprintf.c:513

## G_scan_easting

```c
int G_scan_easting(const char *, double *, int)
```

$GISBASE/include/grass/defs/gis.h:915  def: ~/dev/gis/wind_scan.c:67

## G_scan_northing

```c
int G_scan_northing(const char *, double *, int)
```

$GISBASE/include/grass/defs/gis.h:914  def: ~/dev/gis/wind_scan.c:36

## G_scan_resolution

```c
int G_scan_resolution(const char *, double *, int)
```

$GISBASE/include/grass/defs/gis.h:916  def: ~/dev/gis/wind_scan.c:98

## G_scan_timestamp

```c
int G_scan_timestamp(struct TimeStamp *, const char *)
```

$GISBASE/include/grass/defs/gis.h:834  def: ~/dev/gis/timestamp.c:215

## G_set_distance_to_line_tolerance

```c
void G_set_distance_to_line_tolerance(double)
```

$GISBASE/include/grass/defs/gis.h:493  def: ~/dev/gis/line_dist.c:8

## G_set_error_routine

```c
void G_set_error_routine(int (*)(const char *, int))
```

$GISBASE/include/grass/defs/gis.h:359  def: ~/dev/gis/error.c:257

## G_set_geodesic_distance_lat1

```c
void G_set_geodesic_distance_lat1(double)
```

$GISBASE/include/grass/defs/gis.h:398  def: ~/dev/gis/geodist.c:69

## G_set_geodesic_distance_lat2

```c
void G_set_geodesic_distance_lat2(double)
```

$GISBASE/include/grass/defs/gis.h:399  def: ~/dev/gis/geodist.c:83

## G_set_gisrc_mode

```c
void G_set_gisrc_mode(int)
```

$GISBASE/include/grass/defs/gis.h:336  def: ~/dev/gis/env.c:61

## G_set_key_value

```c
void G_set_key_value(const char *, const char *, struct Key_Value *)
```

$GISBASE/include/grass/defs/gis.h:472  def: ~/dev/gis/key_value1.c:37

## G_set_keywords

```c
void G_set_keywords(const char *)
```

$GISBASE/include/grass/defs/gis.h:666  def: ~/dev/gis/parser.c:905

## G_set_ls_exclude_filter

```c
void G_set_ls_exclude_filter(int (*)(const char *, void *), void *)
```

$GISBASE/include/grass/defs/gis.h:553  def: ~/dev/gis/ls.c:69

## G_set_ls_filter

```c
void G_set_ls_filter(int (*)(const char *, void *), void *)
```

$GISBASE/include/grass/defs/gis.h:552  def: ~/dev/gis/ls.c:63

## G_set_omp_num_threads

```c
int G_set_omp_num_threads(struct Option *)
```

$GISBASE/include/grass/defs/gis.h:626  def: ~/dev/gis/omp_threads.c:26

## G_set_percent_routine

```c
void G_set_percent_routine(int (*)(int))
```

$GISBASE/include/grass/defs/gis.h:695  def: ~/dev/gis/percent.c:190

## G_set_program_name

```c
void G_set_program_name(const char *)
```

$GISBASE/include/grass/defs/gis.h:723  def: ~/dev/gis/progrm_nme.c:59

## G_set_timestamp

```c
void G_set_timestamp(struct TimeStamp *, const struct DateTime *)
```

$GISBASE/include/grass/defs/gis.h:827  def: ~/dev/gis/timestamp.c:104

## G_set_timestamp_range

```c
void G_set_timestamp_range(struct TimeStamp *, const struct DateTime *, const struct DateTime *)
```

$GISBASE/include/grass/defs/gis.h:828  def: ~/dev/gis/timestamp.c:116

## G_set_verbose

```c
int G_set_verbose(int)
```

$GISBASE/include/grass/defs/gis.h:877  def: ~/dev/gis/verbose.c:123

## G_set_window

```c
void G_set_window(struct Cell_head *)
```

$GISBASE/include/grass/defs/gis.h:780  def: ~/dev/gis/set_window.c:51

## G_setenv

```c
void G_setenv(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:329  def: ~/dev/gis/env.c:440

## G_setenv2

```c
void G_setenv2(const char *, const char *, int)
```

$GISBASE/include/grass/defs/gis.h:330  def: ~/dev/gis/env.c:457

## G_setenv_nogisrc

```c
void G_setenv_nogisrc(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:331  def: ~/dev/gis/env.c:470

## G_setenv_nogisrc2

```c
void G_setenv_nogisrc2(const char *, const char *, int)
```

$GISBASE/include/grass/defs/gis.h:332  def: ~/dev/gis/env.c:484

## G_setup_fill

```c
void G_setup_fill(int)
```

$GISBASE/include/grass/defs/gis.h:707  def: ~/dev/gis/plot.c:131

## G_setup_plot

```c
void G_setup_plot(double, double, double, double, int (*)(int, int), int (*)(int, int))
```

$GISBASE/include/grass/defs/gis.h:705  def: ~/dev/gis/plot.c:95

## G_shortest_way

```c
void G_shortest_way(double *, double *)
```

$GISBASE/include/grass/defs/gis.h:784  def: ~/dev/gis/short_way.c:25

## G_sleep

```c
void G_sleep(unsigned int)
```

$GISBASE/include/grass/defs/gis.h:787  def: ~/dev/gis/sleep.c:11

## G_sleep_on_error

```c
int G_sleep_on_error(int)
```

$GISBASE/include/grass/defs/gis.h:358  def: ~/dev/gis/error.c:239

## G_snaprintf

```c
int G_snaprintf(char *, size_t, const char *, ...)
```

$GISBASE/include/grass/defs/gis.h:191  def: ~/dev/gis/aprintf.c:535

## G_snprintf

```c
int G_snprintf(char *, size_t, const char *, ...) __attribute__((format(printf, 3, 4)))
```

$GISBASE/include/grass/defs/gis.h:790  def: ~/dev/gis/snprintf.c:39

## G_squeeze

```c
void G_squeeze(char *)
```

$GISBASE/include/grass/defs/gis.h:807  def: ~/dev/gis/strings.c:445

## G_srand48

```c
void G_srand48(long)
```

$GISBASE/include/grass/defs/gis.h:523  def: ~/dev/gis/lrand48.c:117

## G_srand48_auto

```c
long G_srand48_auto(void)
```

$GISBASE/include/grass/defs/gis.h:524  def: ~/dev/gis/lrand48.c:258

## G_stat

```c
int G_stat(const char *, struct stat *)
```

$GISBASE/include/grass/defs/gis.h:688  def: ~/dev/gis/paths.c:128

## G_store

```c
char *G_store(const char *)
```

$GISBASE/include/grass/defs/gis.h:796  def: ~/dev/gis/strings.c:86

## G_store_lower

```c
char *G_store_lower(const char *)
```

$GISBASE/include/grass/defs/gis.h:798  def: ~/dev/gis/strings.c:140

## G_store_upper

```c
char *G_store_upper(const char *)
```

$GISBASE/include/grass/defs/gis.h:797  def: ~/dev/gis/strings.c:116

## G_str_concat

```c
char *G_str_concat(const char **, int, const char *, int)
```

$GISBASE/include/grass/defs/gis.h:801  def: ~/dev/gis/strings.c:266

## G_str_replace

```c
char *G_str_replace(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:800  def: ~/dev/gis/strings.c:188

## G_str_to_lower

```c
void G_str_to_lower(char *)
```

$GISBASE/include/grass/defs/gis.h:805  def: ~/dev/gis/strings.c:382

## G_str_to_sql

```c
int G_str_to_sql(char *)
```

$GISBASE/include/grass/defs/gis.h:806  def: ~/dev/gis/strings.c:402

## G_str_to_upper

```c
void G_str_to_upper(char *)
```

$GISBASE/include/grass/defs/gis.h:804  def: ~/dev/gis/strings.c:364

## G_strcasecmp

```c
int G_strcasecmp(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:794  def: ~/dev/gis/strings.c:46

## G_strcasestr

```c
char *G_strcasestr(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:808  def: ~/dev/gis/strings.c:475

## G_strchg

```c
char *G_strchg(char *, char, char)
```

$GISBASE/include/grass/defs/gis.h:799  def: ~/dev/gis/strings.c:159

## G_strip

```c
void G_strip(char *)
```

$GISBASE/include/grass/defs/gis.h:802  def: ~/dev/gis/strings.c:299

## G_strlcat

```c
size_t G_strlcat(char *, const char *, size_t)
```

$GISBASE/include/grass/defs/gis.h:198  def: ~/dev/gis/strlcat.c:59

## G_strlcpy

```c
size_t G_strlcpy(char *, const char *, size_t)
```

$GISBASE/include/grass/defs/gis.h:201  def: ~/dev/gis/strlcpy.c:54

## G_strncasecmp

```c
int G_strncasecmp(const char *, const char *, int)
```

$GISBASE/include/grass/defs/gis.h:795  def: ~/dev/gis/strings.c:68

## G_suppress_warnings

```c
int G_suppress_warnings(int)
```

$GISBASE/include/grass/defs/gis.h:357  def: ~/dev/gis/error.c:219

## G_switch_env

```c
void G_switch_env(void)
```

$GISBASE/include/grass/defs/gis.h:339  def: ~/dev/gis/env.c:589

## G_switch_search_path

```c
void G_switch_search_path(void)
```

$GISBASE/include/grass/defs/gis.h:604  def: ~/dev/gis/mapset_nme.c:115

## G_temp_element

```c
void G_temp_element(char *)
```

$GISBASE/include/grass/defs/gis.h:816  def: ~/dev/gis/tempfile.c:146

## G_tempfile

```c
char *G_tempfile(void)
```

$GISBASE/include/grass/defs/gis.h:812  def: ~/dev/gis/tempfile.c:60

## G_tempfile_basedir

```c
char *G_tempfile_basedir(const char *)
```

$GISBASE/include/grass/defs/gis.h:813  def: ~/dev/gis/tempfile.c:75

## G_tempfile_pid

```c
char *G_tempfile_pid(int)
```

$GISBASE/include/grass/defs/gis.h:814  def: ~/dev/gis/tempfile.c:88

## G_tempfile_pid_basedir

```c
char *G_tempfile_pid_basedir(int, const char *)
```

$GISBASE/include/grass/defs/gis.h:815  def: ~/dev/gis/tempfile.c:119

## G_tokenize

```c
char **G_tokenize(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:851  def: ~/dev/gis/token.c:45

## G_tokenize2

```c
char **G_tokenize2(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:852  def: ~/dev/gis/token.c:81

## G_tolcase

```c
char *G_tolcase(char *)
```

$GISBASE/include/grass/defs/gis.h:583  def: ~/dev/gis/mapcase.c:17

## G_toucase

```c
char *G_toucase(char *)
```

$GISBASE/include/grass/defs/gis.h:584  def: ~/dev/gis/mapcase.c:44

## G_transverse_radius_of_curvature

```c
double G_transverse_radius_of_curvature(double, double, double)
```

$GISBASE/include/grass/defs/gis.h:750  def: ~/dev/gis/radii.c:104

## G_trim_decimal

```c
void G_trim_decimal(char *)
```

$GISBASE/include/grass/defs/gis.h:857  def: ~/dev/gis/trim_dec.c:22

## G_units

```c
int G_units(const char *)
```

$GISBASE/include/grass/defs/gis.h:863  def: ~/dev/gis/units.c:404

## G_unqualified_name

```c
int G_unqualified_name(const char *, const char *, char *, char *)
```

$GISBASE/include/grass/defs/gis.h:623  def: ~/dev/gis/nme_in_mps.c:132

## G_unset_error_routine

```c
void G_unset_error_routine(void)
```

$GISBASE/include/grass/defs/gis.h:360  def: ~/dev/gis/error.c:271

## G_unset_percent_routine

```c
void G_unset_percent_routine(void)
```

$GISBASE/include/grass/defs/gis.h:696  def: ~/dev/gis/percent.c:201

## G_unset_window

```c
void G_unset_window(void)
```

$GISBASE/include/grass/defs/gis.h:781  def: ~/dev/gis/get_window.c:137

## G_unsetenv

```c
void G_unsetenv(const char *)
```

$GISBASE/include/grass/defs/gis.h:333  def: ~/dev/gis/env.c:497

## G_unsetenv2

```c
void G_unsetenv2(const char *, int)
```

$GISBASE/include/grass/defs/gis.h:334  def: ~/dev/gis/env.c:512

## G_update_key_value_file

```c
void G_update_key_value_file(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:485  def: ~/dev/gis/key_value4.c:22

## G_usage

```c
void G_usage(void)
```

$GISBASE/include/grass/defs/gis.h:663  def: ~/dev/gis/parser_help.c:46

## G_vaprintf

```c
int G_vaprintf(const char *, va_list)
```

$GISBASE/include/grass/defs/gis.h:192  def: ~/dev/gis/aprintf.c:387

## G_vasprintf

```c
int G_vasprintf(char **, const char *, va_list)
```

$GISBASE/include/grass/defs/gis.h:180  def: ~/dev/gis/asprintf.c:38

## G_verbose

```c
int G_verbose(void)
```

$GISBASE/include/grass/defs/gis.h:873  def: ~/dev/gis/verbose.c:58

## G_verbose_max

```c
int G_verbose_max(void)
```

$GISBASE/include/grass/defs/gis.h:876  def: ~/dev/gis/verbose.c:79

## G_verbose_message

```c
void G_verbose_message(const char *, ...) __attribute__((format(printf, 1, 2)))
```

$GISBASE/include/grass/defs/gis.h:351  def: ~/dev/gis/error.c:105

## G_verbose_min

```c
int G_verbose_min(void)
```

$GISBASE/include/grass/defs/gis.h:874  def: ~/dev/gis/verbose.c:99

## G_verbose_std

```c
int G_verbose_std(void)
```

$GISBASE/include/grass/defs/gis.h:875  def: ~/dev/gis/verbose.c:89

## G_vfaprintf

```c
int G_vfaprintf(FILE *, const char *, va_list)
```

$GISBASE/include/grass/defs/gis.h:193  def: ~/dev/gis/aprintf.c:400

## G_vsaprintf

```c
int G_vsaprintf(char *, const char *, va_list)
```

$GISBASE/include/grass/defs/gis.h:194  def: ~/dev/gis/aprintf.c:419

## G_vsnaprintf

```c
int G_vsnaprintf(char *, size_t, const char *, va_list)
```

$GISBASE/include/grass/defs/gis.h:195  def: ~/dev/gis/aprintf.c:440

## G_warning

```c
void G_warning(const char *, ...) __attribute__((format(printf, 1, 2)))
```

$GISBASE/include/grass/defs/gis.h:356  def: ~/dev/gis/error.c:200

## G_whoami

```c
const char *G_whoami(void)
```

$GISBASE/include/grass/defs/gis.h:887  def: ~/dev/gis/whoami.c:32

## G_window_overlap

```c
int G_window_overlap(const struct Cell_head *, double, double, double, double)
```

$GISBASE/include/grass/defs/gis.h:909  def: ~/dev/gis/wind_overlap.c:32

## G_window_percentage_overlap

```c
double G_window_percentage_overlap(const struct Cell_head *, double, double, double, double)
```

$GISBASE/include/grass/defs/gis.h:910  def: ~/dev/gis/wind_overlap.c:76

## G_write_compressed

```c
int G_write_compressed(int, unsigned char *, int, int)
```

$GISBASE/include/grass/defs/gis.h:237  def: ~/dev/gis/compress.c:326

## G_write_key_value_file

```c
void G_write_key_value_file(const char *, const struct Key_Value *)
```

$GISBASE/include/grass/defs/gis.h:481  def: ~/dev/gis/key_value3.c:26

## G_write_projsrid

```c
int G_write_projsrid(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:574  def: ~/dev/gis/make_loc.c:557

## G_write_projwkt

```c
int G_write_projwkt(const char *, const char *)
```

$GISBASE/include/grass/defs/gis.h:575  def: ~/dev/gis/make_loc.c:506

## G_write_raster3d_timestamp

```c
int G_write_raster3d_timestamp(const char *, const struct TimeStamp *)
```

$GISBASE/include/grass/defs/gis.h:848  def: ~/dev/gis/timestamp.c:609

## G_write_raster_timestamp

```c
int G_write_raster_timestamp(const char *, const struct TimeStamp *)
```

$GISBASE/include/grass/defs/gis.h:837  def: ~/dev/gis/timestamp.c:389

## G_write_timestamp

```c
int G_write_timestamp(FILE *, const struct TimeStamp *)
```

$GISBASE/include/grass/defs/gis.h:830  def: ~/dev/gis/timestamp.c:158

## G_write_unompressed

```c
int G_write_unompressed(int, unsigned char *, int)
```

$GISBASE/include/grass/defs/gis.h:238

## G_write_vector_timestamp

```c
int G_write_vector_timestamp(const char *, const char *, const struct TimeStamp *)
```

$GISBASE/include/grass/defs/gis.h:842  def: ~/dev/gis/timestamp.c:505

## G_write_zeros

```c
void G_write_zeros(int, size_t)
```

$GISBASE/include/grass/defs/gis.h:934  def: ~/dev/gis/writ_zeros.c:27

## G_xdr_get_double

```c
void G_xdr_get_double(double *, const void *)
```

$GISBASE/include/grass/defs/gis.h:941  def: ~/dev/gis/xdr.c:87

## G_xdr_get_float

```c
void G_xdr_get_float(float *, const void *)
```

$GISBASE/include/grass/defs/gis.h:939  def: ~/dev/gis/xdr.c:77

## G_xdr_get_int

```c
void G_xdr_get_int(int *, const void *)
```

$GISBASE/include/grass/defs/gis.h:937  def: ~/dev/gis/xdr.c:67

## G_xdr_put_double

```c
void G_xdr_put_double(void *, const double *)
```

$GISBASE/include/grass/defs/gis.h:942  def: ~/dev/gis/xdr.c:92

## G_xdr_put_float

```c
void G_xdr_put_float(void *, const float *)
```

$GISBASE/include/grass/defs/gis.h:940  def: ~/dev/gis/xdr.c:82

## G_xdr_put_int

```c
void G_xdr_put_int(void *, const int *)
```

$GISBASE/include/grass/defs/gis.h:938  def: ~/dev/gis/xdr.c:72

## G_zero

```c
void G_zero(void *, int)
```

$GISBASE/include/grass/defs/gis.h:945  def: ~/dev/gis/zero.c:21

## G_zlib_compress

```c
int G_zlib_compress(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:256  def: ~/dev/gis/cmprzlib.c:95

## G_zlib_expand

```c
int G_zlib_expand(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:258  def: ~/dev/gis/cmprzlib.c:179

## G_zone

```c
int G_zone(void)
```

$GISBASE/include/grass/defs/gis.h:948  def: ~/dev/gis/zone.c:23

## G_zstd_compress

```c
int G_zstd_compress(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:275  def: ~/dev/gis/cmprzstd.c:100

## G_zstd_expand

```c
int G_zstd_expand(unsigned char *src, int src_sz, unsigned char *dst, int dst_sz)
```

$GISBASE/include/grass/defs/gis.h:277  def: ~/dev/gis/cmprzstd.c:190

