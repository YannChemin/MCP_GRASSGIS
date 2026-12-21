# interpf - `interpf.h`

36 documented prototypes. Header: `$GISBASE/include/grass/interpf.h`.

## IL_check_at_points_2d

```c
int IL_check_at_points_2d(struct interp_params *, struct quaddata *, double *, double *, double, double, struct triple *)
```

$GISBASE/include/grass/interpf.h:198  def: ~/dev/rst/interp_float/point2d.c:48

## IL_check_at_points_2d_cvdev

```c
int IL_check_at_points_2d_cvdev(struct interp_params *, struct quaddata *, double *, double *, double, double, struct triple *)
```

$GISBASE/include/grass/interpf.h:203  def: ~/dev/rst/interp_float/point2d_parallel.c:56

## IL_create_bitmask

```c
struct BM *IL_create_bitmask(struct interp_params *)
```

$GISBASE/include/grass/interpf.h:168  def: ~/dev/rst/interp_float/input2d.c:32

## IL_crst

```c
double IL_crst(double, double)
```

$GISBASE/include/grass/interpf.h:149  def: ~/dev/rst/interp_float/func2d.c:44

## IL_crstg

```c
int IL_crstg(double, double, double *, double *)
```

$GISBASE/include/grass/interpf.h:150  def: ~/dev/rst/interp_float/func2d.c:106

## IL_dist_square

```c
double IL_dist_square(double *, double *, int)
```

$GISBASE/include/grass/interpf.h:146  def: ~/dev/rst/interp_float/distance.c:21

## IL_grid_calc_2d

```c
int IL_grid_calc_2d(struct interp_params *, struct quaddata *, struct BM *, double, double, double *, double *, double *, double *, double *, double *, double *, double *, double *, double *, off_t, double)
```

$GISBASE/include/grass/interpf.h:172  def: ~/dev/rst/interp_float/interp2d.c:56

## IL_init_func_2d

```c
void IL_init_func_2d(struct interp_params *, grid_calc_fn *, matrix_create_fn *, check_points_fn *, secpar_fn *, interp_fn *, interpder_fn *, wr_temp_fn *)
```

$GISBASE/include/grass/interpf.h:161  def: ~/dev/rst/interp_float/init2d.c:102

## IL_init_params_2d

```c
void IL_init_params_2d(struct interp_params *, FILE *, int, int, double, int, int, char *, int, int, DCELL *, DCELL *, DCELL *, DCELL *, DCELL *, DCELL *, double, int, int, int, int, double, char *, char *, char *, char *, char *, char *, double, double, double, int, double, double, FILE *, FILE *, FILE *, FILE *, FILE *, FILE *, bool, struct TimeStamp *, int, const char *)
```

$GISBASE/include/grass/interpf.h:153  def: ~/dev/rst/interp_float/init2d.c:25

## IL_input_data_2d

```c
int IL_input_data_2d(struct interp_params *, struct tree_info *, double *, double *, double *, double *, double *, double *, int *)
```

$GISBASE/include/grass/interpf.h:166

## IL_interp_segments_2d

```c
int IL_interp_segments_2d(struct interp_params *, struct tree_info *, struct multtree *, struct BM *, double, double, double *, double *, double *, double *, double *, double *, double *, double *, double *, int, off_t, double)
```

$GISBASE/include/grass/interpf.h:226  def: ~/dev/rst/interp_float/segmen2d.c:41

## IL_interp_segments_2d_parallel

```c
int IL_interp_segments_2d_parallel(struct interp_params *, struct tree_info *, struct multtree *, struct BM *, double, double, double *, double *, double *, double *, double *, double *, double *, double *, double *, int, off_t, double, int)
```

$GISBASE/include/grass/interpf.h:232  def: ~/dev/rst/interp_float/segmen2d_parallel.c:31

## IL_interp_segments_new_2d

```c
int IL_interp_segments_new_2d(struct interp_params *, struct tree_info *, struct multtree *, struct BM *, double, double, double *, double *, double *, double *, double *, double *, double *, double *, double *, int, int, double)
```

$GISBASE/include/grass/interpf.h:188

## IL_matrix_create

```c
int IL_matrix_create(struct interp_params *, struct triple *, int, double **, int *)
```

$GISBASE/include/grass/interpf.h:177  def: ~/dev/rst/interp_float/matrix.c:34

## IL_matrix_create_alloc

```c
int IL_matrix_create_alloc(struct interp_params *, struct triple *, int, double **, int *, double *)
```

$GISBASE/include/grass/interpf.h:179  def: ~/dev/rst/interp_float/matrix.c:66

## IL_output_2d

```c
int IL_output_2d(struct interp_params *, struct Cell_head *, double, double, double, double, double, double, double, double, double, double, double, char *, double, int, int, int)
```

$GISBASE/include/grass/interpf.h:194  def: ~/dev/rst/interp_float/output2d.c:53

## IL_resample_interp_segments_2d

```c
int IL_resample_interp_segments_2d(struct interp_params *, struct BM *, double, double, double *, double *, double *, double *, double *, double *, double *, double *, double *, off_t, double *, int, int, int, int, int, double, double, double, double, int)
```

$GISBASE/include/grass/interpf.h:214  def: ~/dev/rst/interp_float/ressegm2d.c:36

## IL_resample_output_2d

```c
int IL_resample_output_2d(struct interp_params *, double, double, double, double, double, double, double, double, double, double, double, char *, double *, struct Cell_head *, struct Cell_head *, char *, int)
```

$GISBASE/include/grass/interpf.h:209

## IL_secpar_loop_2d

```c
int IL_secpar_loop_2d(struct interp_params *, int, int, int, struct BM *, double *, double *, double *, double *, double *, double *, int, int)
```

$GISBASE/include/grass/interpf.h:221  def: ~/dev/rst/interp_float/secpar2d.c:29

## IL_vector_input_data_2d

```c
int IL_vector_input_data_2d(struct interp_params *, struct Map_info *, int, char *, char *, struct tree_info *, double *, double *, double *, double *, double *, double *, int *, double *)
```

$GISBASE/include/grass/interpf.h:238  def: ~/dev/rst/interp_float/vinput2d.c:45

## IL_write_point_2d

```c
int IL_write_point_2d(struct triple, double)
```

$GISBASE/include/grass/interpf.h:200  def: ~/dev/rst/interp_float/point2d.c:159

## IL_write_temp_2d

```c
int IL_write_temp_2d(struct interp_params *, int, int, off_t)
```

$GISBASE/include/grass/interpf.h:246  def: ~/dev/rst/interp_float/write2d.c:30

## amax1

```c
double amax1(double, double)
```

$GISBASE/include/grass/interpf.h:184  def: ~/dev/rst/interp_float/minmax.c:55

## amin1

```c
double amin1(double, double)
```

$GISBASE/include/grass/interpf.h:185  def: ~/dev/rst/interp_float/minmax.c:68

## check_points_fn

```c
typedef int check_points_fn(struct interp_params *, struct quaddata *, double *, double *, double, double, struct triple *)
```

$GISBASE/include/grass/interpf.h:57

## grid_calc_fn

```c
typedef int grid_calc_fn(struct interp_params *, struct quaddata *, struct BM *, double, double, double *, double *, double *, double *, double *, double *, double *, double *, double *, double *, off_t, double)
```

$GISBASE/include/grass/interpf.h:49

## interp_fn

```c
typedef double interp_fn(double, double)
```

$GISBASE/include/grass/interpf.h:64

## interpder_fn

```c
typedef int interpder_fn(double, double, double *, double *)
```

$GISBASE/include/grass/interpf.h:66

## matrix_create_fn

```c
typedef int matrix_create_fn(struct interp_params *, struct triple *, int, double **, int *)
```

$GISBASE/include/grass/interpf.h:54

## max1

```c
int max1(int, int)
```

$GISBASE/include/grass/interpf.h:183  def: ~/dev/rst/interp_float/minmax.c:33

## min1

```c
int min1(int, int)
```

$GISBASE/include/grass/interpf.h:182  def: ~/dev/g.setproj/main.c:667

## process_point

```c
int process_point(double, double, double, double, struct tree_info *, double, double *, double *, double *, double *, double *, double *, int *, int *, int *)
```

$GISBASE/include/grass/interpf.h:242  def: ~/dev/rst/interp_float/vinput2d.c:301

## secpar_fn

```c
typedef int secpar_fn(struct interp_params *, int, int, int, struct BM *, double *, double *, double *, double *, double *, double *, int, int)
```

$GISBASE/include/grass/interpf.h:60

## smallest_segment

```c
double smallest_segment(struct multtree *, int)
```

$GISBASE/include/grass/interpf.h:225  def: ~/dev/rst/interp_float/segmen2d.c:337

## translate_quad

```c
int translate_quad(struct multtree *, double, double, double, int)
```

$GISBASE/include/grass/interpf.h:169  def: ~/dev/rst/interp_float/input2d.c:85

## wr_temp_fn

```c
typedef int wr_temp_fn(struct interp_params *, int, int, off_t)
```

$GISBASE/include/grass/interpf.h:68

