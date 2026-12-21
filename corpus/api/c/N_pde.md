# N_pde - `N_pde.h`

131 documented prototypes. Header: `$GISBASE/include/grass/N_pde.h`.

## N_alloc_27star

```c
extern N_data_star *N_alloc_27star(void)
```

$GISBASE/include/grass/N_pde.h:328  def: ~/dev/gpde/n_les_assemble.c:98

## N_alloc_5star

```c
extern N_data_star *N_alloc_5star(void)
```

$GISBASE/include/grass/N_pde.h:325  def: ~/dev/gpde/n_les_assemble.c:39

## N_alloc_7star

```c
extern N_data_star *N_alloc_7star(void)
```

$GISBASE/include/grass/N_pde.h:326  def: ~/dev/gpde/n_les_assemble.c:56

## N_alloc_9star

```c
extern N_data_star *N_alloc_9star(void)
```

$GISBASE/include/grass/N_pde.h:327  def: ~/dev/gpde/n_les_assemble.c:77

## N_alloc_array_2d

```c
extern N_array_2d *N_alloc_array_2d(int cols, int rows, int offset, int type)
```

$GISBASE/include/grass/N_pde.h:143  def: ~/dev/gpde/n_arrays.c:72

## N_alloc_array_3d

```c
extern N_array_3d *N_alloc_array_3d(int cols, int rows, int depths, int offset, int type)
```

$GISBASE/include/grass/N_pde.h:184  def: ~/dev/gpde/n_arrays.c:716

## N_alloc_geom_data

```c
extern N_geom_data *N_alloc_geom_data(void)
```

$GISBASE/include/grass/N_pde.h:118  def: ~/dev/gpde/n_geom.c:26

## N_alloc_gradient_2d

```c
extern N_gradient_2d *N_alloc_gradient_2d(void)
```

$GISBASE/include/grass/N_pde.h:579  def: ~/dev/gpde/n_gradient.c:23

## N_alloc_gradient_3d

```c
extern N_gradient_3d *N_alloc_gradient_3d(void)
```

$GISBASE/include/grass/N_pde.h:587  def: ~/dev/gpde/n_gradient.c:146

## N_alloc_gradient_field_2d

```c
extern N_gradient_field_2d *N_alloc_gradient_field_2d(int cols, int rows)
```

$GISBASE/include/grass/N_pde.h:639  def: ~/dev/gpde/n_gradient.c:893

## N_alloc_gradient_field_3d

```c
extern N_gradient_field_3d *N_alloc_gradient_field_3d(int cols, int rows, int depths)
```

$GISBASE/include/grass/N_pde.h:652  def: ~/dev/gpde/n_gradient.c:990

## N_alloc_gradient_neighbours_2d

```c
extern N_gradient_neighbours_2d *N_alloc_gradient_neighbours_2d(void)
```

$GISBASE/include/grass/N_pde.h:617  def: ~/dev/gpde/n_gradient.c:574

## N_alloc_gradient_neighbours_3d

```c
extern N_gradient_neighbours_3d *N_alloc_gradient_neighbours_3d(void)
```

$GISBASE/include/grass/N_pde.h:628  def: ~/dev/gpde/n_gradient.c:749

## N_alloc_gradient_neighbours_x

```c
extern N_gradient_neighbours_x *N_alloc_gradient_neighbours_x(void)
```

$GISBASE/include/grass/N_pde.h:595  def: ~/dev/gpde/n_gradient.c:286

## N_alloc_gradient_neighbours_y

```c
extern N_gradient_neighbours_y *N_alloc_gradient_neighbours_y(void)
```

$GISBASE/include/grass/N_pde.h:602  def: ~/dev/gpde/n_gradient.c:378

## N_alloc_gradient_neighbours_z

```c
extern N_gradient_neighbours_z *N_alloc_gradient_neighbours_z(void)
```

$GISBASE/include/grass/N_pde.h:609  def: ~/dev/gpde/n_gradient.c:470

## N_alloc_les

```c
extern N_les *N_alloc_les(int rows, int type)
```

$GISBASE/include/grass/N_pde.h:81  def: ~/dev/gpde/n_les.c:98

## N_alloc_les_A

```c
extern N_les *N_alloc_les_A(int rows, int type)
```

$GISBASE/include/grass/N_pde.h:82  def: ~/dev/gpde/n_les.c:130

## N_alloc_les_Ax

```c
extern N_les *N_alloc_les_Ax(int rows, int type)
```

$GISBASE/include/grass/N_pde.h:83  def: ~/dev/gpde/n_les.c:114

## N_alloc_les_Ax_b

```c
extern N_les *N_alloc_les_Ax_b(int rows, int type)
```

$GISBASE/include/grass/N_pde.h:84  def: ~/dev/gpde/n_les.c:146

## N_alloc_les_callback_2d

```c
extern N_les_callback_2d *N_alloc_les_callback_2d(void)
```

$GISBASE/include/grass/N_pde.h:324  def: ~/dev/gpde/n_les_assemble.c:397

## N_alloc_les_callback_3d

```c
extern N_les_callback_3d *N_alloc_les_callback_3d(void)
```

$GISBASE/include/grass/N_pde.h:323  def: ~/dev/gpde/n_les_assemble.c:376

## N_alloc_les_param

```c
extern N_les *N_alloc_les_param(int cols, int rows, int type, int param)
```

$GISBASE/include/grass/N_pde.h:80  def: ~/dev/gpde/n_les.c:179

## N_alloc_nquad_les

```c
extern N_les *N_alloc_nquad_les(int cols, int rows, int type)
```

$GISBASE/include/grass/N_pde.h:85  def: ~/dev/gpde/n_les.c:31

## N_alloc_nquad_les_A

```c
extern N_les *N_alloc_nquad_les_A(int cols, int rows, int type)
```

$GISBASE/include/grass/N_pde.h:86  def: ~/dev/gpde/n_les.c:65

## N_alloc_nquad_les_Ax

```c
extern N_les *N_alloc_nquad_les_Ax(int cols, int rows, int type)
```

$GISBASE/include/grass/N_pde.h:87  def: ~/dev/gpde/n_les.c:48

## N_alloc_nquad_les_Ax_b

```c
extern N_les *N_alloc_nquad_les_Ax_b(int cols, int rows, int type)
```

$GISBASE/include/grass/N_pde.h:88  def: ~/dev/gpde/n_les.c:82

## N_assemble_les_2d

```c
extern N_les *N_assemble_les_2d(int les_type, N_geom_data *geom, N_array_2d *status, N_array_2d *start_val, void *data, N_les_callback_2d *callback)
```

$GISBASE/include/grass/N_pde.h:362  def: ~/dev/gpde/n_les_assemble.c:492

## N_assemble_les_2d_active

```c
extern N_les *N_assemble_les_2d_active(int les_type, N_geom_data *geom, N_array_2d *status, N_array_2d *start_val, void *data, N_les_callback_2d *callback)
```

$GISBASE/include/grass/N_pde.h:365  def: ~/dev/gpde/n_les_assemble.c:507

## N_assemble_les_2d_dirichlet

```c
extern N_les *N_assemble_les_2d_dirichlet(int les_type, N_geom_data *geom, N_array_2d *status, N_array_2d *start_val, void *data, N_les_callback_2d *callback)
```

$GISBASE/include/grass/N_pde.h:369  def: ~/dev/gpde/n_les_assemble.c:522

## N_assemble_les_2d_param

```c
extern N_les *N_assemble_les_2d_param(int les_type, N_geom_data *geom, N_array_2d *status, N_array_2d *start_val, void *data, N_les_callback_2d *callback, int cell_Type)
```

$GISBASE/include/grass/N_pde.h:373  def: ~/dev/gpde/n_les_assemble.c:560

## N_assemble_les_3d

```c
extern N_les *N_assemble_les_3d(int les_type, N_geom_data *geom, N_array_3d *status, N_array_3d *start_val, void *data, N_les_callback_3d *callback)
```

$GISBASE/include/grass/N_pde.h:347  def: ~/dev/gpde/n_les_assemble.c:955

## N_assemble_les_3d_active

```c
extern N_les *N_assemble_les_3d_active(int les_type, N_geom_data *geom, N_array_3d *status, N_array_3d *start_val, void *data, N_les_callback_3d *callback)
```

$GISBASE/include/grass/N_pde.h:350  def: ~/dev/gpde/n_les_assemble.c:969

## N_assemble_les_3d_dirichlet

```c
extern N_les *N_assemble_les_3d_dirichlet(int les_type, N_geom_data *geom, N_array_3d *status, N_array_3d *start_val, void *data, N_les_callback_3d *callback)
```

$GISBASE/include/grass/N_pde.h:354  def: ~/dev/gpde/n_les_assemble.c:983

## N_assemble_les_3d_param

```c
extern N_les *N_assemble_les_3d_param(int les_type, N_geom_data *geom, N_array_3d *status, N_array_3d *start_val, void *data, N_les_callback_3d *callback, int cell_type)
```

$GISBASE/include/grass/N_pde.h:358  def: ~/dev/gpde/n_les_assemble.c:1020

## N_calc_arith_mean

```c
extern double N_calc_arith_mean(double a, double b)
```

$GISBASE/include/grass/N_pde.h:408  def: ~/dev/gpde/n_tools.c:28

## N_calc_arith_mean_n

```c
extern double N_calc_arith_mean_n(double *a, int size)
```

$GISBASE/include/grass/N_pde.h:409  def: ~/dev/gpde/n_tools.c:48

## N_calc_array_2d_stats

```c
extern void N_calc_array_2d_stats(N_array_2d *a, double *min, double *max, double *sum, int *nonzero, int withoffset)
```

$GISBASE/include/grass/N_pde.h:170  def: ~/dev/gpde/n_arrays_calc.c:210

## N_calc_array_3d_stats

```c
extern void N_calc_array_3d_stats(N_array_3d *a, double *min, double *max, double *sum, int *nonzero, int withoffset)
```

$GISBASE/include/grass/N_pde.h:214  def: ~/dev/gpde/n_arrays_calc.c:624

## N_calc_geom_mean

```c
extern double N_calc_geom_mean(double a, double b)
```

$GISBASE/include/grass/N_pde.h:410  def: ~/dev/gpde/n_tools.c:70

## N_calc_geom_mean_n

```c
extern double N_calc_geom_mean_n(double *a, int size)
```

$GISBASE/include/grass/N_pde.h:411  def: ~/dev/gpde/n_tools.c:90

## N_calc_gradient_field_2d_stats

```c
extern void N_calc_gradient_field_2d_stats(N_gradient_field_2d *field)
```

$GISBASE/include/grass/N_pde.h:638  def: ~/dev/gpde/n_gradient_calc.c:25

## N_calc_gradient_field_3d_stats

```c
extern void N_calc_gradient_field_3d_stats(N_gradient_field_3d *field)
```

$GISBASE/include/grass/N_pde.h:651  def: ~/dev/gpde/n_gradient_calc.c:300

## N_calc_harmonic_mean

```c
extern double N_calc_harmonic_mean(double a, double b)
```

$GISBASE/include/grass/N_pde.h:412  def: ~/dev/gpde/n_tools.c:112

## N_calc_harmonic_mean_n

```c
extern double N_calc_harmonic_mean_n(double *a, int size)
```

$GISBASE/include/grass/N_pde.h:413  def: ~/dev/gpde/n_tools.c:133

## N_calc_quad_mean

```c
extern double N_calc_quad_mean(double a, double b)
```

$GISBASE/include/grass/N_pde.h:414  def: ~/dev/gpde/n_tools.c:161

## N_calc_quad_mean_n

```c
extern double N_calc_quad_mean_n(double *a, int size)
```

$GISBASE/include/grass/N_pde.h:415  def: ~/dev/gpde/n_tools.c:181

## N_callback_template_2d

```c
extern N_data_star *N_callback_template_2d(void *data, N_geom_data *geom, int col, int row)
```

$GISBASE/include/grass/N_pde.h:345  def: ~/dev/gpde/n_les_assemble.c:462

## N_callback_template_3d

```c
extern N_data_star *N_callback_template_3d(void *data, N_geom_data *geom, int col, int row, int depth)
```

$GISBASE/include/grass/N_pde.h:343  def: ~/dev/gpde/n_les_assemble.c:424

## N_compute_gradient_field_components_2d

```c
extern void N_compute_gradient_field_components_2d(N_gradient_field_2d *field, N_array_2d *x_comp, N_array_2d *y_comp)
```

$GISBASE/include/grass/N_pde.h:647  def: ~/dev/gpde/n_gradient_calc.c:239

## N_compute_gradient_field_components_3d

```c
extern void N_compute_gradient_field_components_3d(N_gradient_field_3d *field, N_array_3d *x_comp, N_array_3d *y_comp, N_array_3d *z_comp)
```

$GISBASE/include/grass/N_pde.h:661  def: ~/dev/gpde/n_gradient_calc.c:592

## N_convert_array_2d_null_to_zero

```c
extern int N_convert_array_2d_null_to_zero(N_array_2d *a)
```

$GISBASE/include/grass/N_pde.h:167  def: ~/dev/gpde/n_arrays_calc.c:415

## N_convert_array_3d_null_to_zero

```c
extern int N_convert_array_3d_null_to_zero(N_array_3d *a)
```

$GISBASE/include/grass/N_pde.h:210  def: ~/dev/gpde/n_arrays_calc.c:829

## N_copy_array_2d

```c
extern void N_copy_array_2d(N_array_2d *source, N_array_2d *target)
```

$GISBASE/include/grass/N_pde.h:163  def: ~/dev/gpde/n_arrays_calc.c:40

## N_copy_array_3d

```c
extern void N_copy_array_3d(N_array_3d *source, N_array_3d *target)
```

$GISBASE/include/grass/N_pde.h:206  def: ~/dev/gpde/n_arrays_calc.c:482

## N_copy_gradient_2d

```c
extern int N_copy_gradient_2d(N_gradient_2d *source, N_gradient_2d *target)
```

$GISBASE/include/grass/N_pde.h:583  def: ~/dev/gpde/n_gradient.c:80

## N_copy_gradient_3d

```c
extern int N_copy_gradient_3d(N_gradient_3d *source, N_gradient_3d *target)
```

$GISBASE/include/grass/N_pde.h:591  def: ~/dev/gpde/n_gradient.c:208

## N_copy_gradient_field_2d

```c
extern int N_copy_gradient_field_2d(N_gradient_field_2d *source, N_gradient_field_2d *target)
```

$GISBASE/include/grass/N_pde.h:641  def: ~/dev/gpde/n_gradient.c:938

## N_copy_gradient_field_3d

```c
extern int N_copy_gradient_field_3d(N_gradient_field_3d *source, N_gradient_field_3d *target)
```

$GISBASE/include/grass/N_pde.h:655  def: ~/dev/gpde/n_gradient.c:1038

## N_copy_gradient_neighbours_2d

```c
extern int N_copy_gradient_neighbours_2d(N_gradient_neighbours_2d *source, N_gradient_neighbours_2d *target)
```

$GISBASE/include/grass/N_pde.h:622  def: ~/dev/gpde/n_gradient.c:647

## N_copy_gradient_neighbours_3d

```c
extern int N_copy_gradient_neighbours_3d(N_gradient_neighbours_3d *source, N_gradient_neighbours_3d *target)
```

$GISBASE/include/grass/N_pde.h:635  def: ~/dev/gpde/n_gradient.c:849

## N_copy_gradient_neighbours_x

```c
extern int N_copy_gradient_neighbours_x(N_gradient_neighbours_x *source, N_gradient_neighbours_x *target)
```

$GISBASE/include/grass/N_pde.h:600  def: ~/dev/gpde/n_gradient.c:352

## N_copy_gradient_neighbours_y

```c
extern int N_copy_gradient_neighbours_y(N_gradient_neighbours_y *source, N_gradient_neighbours_y *target)
```

$GISBASE/include/grass/N_pde.h:607  def: ~/dev/gpde/n_gradient.c:444

## N_copy_gradient_neighbours_z

```c
extern int N_copy_gradient_neighbours_z(N_gradient_neighbours_z *source, N_gradient_neighbours_z *target)
```

$GISBASE/include/grass/N_pde.h:615  def: ~/dev/gpde/n_gradient.c:544

## N_create_5star

```c
extern N_data_star *N_create_5star(double C, double W, double E, double N, double S, double V)
```

$GISBASE/include/grass/N_pde.h:329  def: ~/dev/gpde/n_les_assemble.c:121

## N_create_7star

```c
extern N_data_star *N_create_7star(double C, double W, double E, double N, double S, double T, double B, double V)
```

$GISBASE/include/grass/N_pde.h:331  def: ~/dev/gpde/n_les_assemble.c:156

## N_create_9star

```c
extern N_data_star *N_create_9star(double C, double W, double E, double N, double S, double NW, double SW, double NE, double SE, double V)
```

$GISBASE/include/grass/N_pde.h:333  def: ~/dev/gpde/n_les_assemble.c:197

## N_create_gradient_2d

```c
extern N_gradient_2d *N_create_gradient_2d(double NC, double SC, double WC, double EC)
```

$GISBASE/include/grass/N_pde.h:581  def: ~/dev/gpde/n_gradient.c:56

## N_create_gradient_3d

```c
extern N_gradient_3d *N_create_gradient_3d(double NC, double SC, double WC, double EC, double TC, double BC)
```

$GISBASE/include/grass/N_pde.h:589  def: ~/dev/gpde/n_gradient.c:181

## N_create_gradient_neighbours_3d

```c
extern N_gradient_neighbours_3d *N_create_gradient_neighbours_3d( N_gradient_neighbours_x *xt, N_gradient_neighbours_x *xc, N_gradient_neighbours_x *xb, N_gradient_neighbours_y *yt, N_gradient_neighbours_y *yc, N_gradient_neighbours_y *yb, N_gradient_neighbours_z *zt, N_gradient_neighbours_z *zb)
```

$GISBASE/include/grass/N_pde.h:630  def: ~/dev/gpde/n_gradient.c:803

## N_define_standard_option

```c
extern struct Option *N_define_standard_option(int opt)
```

$GISBASE/include/grass/N_pde.h:402  def: ~/dev/gpde/n_parse_options.c:39

## N_exp_upwinding

```c
extern double N_exp_upwinding(double sprod, double distance, double D)
```

$GISBASE/include/grass/N_pde.h:422  def: ~/dev/gpde/n_upwind.c:60

## N_free_array_2d

```c
extern void N_free_array_2d(N_array_2d *data_array)
```

$GISBASE/include/grass/N_pde.h:144  def: ~/dev/gpde/n_arrays.c:129

## N_free_array_3d

```c
extern void N_free_array_3d(N_array_3d *data_array)
```

$GISBASE/include/grass/N_pde.h:186  def: ~/dev/gpde/n_arrays.c:771

## N_free_geom_data

```c
extern void N_free_geom_data(N_geom_data *geodata)
```

$GISBASE/include/grass/N_pde.h:119  def: ~/dev/gpde/n_geom.c:46

## N_free_gradient_2d

```c
extern void N_free_gradient_2d(N_gradient_2d *grad)
```

$GISBASE/include/grass/N_pde.h:580  def: ~/dev/gpde/n_gradient.c:38

## N_free_gradient_3d

```c
extern void N_free_gradient_3d(N_gradient_3d *grad)
```

$GISBASE/include/grass/N_pde.h:588  def: ~/dev/gpde/n_gradient.c:161

## N_free_gradient_field_2d

```c
extern void N_free_gradient_field_2d(N_gradient_field_2d *field)
```

$GISBASE/include/grass/N_pde.h:640  def: ~/dev/gpde/n_gradient.c:917

## N_free_gradient_field_3d

```c
extern void N_free_gradient_field_3d(N_gradient_field_3d *field)
```

$GISBASE/include/grass/N_pde.h:654  def: ~/dev/gpde/n_gradient.c:1016

## N_free_gradient_neighbours_2d

```c
extern void N_free_gradient_neighbours_2d(N_gradient_neighbours_2d *grad)
```

$GISBASE/include/grass/N_pde.h:618  def: ~/dev/gpde/n_gradient.c:593

## N_free_gradient_neighbours_3d

```c
extern void N_free_gradient_neighbours_3d(N_gradient_neighbours_3d *grad)
```

$GISBASE/include/grass/N_pde.h:629  def: ~/dev/gpde/n_gradient.c:774

## N_free_gradient_neighbours_x

```c
extern void N_free_gradient_neighbours_x(N_gradient_neighbours_x *grad)
```

$GISBASE/include/grass/N_pde.h:596  def: ~/dev/gpde/n_gradient.c:302

## N_free_gradient_neighbours_y

```c
extern void N_free_gradient_neighbours_y(N_gradient_neighbours_y *grad)
```

$GISBASE/include/grass/N_pde.h:603  def: ~/dev/gpde/n_gradient.c:394

## N_free_gradient_neighbours_z

```c
extern void N_free_gradient_neighbours_z(N_gradient_neighbours_z *grad)
```

$GISBASE/include/grass/N_pde.h:610  def: ~/dev/gpde/n_gradient.c:486

## N_free_les

```c
extern void N_free_les(N_les *les)
```

$GISBASE/include/grass/N_pde.h:90  def: ~/dev/gpde/n_les.c:304

## N_full_upwinding

```c
extern double N_full_upwinding(double sprod, double distance, double D)
```

$GISBASE/include/grass/N_pde.h:421  def: ~/dev/gpde/n_upwind.c:29

## N_get_array_2d_c_value

```c
extern CELL N_get_array_2d_c_value(N_array_2d *array2d, int col, int row)
```

$GISBASE/include/grass/N_pde.h:148  def: ~/dev/gpde/n_arrays.c:311

## N_get_array_2d_d_value

```c
extern DCELL N_get_array_2d_d_value(N_array_2d *array2d, int col, int row)
```

$GISBASE/include/grass/N_pde.h:150  def: ~/dev/gpde/n_arrays.c:377

## N_get_array_2d_f_value

```c
extern FCELL N_get_array_2d_f_value(N_array_2d *array2d, int col, int row)
```

$GISBASE/include/grass/N_pde.h:149  def: ~/dev/gpde/n_arrays.c:344

## N_get_array_2d_type

```c
extern int N_get_array_2d_type(N_array_2d *array2d)
```

$GISBASE/include/grass/N_pde.h:145  def: ~/dev/gpde/n_arrays.c:161

## N_get_array_2d_value

```c
extern void N_get_array_2d_value(N_array_2d *array2d, int col, int row, void *value)
```

$GISBASE/include/grass/N_pde.h:146  def: ~/dev/gpde/n_arrays.c:179

## N_get_array_3d_d_value

```c
extern double N_get_array_3d_d_value(N_array_3d *array3d, int col, int row, int depth)
```

$GISBASE/include/grass/N_pde.h:192  def: ~/dev/gpde/n_arrays.c:976

## N_get_array_3d_f_value

```c
extern float N_get_array_3d_f_value(N_array_3d *array3d, int col, int row, int depth)
```

$GISBASE/include/grass/N_pde.h:190  def: ~/dev/gpde/n_arrays.c:945

## N_get_array_3d_type

```c
extern int N_get_array_3d_type(N_array_3d *array3d)
```

$GISBASE/include/grass/N_pde.h:187  def: ~/dev/gpde/n_arrays.c:800

## N_get_array_3d_value

```c
extern void N_get_array_3d_value(N_array_3d *array3d, int col, int row, int depth, void *value)
```

$GISBASE/include/grass/N_pde.h:188  def: ~/dev/gpde/n_arrays.c:819

## N_get_geom_data_area_of_cell

```c
extern double N_get_geom_data_area_of_cell(N_geom_data *geom, int row)
```

$GISBASE/include/grass/N_pde.h:124  def: ~/dev/gpde/n_geom.c:193

## N_get_gradient_2d

```c
extern N_gradient_2d *N_get_gradient_2d(N_gradient_field_2d *field, N_gradient_2d *gradient, int col, int row)
```

$GISBASE/include/grass/N_pde.h:584  def: ~/dev/gpde/n_gradient.c:111

## N_get_gradient_3d

```c
extern N_gradient_3d *N_get_gradient_3d(N_gradient_field_3d *field, N_gradient_3d *gradient, int col, int row, int depth)
```

$GISBASE/include/grass/N_pde.h:592  def: ~/dev/gpde/n_gradient.c:243

## N_init_geom_data_2d

```c
extern N_geom_data *N_init_geom_data_2d(struct Cell_head *region, N_geom_data *geodata)
```

$GISBASE/include/grass/N_pde.h:122  def: ~/dev/gpde/n_geom.c:114

## N_init_geom_data_3d

```c
extern N_geom_data *N_init_geom_data_3d(RASTER3D_Region *region3d, N_geom_data *geodata)
```

$GISBASE/include/grass/N_pde.h:120  def: ~/dev/gpde/n_geom.c:70

## N_is_array_2d_value_null

```c
extern int N_is_array_2d_value_null(N_array_2d *array2d, int col, int row)
```

$GISBASE/include/grass/N_pde.h:159  def: ~/dev/gpde/n_arrays.c:228

## N_is_array_3d_value_null

```c
extern int N_is_array_3d_value_null(N_array_3d *array3d, int col, int row, int depth)
```

$GISBASE/include/grass/N_pde.h:200  def: ~/dev/gpde/n_arrays.c:870

## N_les_integrate_dirichlet_2d

```c
int N_les_integrate_dirichlet_2d(N_les *les, N_geom_data *geom, N_array_2d *status, N_array_2d *start_val)
```

$GISBASE/include/grass/N_pde.h:378  def: ~/dev/gpde/n_les_assemble.c:790

## N_les_integrate_dirichlet_3d

```c
int N_les_integrate_dirichlet_3d(N_les *les, N_geom_data *geom, N_array_3d *status, N_array_3d *start_val)
```

$GISBASE/include/grass/N_pde.h:380  def: ~/dev/gpde/n_les_assemble.c:1249

## N_les_pivot_create

```c
extern int N_les_pivot_create(N_les *les)
```

$GISBASE/include/grass/N_pde.h:377

## N_math_array_2d

```c
extern N_array_2d *N_math_array_2d(N_array_2d *array1, N_array_2d *array2, N_array_2d *result, int type)
```

$GISBASE/include/grass/N_pde.h:165  def: ~/dev/gpde/n_arrays_calc.c:296

## N_math_array_3d

```c
extern N_array_3d *N_math_array_3d(N_array_3d *array1, N_array_3d *array2, N_array_3d *result, int type)
```

$GISBASE/include/grass/N_pde.h:208  def: ~/dev/gpde/n_arrays_calc.c:720

## N_norm_array_2d

```c
extern double N_norm_array_2d(N_array_2d *array1, N_array_2d *array2, int type)
```

$GISBASE/include/grass/N_pde.h:164  def: ~/dev/gpde/n_arrays_calc.c:139

## N_norm_array_3d

```c
extern double N_norm_array_3d(N_array_3d *array1, N_array_3d *array2, int type)
```

$GISBASE/include/grass/N_pde.h:207  def: ~/dev/gpde/n_arrays_calc.c:553

## N_print_array_2d

```c
extern void N_print_array_2d(N_array_2d *data)
```

$GISBASE/include/grass/N_pde.h:161  def: ~/dev/gpde/n_arrays.c:625

## N_print_array_2d_info

```c
extern void N_print_array_2d_info(N_array_2d *data)
```

$GISBASE/include/grass/N_pde.h:162  def: ~/dev/gpde/n_arrays.c:600

## N_print_array_3d

```c
extern void N_print_array_3d(N_array_3d *data)
```

$GISBASE/include/grass/N_pde.h:204  def: ~/dev/gpde/n_arrays.c:1193

## N_print_array_3d_info

```c
extern void N_print_array_3d_info(N_array_3d *data)
```

$GISBASE/include/grass/N_pde.h:205  def: ~/dev/gpde/n_arrays.c:1167

## N_print_gradient_field_2d_info

```c
extern void N_print_gradient_field_2d_info(N_gradient_field_2d *field)
```

$GISBASE/include/grass/N_pde.h:637  def: ~/dev/gpde/n_gradient.c:958

## N_print_gradient_field_3d_info

```c
extern void N_print_gradient_field_3d_info(N_gradient_field_3d *field)
```

$GISBASE/include/grass/N_pde.h:650  def: ~/dev/gpde/n_gradient.c:1059

## N_print_les

```c
extern void N_print_les(N_les *les)
```

$GISBASE/include/grass/N_pde.h:89  def: ~/dev/gpde/n_les.c:254

## N_put_array_2d_c_value

```c
extern void N_put_array_2d_c_value(N_array_2d *array2d, int col, int row, CELL value)
```

$GISBASE/include/grass/N_pde.h:153  def: ~/dev/gpde/n_arrays.c:513

## N_put_array_2d_d_value

```c
extern void N_put_array_2d_d_value(N_array_2d *array2d, int col, int row, DCELL value)
```

$GISBASE/include/grass/N_pde.h:157  def: ~/dev/gpde/n_arrays.c:573

## N_put_array_2d_f_value

```c
extern void N_put_array_2d_f_value(N_array_2d *array2d, int col, int row, FCELL value)
```

$GISBASE/include/grass/N_pde.h:155  def: ~/dev/gpde/n_arrays.c:543

## N_put_array_2d_value

```c
extern void N_put_array_2d_value(N_array_2d *array2d, int col, int row, char *value)
```

$GISBASE/include/grass/N_pde.h:151  def: ~/dev/gpde/n_arrays.c:409

## N_put_array_2d_value_null

```c
extern void N_put_array_2d_value_null(N_array_2d *array2d, int col, int row)
```

$GISBASE/include/grass/N_pde.h:160  def: ~/dev/gpde/n_arrays.c:456

## N_put_array_3d_d_value

```c
extern void N_put_array_3d_d_value(N_array_3d *array3d, int col, int row, int depth, double value)
```

$GISBASE/include/grass/N_pde.h:198  def: ~/dev/gpde/n_arrays.c:1145

## N_put_array_3d_f_value

```c
extern void N_put_array_3d_f_value(N_array_3d *array3d, int col, int row, int depth, float value)
```

$GISBASE/include/grass/N_pde.h:196  def: ~/dev/gpde/n_arrays.c:1118

## N_put_array_3d_value

```c
extern void N_put_array_3d_value(N_array_3d *array3d, int col, int row, int depth, char *value)
```

$GISBASE/include/grass/N_pde.h:194  def: ~/dev/gpde/n_arrays.c:1007

## N_put_array_3d_value_null

```c
extern void N_put_array_3d_value_null(N_array_3d *array3d, int col, int row, int depth)
```

$GISBASE/include/grass/N_pde.h:202  def: ~/dev/gpde/n_arrays.c:1057

## N_read_rast3d_to_array_3d

```c
extern N_array_3d *N_read_rast3d_to_array_3d(char *name, N_array_3d *array, int mask)
```

$GISBASE/include/grass/N_pde.h:211  def: ~/dev/gpde/n_arrays_io.c:250

## N_read_rast_to_array_2d

```c
extern N_array_2d *N_read_rast_to_array_2d(char *name, N_array_2d *array)
```

$GISBASE/include/grass/N_pde.h:168  def: ~/dev/gpde/n_arrays_io.c:41

## N_set_les_callback_2d_func

```c
extern void N_set_les_callback_2d_func( N_les_callback_2d *data, N_data_star *(*callback_func_2d)(void *, N_geom_data *, int, int))
```

callback structure for 2d matrix assembling

$GISBASE/include/grass/N_pde.h:320  def: ~/dev/gpde/n_les_assemble.c:357

## N_set_les_callback_3d_func

```c
extern void N_set_les_callback_3d_func( N_les_callback_3d *data, N_data_star *(*callback_func_3d)(void *, N_geom_data *, int, int, int))
```

callback structure for 2d matrix assembling

$GISBASE/include/grass/N_pde.h:317  def: ~/dev/gpde/n_les_assemble.c:338

## N_write_array_2d_to_rast

```c
extern void N_write_array_2d_to_rast(N_array_2d *array, char *name)
```

$GISBASE/include/grass/N_pde.h:169  def: ~/dev/gpde/n_arrays_io.c:169

## N_write_array_3d_to_rast3d

```c
extern void N_write_array_3d_to_rast3d(N_array_3d *array, char *name, int mask)
```

$GISBASE/include/grass/N_pde.h:213  def: ~/dev/gpde/n_arrays_io.c:378

