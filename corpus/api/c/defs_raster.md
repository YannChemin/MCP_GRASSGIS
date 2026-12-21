# lib/raster - `defs/raster.h`

393 documented prototypes. Header: `$GISBASE/include/grass/defs/raster.h`.

## Rast__allocate_null_bits

```c
unsigned char *Rast__allocate_null_bits(int)
```

$GISBASE/include/grass/defs/raster.h:21  def: ~/dev/raster/alloc_cell.c:131

## Rast__check_for_auto_masking

```c
int Rast__check_for_auto_masking(void)
```

$GISBASE/include/grass/defs/raster.h:37  def: ~/dev/raster/auto_mask.c:32

## Rast__check_format

```c
int Rast__check_format(int)
```

$GISBASE/include/grass/defs/raster.h:269  def: ~/dev/raster/format.c:64

## Rast__check_fp_type

```c
RASTER_MAP_TYPE Rast__check_fp_type(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:458  def: ~/dev/raster/open.c:938

## Rast__check_init

```c
void Rast__check_init(void)
```

$GISBASE/include/grass/defs/raster.h:381  def: ~/dev/raster/init.c:50

## Rast__check_null_bit

```c
int Rast__check_null_bit(const unsigned char *, int, int)
```

$GISBASE/include/grass/defs/raster.h:440  def: ~/dev/raster/null_val.c:333

## Rast__close_null

```c
void Rast__close_null(int)
```

$GISBASE/include/grass/defs/raster.h:105  def: ~/dev/raster/close.c:534

## Rast__color_free_fp_lookup

```c
void Rast__color_free_fp_lookup(struct _Color_Info_ *)
```

$GISBASE/include/grass/defs/raster.h:133  def: ~/dev/raster/color_free.c:77

## Rast__color_free_lookup

```c
void Rast__color_free_lookup(struct _Color_Info_ *)
```

$GISBASE/include/grass/defs/raster.h:132  def: ~/dev/raster/color_free.c:59

## Rast__color_free_rules

```c
void Rast__color_free_rules(struct _Color_Info_ *)
```

$GISBASE/include/grass/defs/raster.h:131  def: ~/dev/raster/color_free.c:41

## Rast__color_reset

```c
void Rast__color_reset(struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:134  def: ~/dev/raster/color_free.c:96

## Rast__convert_01_flags

```c
void Rast__convert_01_flags(const char *, unsigned char *, int)
```

$GISBASE/include/grass/defs/raster.h:441  def: ~/dev/raster/null_val.c:418

## Rast__convert_flags_01

```c
void Rast__convert_flags_01(char *, const unsigned char *, int)
```

$GISBASE/include/grass/defs/raster.h:442  def: ~/dev/raster/null_val.c:455

## Rast__create_window_mapping

```c
void Rast__create_window_mapping(int)
```

$GISBASE/include/grass/defs/raster.h:607  def: ~/dev/raster/window_map.c:29

## Rast__error_handler

```c
void Rast__error_handler(void *)
```

$GISBASE/include/grass/defs/raster.h:384  def: ~/dev/raster/init.c:67

## Rast__init

```c
void Rast__init(void)
```

$GISBASE/include/grass/defs/raster.h:383  def: ~/dev/raster/init.c:59

## Rast__init_null_bits

```c
void Rast__init_null_bits(unsigned char *, int)
```

$GISBASE/include/grass/defs/raster.h:443  def: ~/dev/raster/null_val.c:488

## Rast__init_window

```c
void Rast__init_window(void)
```

$GISBASE/include/grass/defs/raster.h:580  def: ~/dev/raster/set_window.c:22

## Rast__insert_color_into_lookup

```c
int Rast__insert_color_into_lookup(CELL, int, int, int, struct _Color_Info_ *)
```

$GISBASE/include/grass/defs/raster.h:154  def: ~/dev/raster/color_insrt.c:18

## Rast__interpolate_color_rule

```c
void Rast__interpolate_color_rule(DCELL, unsigned char *, unsigned char *, unsigned char *, const struct _Color_Rule_ *)
```

$GISBASE/include/grass/defs/raster.h:175  def: ~/dev/raster/color_look.c:419

## Rast__lookup_colors

```c
void Rast__lookup_colors(const void *, unsigned char *, unsigned char *, unsigned char *, unsigned char *, int, struct Colors *, int, int, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:172  def: ~/dev/raster/color_look.c:192

## Rast__mask_info

```c
int Rast__mask_info(char *, char *)
```

$GISBASE/include/grass/defs/raster.h:405  def: ~/dev/raster/mask_info.c:181

## Rast__null_bitstream_size

```c
int Rast__null_bitstream_size(int)
```

$GISBASE/include/grass/defs/raster.h:22  def: ~/dev/raster/alloc_cell.c:144

## Rast__open_null_write

```c
int Rast__open_null_write(const char *)
```

$GISBASE/include/grass/defs/raster.h:463  def: ~/dev/raster/open.c:753

## Rast__open_old

```c
int Rast__open_old(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:447  def: ~/dev/raster/open.c:152

## Rast__organize_colors

```c
void Rast__organize_colors(struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:179  def: ~/dev/raster/color_org.c:12

## Rast__quant_export

```c
int Rast__quant_export(const char *, const char *, const struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:506  def: ~/dev/raster/quant_io.c:272

## Rast__quant_get_rule_for_d_raster_val

```c
struct Quant_table *Rast__quant_get_rule_for_d_raster_val(const struct Quant *, DCELL)
```

$GISBASE/include/grass/defs/raster.h:501  def: ~/dev/raster/quant.c:772

## Rast__quant_import

```c
int Rast__quant_import(const char *, const char *, struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:505  def: ~/dev/raster/quant_io.c:93

## Rast__quant_organize_fp_lookup

```c
int Rast__quant_organize_fp_lookup(struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:481  def: ~/dev/raster/quant.c:88

## Rast__read_colors

```c
int Rast__read_colors(const char *, const char *, const char *, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:199  def: ~/dev/raster/color_read.c:112

## Rast__read_history

```c
int Rast__read_history(struct History *, FILE *)
```

$GISBASE/include/grass/defs/raster.h:361  def: ~/dev/raster/history.c:57

## Rast__read_null_bits

```c
int Rast__read_null_bits(int, int, unsigned char *)
```

$GISBASE/include/grass/defs/raster.h:333  def: ~/dev/raster/get_row.c:927

## Rast__read_null_row_ptrs

```c
int Rast__read_null_row_ptrs(int, int)
```

$GISBASE/include/grass/defs/raster.h:271  def: ~/dev/raster/format.c:173

## Rast__read_row_ptrs

```c
int Rast__read_row_ptrs(int)
```

$GISBASE/include/grass/defs/raster.h:270  def: ~/dev/raster/format.c:158

## Rast__remove_fp_range

```c
void Rast__remove_fp_range(const char *)
```

$GISBASE/include/grass/defs/raster.h:518  def: ~/dev/raster/range.c:31

## Rast__row_update_range

```c
void Rast__row_update_range(const CELL *, int, struct Range *, int)
```

$GISBASE/include/grass/defs/raster.h:527  def: ~/dev/raster/range.c:605

## Rast__set_null_value

```c
void Rast__set_null_value(void *, int, int, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:420  def: ~/dev/raster/null_val.c:78

## Rast__unopen_all

```c
void Rast__unopen_all(void)
```

$GISBASE/include/grass/defs/raster.h:104  def: ~/dev/raster/close.c:153

## Rast__write_colors

```c
void Rast__write_colors(FILE *, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:258  def: ~/dev/raster/color_write.c:108

## Rast__write_history

```c
void Rast__write_history(struct History *, FILE *)
```

$GISBASE/include/grass/defs/raster.h:363  def: ~/dev/raster/history.c:126

## Rast__write_null_bits

```c
void Rast__write_null_bits(int, const unsigned char *)
```

$GISBASE/include/grass/defs/raster.h:473  def: ~/dev/raster/put_row.c:566

## Rast__write_null_row_ptrs

```c
int Rast__write_null_row_ptrs(int, int)
```

$GISBASE/include/grass/defs/raster.h:273  def: ~/dev/raster/format.c:229

## Rast__write_row_ptrs

```c
int Rast__write_row_ptrs(int)
```

$GISBASE/include/grass/defs/raster.h:272  def: ~/dev/raster/format.c:221

## Rast_abs_log_colors

```c
void Rast_abs_log_colors(struct Colors *, struct Colors *, int)
```

$GISBASE/include/grass/defs/raster.h:266  def: ~/dev/raster/color_xform.c:247

## Rast_add_c_color_rule

```c
void Rast_add_c_color_rule(const CELL *, int, int, int, const CELL *, int, int, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:211  def: ~/dev/raster/color_rule.c:74

## Rast_add_color_rule

```c
void Rast_add_color_rule(const void *, int, int, int, const void *, int, int, int, struct Colors *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:213  def: ~/dev/raster/color_rule.c:102

## Rast_add_d_color_rule

```c
void Rast_add_d_color_rule(const DCELL *, int, int, int, const DCELL *, int, int, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:207  def: ~/dev/raster/color_rule.c:36

## Rast_add_f_color_rule

```c
void Rast_add_f_color_rule(const FCELL *, int, int, int, const FCELL *, int, int, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:209  def: ~/dev/raster/color_rule.c:55

## Rast_add_histogram

```c
int Rast_add_histogram(CELL, long, struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:355  def: ~/dev/raster/histogram.c:344

## Rast_add_modular_c_color_rule

```c
int Rast_add_modular_c_color_rule(const CELL *, int, int, int, const CELL *, int, int, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:219  def: ~/dev/raster/color_rule.c:182

## Rast_add_modular_color_rule

```c
int Rast_add_modular_color_rule(const void *, int, int, int, const void *, int, int, int, struct Colors *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:221  def: ~/dev/raster/color_rule.c:216

## Rast_add_modular_d_color_rule

```c
int Rast_add_modular_d_color_rule(const DCELL *, int, int, int, const DCELL *, int, int, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:215  def: ~/dev/raster/color_rule.c:122

## Rast_add_modular_f_color_rule

```c
int Rast_add_modular_f_color_rule(const FCELL *, int, int, int, const FCELL *, int, int, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:217  def: ~/dev/raster/color_rule.c:152

## Rast_align_window

```c
void Rast_align_window(struct Cell_head *, const struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:12  def: ~/dev/raster/align_window.c:38

## Rast_allocate_buf

```c
void *Rast_allocate_buf(RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:16  def: ~/dev/raster/alloc_cell.c:51

## Rast_allocate_c_buf

```c
CELL *Rast_allocate_c_buf(void)
```

$GISBASE/include/grass/defs/raster.h:17  def: ~/dev/raster/alloc_cell.c:78

## Rast_allocate_c_input_buf

```c
CELL *Rast_allocate_c_input_buf(void)
```

$GISBASE/include/grass/defs/raster.h:25  def: ~/dev/raster/alloc_cell.c:158

## Rast_allocate_c_output_buf

```c
CELL *Rast_allocate_c_output_buf(void)
```

$GISBASE/include/grass/defs/raster.h:31  def: ~/dev/raster/alloc_cell.c:183

## Rast_allocate_d_buf

```c
DCELL *Rast_allocate_d_buf(void)
```

$GISBASE/include/grass/defs/raster.h:19  def: ~/dev/raster/alloc_cell.c:104

## Rast_allocate_d_input_buf

```c
DCELL *Rast_allocate_d_input_buf(void)
```

$GISBASE/include/grass/defs/raster.h:27  def: ~/dev/raster/alloc_cell.c:168

## Rast_allocate_d_output_buf

```c
DCELL *Rast_allocate_d_output_buf(void)
```

$GISBASE/include/grass/defs/raster.h:33  def: ~/dev/raster/alloc_cell.c:193

## Rast_allocate_f_buf

```c
FCELL *Rast_allocate_f_buf(void)
```

$GISBASE/include/grass/defs/raster.h:18  def: ~/dev/raster/alloc_cell.c:91

## Rast_allocate_f_input_buf

```c
FCELL *Rast_allocate_f_input_buf(void)
```

$GISBASE/include/grass/defs/raster.h:26  def: ~/dev/raster/alloc_cell.c:163

## Rast_allocate_f_output_buf

```c
FCELL *Rast_allocate_f_output_buf(void)
```

$GISBASE/include/grass/defs/raster.h:32  def: ~/dev/raster/alloc_cell.c:188

## Rast_allocate_input_buf

```c
void *Rast_allocate_input_buf(RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:24  def: ~/dev/raster/alloc_cell.c:153

## Rast_allocate_null_buf

```c
char *Rast_allocate_null_buf(void)
```

$GISBASE/include/grass/defs/raster.h:20  def: ~/dev/raster/alloc_cell.c:117

## Rast_allocate_null_input_buf

```c
char *Rast_allocate_null_input_buf(void)
```

$GISBASE/include/grass/defs/raster.h:28  def: ~/dev/raster/alloc_cell.c:173

## Rast_allocate_null_output_buf

```c
char *Rast_allocate_null_output_buf(void)
```

$GISBASE/include/grass/defs/raster.h:34  def: ~/dev/raster/alloc_cell.c:198

## Rast_allocate_output_buf

```c
void *Rast_allocate_output_buf(RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:30  def: ~/dev/raster/alloc_cell.c:178

## Rast_append_format_history

```c
void Rast_append_format_history(struct History *, const char *, ...) __attribute__((format(printf, 2, 3)))
```

$GISBASE/include/grass/defs/raster.h:368  def: ~/dev/raster/history.c:43

## Rast_append_history

```c
void Rast_append_history(struct History *, const char *)
```

$GISBASE/include/grass/defs/raster.h:367  def: ~/dev/raster/history.c:27

## Rast_cell_size

```c
size_t Rast_cell_size(RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:15  def: ~/dev/raster/alloc_cell.c:35

## Rast_cell_stats_histo_eq

```c
int Rast_cell_stats_histo_eq(struct Cell_stats *, CELL, CELL, CELL, CELL, int, void (*)(CELL, CELL, CELL))
```

$GISBASE/include/grass/defs/raster.h:98  def: ~/dev/raster/cellstats_eq.c:4

## Rast_clear_history

```c
void Rast_clear_history(struct History *)
```

$GISBASE/include/grass/defs/raster.h:374  def: ~/dev/raster/history.c:305

## Rast_close

```c
void Rast_close(int)
```

$GISBASE/include/grass/defs/raster.h:102  def: ~/dev/raster/close.c:96

## Rast_close_gdal_link

```c
void Rast_close_gdal_link(struct GDAL_link *)
```

$GISBASE/include/grass/defs/raster.h:317  def: ~/dev/raster/gdal.c:378

## Rast_close_gdal_write_link

```c
int Rast_close_gdal_write_link(struct GDAL_link *)
```

$GISBASE/include/grass/defs/raster.h:318  def: ~/dev/raster/gdal.c:393

## Rast_close_vrt

```c
void Rast_close_vrt(struct R_vrt *)
```

$GISBASE/include/grass/defs/raster.h:588  def: ~/dev/raster/vrt.c:148

## Rast_col_to_easting

```c
double Rast_col_to_easting(double, const struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:604  def: ~/dev/raster/window.c:262

## Rast_colors_count

```c
int Rast_colors_count(const struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:225  def: ~/dev/raster/color_rule_get.c:22

## Rast_command_history

```c
int Rast_command_history(struct History *)
```

$GISBASE/include/grass/defs/raster.h:366  def: ~/dev/raster/history.c:272

## Rast_construct_default_range

```c
void Rast_construct_default_range(struct Range *)
```

$GISBASE/include/grass/defs/raster.h:519  def: ~/dev/raster/range.c:43

## Rast_copy_cats

```c
void Rast_copy_cats(struct Categories *, const struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:81  def: ~/dev/raster/cats.c:1245

## Rast_create_gdal_link

```c
struct GDAL_link *Rast_create_gdal_link(const char *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:316  def: ~/dev/raster/gdal.c:225

## Rast_disable_omp_on_mask

```c
int Rast_disable_omp_on_mask(int)
```

$GISBASE/include/grass/defs/raster.h:407  def: ~/dev/raster/mask_info.c:220

## Rast_easting_to_col

```c
double Rast_easting_to_col(double, const struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:602  def: ~/dev/raster/window.c:219

## Rast_extend_histogram

```c
void Rast_extend_histogram(CELL, long, struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:357  def: ~/dev/raster/histogram.c:392

## Rast_find_cell_stat

```c
int Rast_find_cell_stat(CELL, long *, const struct Cell_stats *)
```

$GISBASE/include/grass/defs/raster.h:88  def: ~/dev/raster/cell_stats.c:186

## Rast_format_history

```c
void Rast_format_history(struct History *, int, const char *, ...) __attribute__((format(printf, 3, 4)))
```

$GISBASE/include/grass/defs/raster.h:372  def: ~/dev/raster/history.c:198

## Rast_fpreclass_add_rule

```c
void Rast_fpreclass_add_rule(struct FPReclass *, DCELL, DCELL, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:292  def: ~/dev/raster/fpreclass.c:451

## Rast_fpreclass_clear

```c
void Rast_fpreclass_clear(struct FPReclass *)
```

$GISBASE/include/grass/defs/raster.h:276  def: ~/dev/raster/fpreclass.c:257

## Rast_fpreclass_get_cell_value

```c
DCELL Rast_fpreclass_get_cell_value(const struct FPReclass *, DCELL)
```

$GISBASE/include/grass/defs/raster.h:294  def: ~/dev/raster/fpreclass.c:547

## Rast_fpreclass_get_ith_rule

```c
void Rast_fpreclass_get_ith_rule(const struct FPReclass *, int, DCELL *, DCELL *, DCELL *, DCELL *)
```

$GISBASE/include/grass/defs/raster.h:284  def: ~/dev/raster/fpreclass.c:371

## Rast_fpreclass_get_limits

```c
int Rast_fpreclass_get_limits(const struct FPReclass *, DCELL *, DCELL *, DCELL *, DCELL *)
```

$GISBASE/include/grass/defs/raster.h:281  def: ~/dev/raster/fpreclass.c:332

## Rast_fpreclass_get_neg_infinite_rule

```c
int Rast_fpreclass_get_neg_infinite_rule(const struct FPReclass *, DCELL *, DCELL *)
```

$GISBASE/include/grass/defs/raster.h:287  def: ~/dev/raster/fpreclass.c:412

## Rast_fpreclass_get_pos_infinite_rule

```c
int Rast_fpreclass_get_pos_infinite_rule(const struct FPReclass *, DCELL *, DCELL *)
```

$GISBASE/include/grass/defs/raster.h:290  def: ~/dev/raster/fpreclass.c:437

## Rast_fpreclass_init

```c
void Rast_fpreclass_init(struct FPReclass *)
```

$GISBASE/include/grass/defs/raster.h:278  def: ~/dev/raster/fpreclass.c:279

## Rast_fpreclass_nof_rules

```c
int Rast_fpreclass_nof_rules(const struct FPReclass *)
```

$GISBASE/include/grass/defs/raster.h:283  def: ~/dev/raster/fpreclass.c:364

## Rast_fpreclass_perform_dd

```c
void Rast_fpreclass_perform_dd(const struct FPReclass *, const DCELL *, DCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:299  def: ~/dev/raster/fpreclass.c:605

## Rast_fpreclass_perform_df

```c
void Rast_fpreclass_perform_df(const struct FPReclass *, const DCELL *, FCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:297  def: ~/dev/raster/fpreclass.c:591

## Rast_fpreclass_perform_di

```c
void Rast_fpreclass_perform_di(const struct FPReclass *, const DCELL *, CELL *, int)
```

$GISBASE/include/grass/defs/raster.h:295  def: ~/dev/raster/fpreclass.c:577

## Rast_fpreclass_perform_fd

```c
void Rast_fpreclass_perform_fd(const struct FPReclass *, const FCELL *, DCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:305  def: ~/dev/raster/fpreclass.c:647

## Rast_fpreclass_perform_ff

```c
void Rast_fpreclass_perform_ff(const struct FPReclass *, const FCELL *, FCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:303  def: ~/dev/raster/fpreclass.c:633

## Rast_fpreclass_perform_fi

```c
void Rast_fpreclass_perform_fi(const struct FPReclass *, const FCELL *, CELL *, int)
```

$GISBASE/include/grass/defs/raster.h:301  def: ~/dev/raster/fpreclass.c:619

## Rast_fpreclass_perform_id

```c
void Rast_fpreclass_perform_id(const struct FPReclass *, const CELL *, DCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:311  def: ~/dev/raster/fpreclass.c:689

## Rast_fpreclass_perform_if

```c
void Rast_fpreclass_perform_if(const struct FPReclass *, const CELL *, FCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:309  def: ~/dev/raster/fpreclass.c:675

## Rast_fpreclass_perform_ii

```c
void Rast_fpreclass_perform_ii(const struct FPReclass *, const CELL *, CELL *, int)
```

$GISBASE/include/grass/defs/raster.h:307  def: ~/dev/raster/fpreclass.c:661

## Rast_fpreclass_reset

```c
void Rast_fpreclass_reset(struct FPReclass *)
```

$GISBASE/include/grass/defs/raster.h:277  def: ~/dev/raster/fpreclass.c:267

## Rast_fpreclass_reverse_rule_order

```c
void Rast_fpreclass_reverse_rule_order(struct FPReclass *)
```

$GISBASE/include/grass/defs/raster.h:293  def: ~/dev/raster/fpreclass.c:482

## Rast_fpreclass_set_domain

```c
void Rast_fpreclass_set_domain(struct FPReclass *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:279  def: ~/dev/raster/fpreclass.c:287

## Rast_fpreclass_set_neg_infinite_rule

```c
void Rast_fpreclass_set_neg_infinite_rule(struct FPReclass *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:286  def: ~/dev/raster/fpreclass.c:401

## Rast_fpreclass_set_pos_infinite_rule

```c
void Rast_fpreclass_set_pos_infinite_rule(struct FPReclass *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:289  def: ~/dev/raster/fpreclass.c:426

## Rast_fpreclass_set_range

```c
void Rast_fpreclass_set_range(struct FPReclass *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:280  def: ~/dev/raster/fpreclass.c:296

## Rast_free_cats

```c
void Rast_free_cats(struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:80  def: ~/dev/raster/cats.c:1210

## Rast_free_cell_stats

```c
void Rast_free_cell_stats(struct Cell_stats *)
```

$GISBASE/include/grass/defs/raster.h:92  def: ~/dev/raster/cell_stats.c:380

## Rast_free_colors

```c
void Rast_free_colors(struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:130  def: ~/dev/raster/color_free.c:28

## Rast_free_histogram

```c
void Rast_free_histogram(struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:351  def: ~/dev/raster/histogram.c:199

## Rast_free_history

```c
void Rast_free_history(struct History *)
```

$GISBASE/include/grass/defs/raster.h:375  def: ~/dev/raster/history.c:319

## Rast_free_reclass

```c
void Rast_free_reclass(struct Reclass *)
```

$GISBASE/include/grass/defs/raster.h:566  def: ~/dev/raster/reclass.c:198

## Rast_get_c_cat

```c
char *Rast_get_c_cat(CELL *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:46  def: ~/dev/raster/cats.c:319

## Rast_get_c_color

```c
int Rast_get_c_color(const CELL *, int *, int *, int *, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:139  def: ~/dev/raster/color_get.c:65

## Rast_get_c_color_range

```c
void Rast_get_c_color_range(CELL *, CELL *, const struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:194  def: ~/dev/raster/color_range.c:62

## Rast_get_c_row

```c
void Rast_get_c_row(int, CELL *, int)
```

$GISBASE/include/grass/defs/raster.h:329  def: ~/dev/raster/get_row.c:836

## Rast_get_c_row_nomask

```c
void Rast_get_c_row_nomask(int, CELL *, int)
```

$GISBASE/include/grass/defs/raster.h:325  def: ~/dev/raster/get_row.c:736

## Rast_get_c_value

```c
CELL Rast_get_c_value(const void *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:544  def: ~/dev/raster/raster.c:198

## Rast_get_cat

```c
char *Rast_get_cat(void *, struct Categories *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:49  def: ~/dev/raster/cats.c:392

## Rast_get_cats_title

```c
char *Rast_get_cats_title(const struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:45  def: ~/dev/raster/cats.c:295

## Rast_get_cell_format

```c
int Rast_get_cell_format(CELL)
```

$GISBASE/include/grass/defs/raster.h:452  def: ~/dev/raster/open.c:474

## Rast_get_cell_title

```c
char *Rast_get_cell_title(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:95  def: ~/dev/raster/cell_title.c:24

## Rast_get_cellhd

```c
void Rast_get_cellhd(const char *, const char *, struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:321  def: ~/dev/raster/get_cellhd.c:39

## Rast_get_color

```c
int Rast_get_color(const void *, int *, int *, int *, struct Colors *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:137  def: ~/dev/raster/color_get.c:36

## Rast_get_d_cat

```c
char *Rast_get_d_cat(DCELL *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:48  def: ~/dev/raster/cats.c:367

## Rast_get_d_color

```c
int Rast_get_d_color(const DCELL *, int *, int *, int *, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:141  def: ~/dev/raster/color_get.c:107

## Rast_get_d_color_range

```c
void Rast_get_d_color_range(DCELL *, DCELL *, const struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:195  def: ~/dev/raster/color_range.c:84

## Rast_get_d_row

```c
void Rast_get_d_row(int, DCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:331  def: ~/dev/raster/get_row.c:873

## Rast_get_d_row_nomask

```c
void Rast_get_d_row_nomask(int, DCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:327  def: ~/dev/raster/get_row.c:768

## Rast_get_d_value

```c
DCELL Rast_get_d_value(const void *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:546  def: ~/dev/raster/raster.c:266

## Rast_get_default_color

```c
void Rast_get_default_color(int *, int *, int *, const struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:143  def: ~/dev/raster/color_get.c:152

## Rast_get_f_cat

```c
char *Rast_get_f_cat(FCELL *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:47  def: ~/dev/raster/cats.c:343

## Rast_get_f_color

```c
int Rast_get_f_color(const FCELL *, int *, int *, int *, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:140  def: ~/dev/raster/color_get.c:86

## Rast_get_f_row

```c
void Rast_get_f_row(int, FCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:330  def: ~/dev/raster/get_row.c:856

## Rast_get_f_row_nomask

```c
void Rast_get_f_row_nomask(int, FCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:326  def: ~/dev/raster/get_row.c:752

## Rast_get_f_value

```c
FCELL Rast_get_f_value(const void *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:545  def: ~/dev/raster/raster.c:232

## Rast_get_fp_color_rule

```c
int Rast_get_fp_color_rule(DCELL *, unsigned char *, unsigned char *, unsigned char *, DCELL *, unsigned char *, unsigned char *, unsigned char *, const struct Colors *, int)
```

$GISBASE/include/grass/defs/raster.h:226  def: ~/dev/raster/color_rule_get.c:64

## Rast_get_fp_range_min_max

```c
void Rast_get_fp_range_min_max(const struct FPRange *, DCELL *, DCELL *)
```

$GISBASE/include/grass/defs/raster.h:533  def: ~/dev/raster/range.c:783

## Rast_get_gdal_link

```c
struct GDAL_link *Rast_get_gdal_link(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:315  def: ~/dev/raster/gdal.c:51

## Rast_get_histogram_cat

```c
CELL Rast_get_histogram_cat(int, const struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:349  def: ~/dev/raster/histogram.c:168

## Rast_get_histogram_count

```c
long Rast_get_histogram_count(int, const struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:350  def: ~/dev/raster/histogram.c:184

## Rast_get_histogram_num

```c
int Rast_get_histogram_num(const struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:348  def: ~/dev/raster/histogram.c:155

## Rast_get_history

```c
const char *Rast_get_history(struct History *, int)
```

$GISBASE/include/grass/defs/raster.h:370  def: ~/dev/raster/history.c:176

## Rast_get_input_window

```c
void Rast_get_input_window(struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:593  def: ~/dev/raster/window.c:41

## Rast_get_ith_c_cat

```c
char *Rast_get_ith_c_cat(const struct Categories *, int, void *, void *)
```

$GISBASE/include/grass/defs/raster.h:73  def: ~/dev/raster/cats.c:1081

## Rast_get_ith_cat

```c
char *Rast_get_ith_cat(const struct Categories *, int, void *, void *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:74  def: ~/dev/raster/cats.c:1109

## Rast_get_ith_d_cat

```c
char *Rast_get_ith_d_cat(const struct Categories *, int, DCELL *, DCELL *)
```

$GISBASE/include/grass/defs/raster.h:71  def: ~/dev/raster/cats.c:1026

## Rast_get_ith_f_cat

```c
char *Rast_get_ith_f_cat(const struct Categories *, int, void *, void *)
```

$GISBASE/include/grass/defs/raster.h:72  def: ~/dev/raster/cats.c:1054

## Rast_get_map_type

```c
RASTER_MAP_TYPE Rast_get_map_type(int)
```

$GISBASE/include/grass/defs/raster.h:459  def: ~/dev/raster/open.c:922

## Rast_get_max_c_cat

```c
CELL Rast_get_max_c_cat(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:44  def: ~/dev/raster/cats.c:169

## Rast_get_next_marked_c_cat

```c
char *Rast_get_next_marked_c_cat(struct Categories *, CELL *, CELL *, long *)
```

$GISBASE/include/grass/defs/raster.h:57  def: ~/dev/raster/cats.c:637

## Rast_get_next_marked_cat

```c
char *Rast_get_next_marked_cat(struct Categories *, void *, void *, long *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:59  def: ~/dev/raster/cats.c:670

## Rast_get_next_marked_d_cat

```c
char *Rast_get_next_marked_d_cat(struct Categories *, DCELL *, DCELL *, long *)
```

$GISBASE/include/grass/defs/raster.h:56  def: ~/dev/raster/cats.c:597

## Rast_get_next_marked_f_cat

```c
char *Rast_get_next_marked_f_cat(struct Categories *, FCELL *, FCELL *, long *)
```

$GISBASE/include/grass/defs/raster.h:58  def: ~/dev/raster/cats.c:653

## Rast_get_null_value_color

```c
void Rast_get_null_value_color(int *, int *, int *, const struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:142  def: ~/dev/raster/color_get.c:124

## Rast_get_null_value_row

```c
void Rast_get_null_value_row(int, char *, int)
```

$GISBASE/include/grass/defs/raster.h:332  def: ~/dev/raster/get_row.c:1132

## Rast_get_output_window

```c
void Rast_get_output_window(struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:594  def: ~/dev/raster/window.c:53

## Rast_get_range_min_max

```c
void Rast_get_range_min_max(const struct Range *, CELL *, CELL *)
```

$GISBASE/include/grass/defs/raster.h:531  def: ~/dev/raster/range.c:733

## Rast_get_reclass

```c
int Rast_get_reclass(const char *, const char *, struct Reclass *)
```

$GISBASE/include/grass/defs/raster.h:565  def: ~/dev/raster/reclass.c:139

## Rast_get_row

```c
void Rast_get_row(int, void *, int, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:328  def: ~/dev/raster/get_row.c:812

## Rast_get_row_colors

```c
void Rast_get_row_colors(int, int, struct Colors *, unsigned char *, unsigned char *, unsigned char *, unsigned char *)
```

$GISBASE/include/grass/defs/raster.h:336  def: ~/dev/raster/get_row_colr.c:36

## Rast_get_row_nomask

```c
void Rast_get_row_nomask(int, void *, int, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:324  def: ~/dev/raster/get_row.c:720

## Rast_get_sample

```c
DCELL Rast_get_sample(int, const struct Cell_head *, struct Categories *, double, double, int, INTERP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:576  def: ~/dev/raster/sample.c:47

## Rast_get_sample_bilinear

```c
DCELL Rast_get_sample_bilinear(int, const struct Cell_head *, struct Categories *, double, double, int)
```

$GISBASE/include/grass/defs/raster.h:572  def: ~/dev/raster/sample.c:142

## Rast_get_sample_cubic

```c
DCELL Rast_get_sample_cubic(int, const struct Cell_head *, struct Categories *, double, double, int)
```

$GISBASE/include/grass/defs/raster.h:574  def: ~/dev/raster/sample.c:230

## Rast_get_sample_nearest

```c
DCELL Rast_get_sample_nearest(int, const struct Cell_head *, struct Categories *, double, double, int)
```

$GISBASE/include/grass/defs/raster.h:570  def: ~/dev/raster/sample.c:87

## Rast_get_semantic_label_or_name

```c
char *Rast_get_semantic_label_or_name(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:552  def: ~/dev/raster/raster_metadata.c:110

## Rast_get_stats_for_null_value

```c
void Rast_get_stats_for_null_value(long *, const struct Cell_stats *)
```

$GISBASE/include/grass/defs/raster.h:91  def: ~/dev/raster/cell_stats.c:367

## Rast_get_vrt

```c
struct R_vrt *Rast_get_vrt(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:587  def: ~/dev/raster/vrt.c:45

## Rast_get_vrt_row

```c
int Rast_get_vrt_row(int, void *, int, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:589  def: ~/dev/raster/vrt.c:169

## Rast_get_window

```c
void Rast_get_window(struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:592  def: ~/dev/raster/window.c:23

## Rast_histogram_eq

```c
void Rast_histogram_eq(const struct Histogram *, unsigned char **, CELL *, CELL *)
```

$GISBASE/include/grass/defs/raster.h:339  def: ~/dev/raster/histo_eq.c:14

## Rast_histogram_eq_colors

```c
void Rast_histogram_eq_colors(struct Colors *, struct Colors *, struct Cell_stats *)
```

$GISBASE/include/grass/defs/raster.h:261  def: ~/dev/raster/color_xform.c:28

## Rast_histogram_eq_fp_colors

```c
void Rast_histogram_eq_fp_colors(struct Colors *, struct Colors *, struct FP_stats *)
```

$GISBASE/include/grass/defs/raster.h:263  def: ~/dev/raster/color_xform.c:105

## Rast_history_length

```c
int Rast_history_length(struct History *)
```

$GISBASE/include/grass/defs/raster.h:376  def: ~/dev/raster/history.c:332

## Rast_history_line

```c
const char *Rast_history_line(struct History *, int)
```

$GISBASE/include/grass/defs/raster.h:377  def: ~/dev/raster/history.c:337

## Rast_init

```c
void Rast_init(void)
```

$GISBASE/include/grass/defs/raster.h:380  def: ~/dev/raster/init.c:40

## Rast_init_all

```c
void Rast_init_all(void)
```

$GISBASE/include/grass/defs/raster.h:382  def: ~/dev/raster/init.c:139

## Rast_init_cats

```c
void Rast_init_cats(const char *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:76  def: ~/dev/raster/cats.c:1142

## Rast_init_cell_stats

```c
void Rast_init_cell_stats(struct Cell_stats *)
```

$GISBASE/include/grass/defs/raster.h:86  def: ~/dev/raster/cell_stats.c:37

## Rast_init_colors

```c
void Rast_init_colors(struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:151  def: ~/dev/raster/color_init.c:23

## Rast_init_fp_range

```c
void Rast_init_fp_range(struct FPRange *)
```

$GISBASE/include/grass/defs/raster.h:532  def: ~/dev/raster/range.c:761

## Rast_init_gdal

```c
void Rast_init_gdal(void)
```

$GISBASE/include/grass/defs/raster.h:314  def: ~/dev/raster/gdal.c:31

## Rast_init_histogram

```c
void Rast_init_histogram(struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:343  def: ~/dev/raster/histogram.c:21

## Rast_init_range

```c
void Rast_init_range(struct Range *)
```

$GISBASE/include/grass/defs/raster.h:530  def: ~/dev/raster/range.c:709

## Rast_input_window_cols

```c
int Rast_input_window_cols(void)
```

$GISBASE/include/grass/defs/raster.h:598  def: ~/dev/raster/window.c:153

## Rast_input_window_rows

```c
int Rast_input_window_rows(void)
```

$GISBASE/include/grass/defs/raster.h:597  def: ~/dev/raster/window.c:139

## Rast_insert_c_null_values

```c
void Rast_insert_c_null_values(CELL *, char *, int)
```

$GISBASE/include/grass/defs/raster.h:437  def: ~/dev/raster/null_val.c:290

## Rast_insert_d_null_values

```c
void Rast_insert_d_null_values(DCELL *, char *, int)
```

$GISBASE/include/grass/defs/raster.h:439  def: ~/dev/raster/null_val.c:317

## Rast_insert_f_null_values

```c
void Rast_insert_f_null_values(FCELL *, char *, int)
```

$GISBASE/include/grass/defs/raster.h:438  def: ~/dev/raster/null_val.c:302

## Rast_insert_null_values

```c
void Rast_insert_null_values(void *, char *, int, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:436  def: ~/dev/raster/null_val.c:274

## Rast_interp_bicubic

```c
DCELL Rast_interp_bicubic(double, double, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:390  def: ~/dev/raster/interp.c:42

## Rast_interp_bicubic_bspline

```c
DCELL Rast_interp_bicubic_bspline(double, double, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:395  def: ~/dev/raster/interp.c:154

## Rast_interp_bilinear

```c
DCELL Rast_interp_bilinear(double, double, DCELL, DCELL, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:388  def: ~/dev/raster/interp.c:24

## Rast_interp_cubic

```c
DCELL Rast_interp_cubic(double, DCELL, DCELL, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:389  def: ~/dev/raster/interp.c:33

## Rast_interp_cubic_bspline

```c
DCELL Rast_interp_cubic_bspline(double, DCELL, DCELL, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:394  def: ~/dev/raster/interp.c:144

## Rast_interp_lanczos

```c
DCELL Rast_interp_lanczos(double, double, DCELL *)
```

$GISBASE/include/grass/defs/raster.h:393  def: ~/dev/raster/interp.c:55

## Rast_interp_linear

```c
DCELL Rast_interp_linear(double, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:387  def: ~/dev/raster/interp.c:19

## Rast_invert_colors

```c
void Rast_invert_colors(struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:157  def: ~/dev/raster/color_invrt.c:15

## Rast_is_c_null_value

```c
int Rast_is_c_null_value(const CELL *)
```

$GISBASE/include/grass/defs/raster.h:428  def: ~/dev/raster/null_val.c:204

## Rast_is_d_null_value

```c
int Rast_is_d_null_value(const DCELL *)
```

$GISBASE/include/grass/defs/raster.h:434  def: ~/dev/raster/null_val.c:256

## Rast_is_f_null_value

```c
int Rast_is_f_null_value(const FCELL *)
```

$GISBASE/include/grass/defs/raster.h:431  def: ~/dev/raster/null_val.c:237

## Rast_is_null_value

```c
int Rast_is_null_value(const void *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:425  def: ~/dev/raster/null_val.c:174

## Rast_is_reclass

```c
int Rast_is_reclass(const char *, const char *, char[GNAME_MAX], char[GMAPSET_MAX])
```

$GISBASE/include/grass/defs/raster.h:562  def: ~/dev/raster/reclass.c:42

## Rast_is_reclassed_to

```c
int Rast_is_reclassed_to(const char *, const char *, int *, char ***)
```

$GISBASE/include/grass/defs/raster.h:564  def: ~/dev/raster/reclass.c:78

## Rast_legal_semantic_label

```c
bool Rast_legal_semantic_label(const char *)
```

$GISBASE/include/grass/defs/raster.h:556  def: ~/dev/raster/raster_metadata.c:153

## Rast_load_colors

```c
int Rast_load_colors(struct Colors *, const char *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:241  def: ~/dev/raster/color_rules.c:290

## Rast_load_fp_colors

```c
int Rast_load_fp_colors(struct Colors *, const char *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:242  def: ~/dev/raster/color_rules.c:307

## Rast_log_colors

```c
void Rast_log_colors(struct Colors *, struct Colors *, int)
```

$GISBASE/include/grass/defs/raster.h:265  def: ~/dev/raster/color_xform.c:178

## Rast_lookup_c_colors

```c
void Rast_lookup_c_colors(const CELL *, unsigned char *, unsigned char *, unsigned char *, unsigned char *, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:160  def: ~/dev/raster/color_look.c:42

## Rast_lookup_colors

```c
void Rast_lookup_colors(const void *, unsigned char *, unsigned char *, unsigned char *, unsigned char *, int, struct Colors *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:163  def: ~/dev/raster/color_look.c:76

## Rast_lookup_d_colors

```c
void Rast_lookup_d_colors(const DCELL *, unsigned char *, unsigned char *, unsigned char *, unsigned char *, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:169  def: ~/dev/raster/color_look.c:143

## Rast_lookup_f_colors

```c
void Rast_lookup_f_colors(const FCELL *, unsigned char *, unsigned char *, unsigned char *, unsigned char *, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:166  def: ~/dev/raster/color_look.c:109

## Rast_make_aspect_colors

```c
void Rast_make_aspect_colors(struct Colors *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:110  def: ~/dev/raster/color_compat.c:297

## Rast_make_aspect_fp_colors

```c
void Rast_make_aspect_fp_colors(struct Colors *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:111  def: ~/dev/raster/color_compat.c:311

## Rast_make_bgyr_colors

```c
void Rast_make_bgyr_colors(struct Colors *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:114  def: ~/dev/raster/color_compat.c:241

## Rast_make_bgyr_fp_colors

```c
void Rast_make_bgyr_fp_colors(struct Colors *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:115  def: ~/dev/raster/color_compat.c:255

## Rast_make_byg_colors

```c
void Rast_make_byg_colors(struct Colors *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:116  def: ~/dev/raster/color_compat.c:269

## Rast_make_byg_fp_colors

```c
void Rast_make_byg_fp_colors(struct Colors *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:117  def: ~/dev/raster/color_compat.c:283

## Rast_make_byr_colors

```c
void Rast_make_byr_colors(struct Colors *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:112  def: ~/dev/raster/color_compat.c:213

## Rast_make_byr_fp_colors

```c
void Rast_make_byr_fp_colors(struct Colors *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:113  def: ~/dev/raster/color_compat.c:227

## Rast_make_colors

```c
void Rast_make_colors(struct Colors *, const char *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:243  def: ~/dev/raster/color_rules.c:332

## Rast_make_fp_colors

```c
void Rast_make_fp_colors(struct Colors *, const char *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:244  def: ~/dev/raster/color_rules.c:346

## Rast_make_grey_scale_colors

```c
void Rast_make_grey_scale_colors(struct Colors *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:118  def: ~/dev/raster/color_compat.c:184

## Rast_make_grey_scale_fp_colors

```c
void Rast_make_grey_scale_fp_colors(struct Colors *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:119  def: ~/dev/raster/color_compat.c:199

## Rast_make_gyr_colors

```c
void Rast_make_gyr_colors(struct Colors *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:120  def: ~/dev/raster/color_compat.c:155

## Rast_make_gyr_fp_colors

```c
void Rast_make_gyr_fp_colors(struct Colors *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:121  def: ~/dev/raster/color_compat.c:169

## Rast_make_histogram_cs

```c
void Rast_make_histogram_cs(struct Cell_stats *, struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:347  def: ~/dev/raster/histogram.c:132

## Rast_make_histogram_eq_colors

```c
void Rast_make_histogram_eq_colors(struct Colors *, struct Cell_stats *)
```

$GISBASE/include/grass/defs/raster.h:146  def: ~/dev/raster/color_hist.c:31

## Rast_make_histogram_log_colors

```c
void Rast_make_histogram_log_colors(struct Colors *, struct Cell_stats *, int, int)
```

$GISBASE/include/grass/defs/raster.h:147  def: ~/dev/raster/color_hist.c:100

## Rast_make_rainbow_colors

```c
void Rast_make_rainbow_colors(struct Colors *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:122  def: ~/dev/raster/color_compat.c:123

## Rast_make_rainbow_fp_colors

```c
void Rast_make_rainbow_fp_colors(struct Colors *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:123  def: ~/dev/raster/color_compat.c:141

## Rast_make_ramp_colors

```c
void Rast_make_ramp_colors(struct Colors *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:124  def: ~/dev/raster/color_compat.c:89

## Rast_make_ramp_fp_colors

```c
void Rast_make_ramp_fp_colors(struct Colors *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:125  def: ~/dev/raster/color_compat.c:105

## Rast_make_random_colors

```c
void Rast_make_random_colors(struct Colors *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:189  def: ~/dev/raster/color_rand.c:23

## Rast_make_ryg_colors

```c
void Rast_make_ryg_colors(struct Colors *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:108  def: ~/dev/raster/color_compat.c:59

## Rast_make_ryg_fp_colors

```c
void Rast_make_ryg_fp_colors(struct Colors *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:109  def: ~/dev/raster/color_compat.c:73

## Rast_make_wave_colors

```c
void Rast_make_wave_colors(struct Colors *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:126  def: ~/dev/raster/color_compat.c:28

## Rast_make_wave_fp_colors

```c
void Rast_make_wave_fp_colors(struct Colors *, DCELL, DCELL)
```

$GISBASE/include/grass/defs/raster.h:127  def: ~/dev/raster/color_compat.c:45

## Rast_map_is_fp

```c
int Rast_map_is_fp(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:456  def: ~/dev/raster/open.c:851

## Rast_map_to_img_str

```c
int Rast_map_to_img_str(char *, int, unsigned char *)
```

$GISBASE/include/grass/defs/raster.h:559  def: ~/dev/raster/rast_to_img_string.c:55

## Rast_map_type

```c
RASTER_MAP_TYPE Rast_map_type(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:457  def: ~/dev/raster/open.c:884

## Rast_mark_c_cats

```c
void Rast_mark_c_cats(const CELL *, int, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:51  def: ~/dev/raster/cats.c:490

## Rast_mark_cats

```c
int Rast_mark_cats(const void *, int, struct Categories *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:54  def: ~/dev/raster/cats.c:555

## Rast_mark_colors_as_fp

```c
void Rast_mark_colors_as_fp(struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:201  def: ~/dev/raster/color_read.c:390

## Rast_mark_d_cats

```c
void Rast_mark_d_cats(const DCELL *, int, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:53  def: ~/dev/raster/cats.c:531

## Rast_mark_f_cats

```c
void Rast_mark_f_cats(const FCELL *, int, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:52  def: ~/dev/raster/cats.c:510

## Rast_mask_info

```c
char *Rast_mask_info(void)
```

$GISBASE/include/grass/defs/raster.h:401  def: ~/dev/raster/mask_info.c:37

## Rast_mask_is_present

```c
bool Rast_mask_is_present(void)
```

$GISBASE/include/grass/defs/raster.h:406  def: ~/dev/raster/mask_info.c:202

## Rast_mask_name

```c
char *Rast_mask_name(void)
```

$GISBASE/include/grass/defs/raster.h:402  def: ~/dev/raster/mask_info.c:77

## Rast_mask_status

```c
bool Rast_mask_status(char *, char *, bool *, char[GNAME_MAX], char[GMAPSET_MAX])
```

$GISBASE/include/grass/defs/raster.h:403  def: ~/dev/raster/mask_info.c:140

## Rast_maskfd

```c
int Rast_maskfd(void)
```

$GISBASE/include/grass/defs/raster.h:410  def: ~/dev/raster/maskfd.c:28

## Rast_next_cell_stat

```c
int Rast_next_cell_stat(CELL *, long *, struct Cell_stats *)
```

$GISBASE/include/grass/defs/raster.h:90  def: ~/dev/raster/cell_stats.c:310

## Rast_northing_to_row

```c
double Rast_northing_to_row(double, const struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:601  def: ~/dev/raster/window.c:201

## Rast_number_of_cats

```c
int Rast_number_of_cats(struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:82  def: ~/dev/raster/cats.c:1266

## Rast_open_c_new

```c
int Rast_open_c_new(const char *)
```

$GISBASE/include/grass/defs/raster.h:448  def: ~/dev/raster/open.c:412

## Rast_open_c_new_uncompressed

```c
int Rast_open_c_new_uncompressed(const char *)
```

$GISBASE/include/grass/defs/raster.h:449  def: ~/dev/raster/open.c:427

## Rast_open_fp_new

```c
int Rast_open_fp_new(const char *)
```

$GISBASE/include/grass/defs/raster.h:453  def: ~/dev/raster/open.c:501

## Rast_open_fp_new_uncompressed

```c
int Rast_open_fp_new_uncompressed(const char *)
```

$GISBASE/include/grass/defs/raster.h:454  def: ~/dev/raster/open.c:515

## Rast_open_new

```c
int Rast_open_new(const char *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:460  def: ~/dev/raster/open.c:1003

## Rast_open_new_uncompressed

```c
int Rast_open_new_uncompressed(const char *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:461  def: ~/dev/raster/open.c:1018

## Rast_open_old

```c
int Rast_open_old(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:446  def: ~/dev/raster/open.c:112

## Rast_option_to_interp_type

```c
int Rast_option_to_interp_type(const struct Option *)
```

$GISBASE/include/grass/defs/raster.h:398  def: ~/dev/raster/interp.c:194

## Rast_output_window_cols

```c
int Rast_output_window_cols(void)
```

$GISBASE/include/grass/defs/raster.h:600  def: ~/dev/raster/window.c:181

## Rast_output_window_rows

```c
int Rast_output_window_rows(void)
```

$GISBASE/include/grass/defs/raster.h:599  def: ~/dev/raster/window.c:167

## Rast_parse_color_rule

```c
int Rast_parse_color_rule(DCELL, DCELL, const char *, DCELL *, int *, int *, int *, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster.h:234  def: ~/dev/raster/color_rules.c:54

## Rast_parse_color_rule_error

```c
const char *Rast_parse_color_rule_error(int)
```

$GISBASE/include/grass/defs/raster.h:236  def: ~/dev/raster/color_rules.c:108

## Rast_print_colors

```c
void Rast_print_colors(struct Colors *, DCELL, DCELL, FILE *, int)
```

$GISBASE/include/grass/defs/raster.h:182  def: ~/dev/raster/color_out.c:39

## Rast_print_json_colors

```c
void Rast_print_json_colors(struct Colors *, DCELL, DCELL, FILE *, int, ColorFormat)
```

$GISBASE/include/grass/defs/raster.h:185  def: ~/dev/raster/json_color_out.c:96

## Rast_put_c_row

```c
void Rast_put_c_row(int, const CELL *)
```

$GISBASE/include/grass/defs/raster.h:470  def: ~/dev/raster/put_row.c:79

## Rast_put_cell_title

```c
int Rast_put_cell_title(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:476  def: ~/dev/raster/put_title.c:15

## Rast_put_cellhd

```c
void Rast_put_cellhd(const char *, struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:466  def: ~/dev/raster/put_cellhd.c:26

## Rast_put_d_row

```c
void Rast_put_d_row(int, const DCELL *)
```

$GISBASE/include/grass/defs/raster.h:472  def: ~/dev/raster/put_row.c:109

## Rast_put_f_row

```c
void Rast_put_f_row(int, const FCELL *)
```

$GISBASE/include/grass/defs/raster.h:471  def: ~/dev/raster/put_row.c:94

## Rast_put_reclass

```c
int Rast_put_reclass(const char *, const struct Reclass *)
```

$GISBASE/include/grass/defs/raster.h:567  def: ~/dev/raster/reclass.c:316

## Rast_put_row

```c
void Rast_put_row(int, const void *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:469  def: ~/dev/raster/put_row.c:64

## Rast_quant_add_rule

```c
void Rast_quant_add_rule(struct Quant *, DCELL, DCELL, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:496  def: ~/dev/raster/quant.c:467

## Rast_quant_clear

```c
void Rast_quant_clear(struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:479  def: ~/dev/raster/quant.c:39

## Rast_quant_free

```c
void Rast_quant_free(struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:480  def: ~/dev/raster/quant.c:53

## Rast_quant_get_cell_value

```c
CELL Rast_quant_get_cell_value(struct Quant *, DCELL)
```

$GISBASE/include/grass/defs/raster.h:498  def: ~/dev/raster/quant.c:590

## Rast_quant_get_ith_rule

```c
void Rast_quant_get_ith_rule(const struct Quant *, int, DCELL *, DCELL *, CELL *, CELL *)
```

$GISBASE/include/grass/defs/raster.h:490  def: ~/dev/raster/quant.c:325

## Rast_quant_get_limits

```c
int Rast_quant_get_limits(const struct Quant *, DCELL *, DCELL *, CELL *, CELL *)
```

$GISBASE/include/grass/defs/raster.h:487  def: ~/dev/raster/quant.c:279

## Rast_quant_get_neg_infinite_rule

```c
int Rast_quant_get_neg_infinite_rule(const struct Quant *, DCELL *, CELL *)
```

$GISBASE/include/grass/defs/raster.h:493  def: ~/dev/raster/quant.c:388

## Rast_quant_get_pos_infinite_rule

```c
int Rast_quant_get_pos_infinite_rule(const struct Quant *, DCELL *, CELL *)
```

$GISBASE/include/grass/defs/raster.h:495  def: ~/dev/raster/quant.c:436

## Rast_quant_init

```c
void Rast_quant_init(struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:482  def: ~/dev/raster/quant.c:173

## Rast_quant_is_round

```c
int Rast_quant_is_round(const struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:484  def: ~/dev/raster/quant.c:202

## Rast_quant_is_truncate

```c
int Rast_quant_is_truncate(const struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:483  def: ~/dev/raster/quant.c:190

## Rast_quant_nof_rules

```c
int Rast_quant_nof_rules(const struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:489  def: ~/dev/raster/quant.c:307

## Rast_quant_perform_d

```c
void Rast_quant_perform_d(struct Quant *, const DCELL *, CELL *, int)
```

$GISBASE/include/grass/defs/raster.h:499  def: ~/dev/raster/quant.c:713

## Rast_quant_perform_f

```c
void Rast_quant_perform_f(struct Quant *, const FCELL *, CELL *, int)
```

$GISBASE/include/grass/defs/raster.h:500  def: ~/dev/raster/quant.c:733

## Rast_quant_reverse_rule_order

```c
void Rast_quant_reverse_rule_order(struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:497  def: ~/dev/raster/quant.c:511

## Rast_quant_round

```c
void Rast_quant_round(struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:486  def: ~/dev/raster/quant.c:228

## Rast_quant_set_neg_infinite_rule

```c
void Rast_quant_set_neg_infinite_rule(struct Quant *, DCELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:492  def: ~/dev/raster/quant.c:362

## Rast_quant_set_pos_infinite_rule

```c
void Rast_quant_set_pos_infinite_rule(struct Quant *, DCELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:494  def: ~/dev/raster/quant.c:410

## Rast_quant_truncate

```c
void Rast_quant_truncate(struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:485  def: ~/dev/raster/quant.c:215

## Rast_quantize_fp_map

```c
void Rast_quantize_fp_map(const char *, const char *, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:511  def: ~/dev/raster/quant_rw.c:78

## Rast_quantize_fp_map_range

```c
void Rast_quantize_fp_map_range(const char *, const char *, DCELL, DCELL, CELL, CELL)
```

$GISBASE/include/grass/defs/raster.h:512  def: ~/dev/raster/quant_rw.c:121

## Rast_raster_cmp

```c
int Rast_raster_cmp(const void *, const void *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:539  def: ~/dev/raster/raster.c:27

## Rast_raster_cpy

```c
void Rast_raster_cpy(void *, const void *, int, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:540  def: ~/dev/raster/raster.c:77

## Rast_read_cats

```c
int Rast_read_cats(const char *, const char *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:42  def: ~/dev/raster/cats.c:102

## Rast_read_color_rule

```c
int Rast_read_color_rule(void *, DCELL, DCELL, DCELL *, int *, int *, int *, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster.h:237  def: ~/dev/raster/color_rules.c:144

## Rast_read_color_rules

```c
int Rast_read_color_rules(struct Colors *, DCELL, DCELL, read_rule_fn *, void *)
```

$GISBASE/include/grass/defs/raster.h:239  def: ~/dev/raster/color_rules.c:188

## Rast_read_colors

```c
int Rast_read_colors(const char *, const char *, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:198  def: ~/dev/raster/color_read.c:51

## Rast_read_fp_range

```c
int Rast_read_fp_range(const char *, const char *, struct FPRange *)
```

$GISBASE/include/grass/defs/raster.h:520  def: ~/dev/raster/range.c:69

## Rast_read_histogram

```c
int Rast_read_histogram(const char *, const char *, struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:344  def: ~/dev/raster/histogram.c:40

## Rast_read_history

```c
int Rast_read_history(const char *, const char *, struct History *)
```

$GISBASE/include/grass/defs/raster.h:362  def: ~/dev/raster/history.c:105

## Rast_read_quant

```c
int Rast_read_quant(const char *, const char *, struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:515  def: ~/dev/raster/quant_rw.c:184

## Rast_read_range

```c
int Rast_read_range(const char *, const char *, struct Range *)
```

$GISBASE/include/grass/defs/raster.h:521  def: ~/dev/raster/range.c:161

## Rast_read_rstats

```c
int Rast_read_rstats(const char *, const char *, struct R_stats *)
```

$GISBASE/include/grass/defs/raster.h:535  def: ~/dev/raster/range.c:285

## Rast_read_semantic_label

```c
char *Rast_read_semantic_label(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:551  def: ~/dev/raster/raster_metadata.c:95

## Rast_read_units

```c
char *Rast_read_units(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:549  def: ~/dev/raster/raster_metadata.c:37

## Rast_read_vdatum

```c
char *Rast_read_vdatum(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:550  def: ~/dev/raster/raster_metadata.c:66

## Rast_read_vector_cats

```c
int Rast_read_vector_cats(const char *, const char *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:43  def: ~/dev/raster/cats.c:138

## Rast_remove_colors

```c
int Rast_remove_colors(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:204  def: ~/dev/raster/color_remove.c:26

## Rast_remove_histogram

```c
void Rast_remove_histogram(const char *)
```

$GISBASE/include/grass/defs/raster.h:354  def: ~/dev/raster/histogram.c:329

## Rast_rewind_cats

```c
void Rast_rewind_cats(struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:55  def: ~/dev/raster/cats.c:582

## Rast_rewind_cell_stats

```c
int Rast_rewind_cell_stats(struct Cell_stats *)
```

$GISBASE/include/grass/defs/raster.h:89  def: ~/dev/raster/cell_stats.c:246

## Rast_round_fp_map

```c
void Rast_round_fp_map(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:510  def: ~/dev/raster/quant_rw.c:48

## Rast_row_repeat_nomask

```c
int Rast_row_repeat_nomask(int, int)
```

$GISBASE/include/grass/defs/raster.h:608  def: ~/dev/raster/window_map.c:146

## Rast_row_to_northing

```c
double Rast_row_to_northing(double, const struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:603  def: ~/dev/raster/window.c:242

## Rast_row_update_fp_range

```c
void Rast_row_update_fp_range(const void *, int, struct FPRange *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:528  def: ~/dev/raster/range.c:650

## Rast_row_update_range

```c
void Rast_row_update_range(const CELL *, int, struct Range *)
```

$GISBASE/include/grass/defs/raster.h:526  def: ~/dev/raster/range.c:590

## Rast_set_c_cat

```c
int Rast_set_c_cat(const CELL *, const CELL *, const char *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:61  def: ~/dev/raster/cats.c:764

## Rast_set_c_color

```c
void Rast_set_c_color(CELL, int, int, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:247  def: ~/dev/raster/color_set.c:39

## Rast_set_c_color_range

```c
void Rast_set_c_color_range(CELL, CELL, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:192  def: ~/dev/raster/color_range.c:22

## Rast_set_c_null_value

```c
void Rast_set_c_null_value(CELL *, int)
```

$GISBASE/include/grass/defs/raster.h:422  def: ~/dev/raster/null_val.c:122

## Rast_set_c_value

```c
void Rast_set_c_value(void *, CELL, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:541  def: ~/dev/raster/raster.c:93

## Rast_set_cat

```c
int Rast_set_cat(const void *, const void *, const char *, struct Categories *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:67  def: ~/dev/raster/cats.c:913

## Rast_set_cats_fmt

```c
void Rast_set_cats_fmt(const char *, double, double, double, double, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:78  def: ~/dev/raster/cats.c:1187

## Rast_set_cats_title

```c
void Rast_set_cats_title(const char *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:77  def: ~/dev/raster/cats.c:1168

## Rast_set_cell_format

```c
void Rast_set_cell_format(int)
```

$GISBASE/include/grass/defs/raster.h:451

## Rast_set_d_cat

```c
int Rast_set_d_cat(const DCELL *, const DCELL *, const char *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:65  def: ~/dev/raster/cats.c:802

## Rast_set_d_color

```c
void Rast_set_d_color(DCELL, int, int, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:248  def: ~/dev/raster/color_set.c:58

## Rast_set_d_color_range

```c
void Rast_set_d_color_range(DCELL, DCELL, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:193  def: ~/dev/raster/color_range.c:40

## Rast_set_d_null_value

```c
void Rast_set_d_null_value(DCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:424  def: ~/dev/raster/null_val.c:151

## Rast_set_d_value

```c
void Rast_set_d_value(void *, DCELL, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:543  def: ~/dev/raster/raster.c:159

## Rast_set_default_color

```c
void Rast_set_default_color(int, int, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:250  def: ~/dev/raster/color_set.c:97

## Rast_set_f_cat

```c
int Rast_set_f_cat(const FCELL *, const FCELL *, const char *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:63  def: ~/dev/raster/cats.c:782

## Rast_set_f_null_value

```c
void Rast_set_f_null_value(FCELL *, int)
```

$GISBASE/include/grass/defs/raster.h:423  def: ~/dev/raster/null_val.c:136

## Rast_set_f_value

```c
void Rast_set_f_value(void *, FCELL, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:542  def: ~/dev/raster/raster.c:126

## Rast_set_fp_type

```c
void Rast_set_fp_type(RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:455  def: ~/dev/raster/open.c:823

## Rast_set_histogram

```c
int Rast_set_histogram(CELL, long, struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:356  def: ~/dev/raster/histogram.c:369

## Rast_set_history

```c
void Rast_set_history(struct History *, int, const char *)
```

$GISBASE/include/grass/defs/raster.h:371  def: ~/dev/raster/history.c:191

## Rast_set_input_window

```c
void Rast_set_input_window(struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:584  def: ~/dev/raster/set_window.c:95

## Rast_set_null_value

```c
void Rast_set_null_value(void *, int, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:421  def: ~/dev/raster/null_val.c:96

## Rast_set_null_value_color

```c
void Rast_set_null_value_color(int, int, int, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:249  def: ~/dev/raster/color_set.c:77

## Rast_set_output_window

```c
void Rast_set_output_window(struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:583  def: ~/dev/raster/set_window.c:74

## Rast_set_quant_rules

```c
void Rast_set_quant_rules(int, struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:462  def: ~/dev/raster/open.c:1037

## Rast_set_window

```c
void Rast_set_window(struct Cell_head *)
```

$GISBASE/include/grass/defs/raster.h:581  def: ~/dev/raster/set_window.c:41

## Rast_shift_c_colors

```c
void Rast_shift_c_colors(CELL, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:253  def: ~/dev/raster/color_shift.c:15

## Rast_shift_d_colors

```c
void Rast_shift_d_colors(DCELL, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:254  def: ~/dev/raster/color_shift.c:20

## Rast_short_history

```c
void Rast_short_history(const char *, const char *, struct History *)
```

$GISBASE/include/grass/defs/raster.h:365  def: ~/dev/raster/history.c:225

## Rast_sort_cats

```c
int Rast_sort_cats(struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:83  def: ~/dev/raster/cats.c:1279

## Rast_sort_histogram

```c
int Rast_sort_histogram(struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:352  def: ~/dev/raster/histogram.c:216

## Rast_sort_histogram_by_count

```c
int Rast_sort_histogram_by_count(struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:353  def: ~/dev/raster/histogram.c:275

## Rast_suppress_masking

```c
void Rast_suppress_masking(void)
```

$GISBASE/include/grass/defs/raster.h:38  def: ~/dev/raster/auto_mask.c:86

## Rast_truncate_fp_map

```c
void Rast_truncate_fp_map(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:509  def: ~/dev/raster/quant_rw.c:28

## Rast_unmark_cats

```c
void Rast_unmark_cats(struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:50  def: ~/dev/raster/cats.c:467

## Rast_unopen

```c
void Rast_unopen(int)
```

$GISBASE/include/grass/defs/raster.h:103  def: ~/dev/raster/close.c:129

## Rast_unset_window

```c
void Rast_unset_window(void)
```

$GISBASE/include/grass/defs/raster.h:582  def: ~/dev/raster/set_window.c:62

## Rast_unsuppress_masking

```c
void Rast_unsuppress_masking(void)
```

$GISBASE/include/grass/defs/raster.h:39  def: ~/dev/raster/auto_mask.c:103

## Rast_update_cell_stats

```c
int Rast_update_cell_stats(const CELL *, int, struct Cell_stats *)
```

$GISBASE/include/grass/defs/raster.h:87  def: ~/dev/raster/cell_stats.c:60

## Rast_update_fp_range

```c
void Rast_update_fp_range(DCELL, struct FPRange *)
```

$GISBASE/include/grass/defs/raster.h:525  def: ~/dev/raster/range.c:563

## Rast_update_range

```c
void Rast_update_range(CELL, struct Range *)
```

$GISBASE/include/grass/defs/raster.h:524  def: ~/dev/raster/range.c:535

## Rast_want_histogram

```c
void Rast_want_histogram(int)
```

$GISBASE/include/grass/defs/raster.h:450  def: ~/dev/raster/open.c:440

## Rast_window_cols

```c
int Rast_window_cols(void)
```

$GISBASE/include/grass/defs/raster.h:596  def: ~/dev/raster/window.c:119

## Rast_window_rows

```c
int Rast_window_rows(void)
```

$GISBASE/include/grass/defs/raster.h:595  def: ~/dev/raster/window.c:82

## Rast_write_cats

```c
void Rast_write_cats(const char *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:69  def: ~/dev/raster/cats.c:936

## Rast_write_colors

```c
void Rast_write_colors(const char *, const char *, struct Colors *)
```

$GISBASE/include/grass/defs/raster.h:257  def: ~/dev/raster/color_write.c:71

## Rast_write_fp_range

```c
void Rast_write_fp_range(const char *, const struct FPRange *)
```

$GISBASE/include/grass/defs/raster.h:523  def: ~/dev/raster/range.c:424

## Rast_write_histogram

```c
void Rast_write_histogram(const char *, const struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:345  def: ~/dev/raster/histogram.c:84

## Rast_write_histogram_cs

```c
void Rast_write_histogram_cs(const char *, struct Cell_stats *)
```

$GISBASE/include/grass/defs/raster.h:346  def: ~/dev/raster/histogram.c:108

## Rast_write_history

```c
void Rast_write_history(const char *, struct History *)
```

$GISBASE/include/grass/defs/raster.h:364  def: ~/dev/raster/history.c:156

## Rast_write_quant

```c
void Rast_write_quant(const char *, const char *, const struct Quant *)
```

$GISBASE/include/grass/defs/raster.h:514  def: ~/dev/raster/quant_rw.c:147

## Rast_write_range

```c
void Rast_write_range(const char *, const struct Range *)
```

$GISBASE/include/grass/defs/raster.h:522  def: ~/dev/raster/range.c:388

## Rast_write_rstats

```c
void Rast_write_rstats(const char *, const struct R_stats *)
```

$GISBASE/include/grass/defs/raster.h:536  def: ~/dev/raster/range.c:466

## Rast_write_semantic_label

```c
void Rast_write_semantic_label(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:555  def: ~/dev/raster/raster_metadata.c:129

## Rast_write_units

```c
void Rast_write_units(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:553  def: ~/dev/raster/raster_metadata.c:50

## Rast_write_vdatum

```c
void Rast_write_vdatum(const char *, const char *)
```

$GISBASE/include/grass/defs/raster.h:554  def: ~/dev/raster/raster_metadata.c:79

## Rast_write_vector_cats

```c
void Rast_write_vector_cats(const char *, struct Categories *)
```

$GISBASE/include/grass/defs/raster.h:70  def: ~/dev/raster/cats.c:953

## Rast_zero_buf

```c
void Rast_zero_buf(void *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:611  def: ~/dev/raster/zero_cell.c:26

## Rast_zero_histogram

```c
void Rast_zero_histogram(struct Histogram *)
```

$GISBASE/include/grass/defs/raster.h:358  def: ~/dev/raster/histogram.c:407

## Rast_zero_input_buf

```c
void Rast_zero_input_buf(void *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:612  def: ~/dev/raster/zero_cell.c:31

## Rast_zero_output_buf

```c
void Rast_zero_output_buf(void *, RASTER_MAP_TYPE)
```

$GISBASE/include/grass/defs/raster.h:613  def: ~/dev/raster/zero_cell.c:36

## read_rule_fn

```c
typedef int read_rule_fn(void *, DCELL, DCELL, DCELL *, int *, int *, int *, int *, int *, int *)
```

$GISBASE/include/grass/defs/raster.h:232

