# lib/linalg (lib/la) - `defs/la.h`

35 documented prototypes. Header: `$GISBASE/include/grass/defs/la.h`.

## G__matrix_add

```c
mat_struct *G__matrix_add(mat_struct *, mat_struct *, const double, const double)
```

$GISBASE/include/grass/defs/la.h:13  def: ~/dev/gmath/la.c:278

## G_matrix_LU_solve

```c
int G_matrix_LU_solve(const mat_struct *, mat_struct **, const mat_struct *, mat_type)
```

$GISBASE/include/grass/defs/la.h:17  def: ~/dev/gmath/la.c:464

## G_matrix_add

```c
mat_struct *G_matrix_add(mat_struct *, mat_struct *)
```

$GISBASE/include/grass/defs/la.h:10  def: ~/dev/gmath/la.c:181

## G_matrix_copy

```c
mat_struct *G_matrix_copy(const mat_struct *)
```

$GISBASE/include/grass/defs/la.h:9  def: ~/dev/gmath/la.c:149

## G_matrix_eigen_sort

```c
int G_matrix_eigen_sort(vec_struct *, mat_struct *)
```

$GISBASE/include/grass/defs/la.h:49  def: ~/dev/gmath/la.c:1568

## G_matrix_free

```c
void G_matrix_free(mat_struct *)
```

$GISBASE/include/grass/defs/la.h:20  def: ~/dev/gmath/la.c:637

## G_matrix_get_element

```c
double G_matrix_get_element(mat_struct *, int, int)
```

$GISBASE/include/grass/defs/la.h:23  def: ~/dev/gmath/la.c:724

## G_matrix_init

```c
mat_struct *G_matrix_init(int, int, int)
```

$GISBASE/include/grass/defs/la.h:6  def: ~/dev/gmath/la.c:66

## G_matrix_inverse

```c
mat_struct *G_matrix_inverse(mat_struct *)
```

$GISBASE/include/grass/defs/la.h:19  def: ~/dev/gmath/la.c:584

## G_matrix_print

```c
void G_matrix_print(mat_struct *)
```

$GISBASE/include/grass/defs/la.h:21  def: ~/dev/gmath/la.c:655

## G_matrix_product

```c
mat_struct *G_matrix_product(mat_struct *, mat_struct *)
```

$GISBASE/include/grass/defs/la.h:15  def: ~/dev/gmath/la.c:350

## G_matrix_read

```c
int G_matrix_read(FILE *, mat_struct *)
```

$GISBASE/include/grass/defs/la.h:47  def: ~/dev/gmath/la.c:1466

## G_matrix_resize

```c
mat_struct *G_matrix_resize(mat_struct *, int, int)
```

$GISBASE/include/grass/defs/la.h:51  def: ~/dev/gmath/la.c:1518

## G_matrix_scalar_mul

```c
mat_struct *G_matrix_scalar_mul(double, mat_struct *, mat_struct *)
```

$GISBASE/include/grass/defs/la.h:50  def: ~/dev/gmath/la.c:216

## G_matrix_scale

```c
mat_struct *G_matrix_scale(mat_struct *, const double)
```

$GISBASE/include/grass/defs/la.h:12  def: ~/dev/gmath/la.c:258

## G_matrix_set

```c
int G_matrix_set(mat_struct *, int, int, int)
```

$GISBASE/include/grass/defs/la.h:8  def: ~/dev/gmath/la.c:120

## G_matrix_set_element

```c
int G_matrix_set_element(mat_struct *, int, int, double)
```

$GISBASE/include/grass/defs/la.h:22  def: ~/dev/gmath/la.c:693

## G_matrix_stdin

```c
int G_matrix_stdin(mat_struct *)
```

$GISBASE/include/grass/defs/la.h:48  def: ~/dev/gmath/la.c:1552

## G_matrix_subtract

```c
mat_struct *G_matrix_subtract(mat_struct *, mat_struct *)
```

$GISBASE/include/grass/defs/la.h:11  def: ~/dev/gmath/la.c:198

## G_matrix_transpose

```c
mat_struct *G_matrix_transpose(mat_struct *)
```

$GISBASE/include/grass/defs/la.h:16  def: ~/dev/gmath/la.c:398

## G_matrix_zero

```c
int G_matrix_zero(mat_struct *)
```

$GISBASE/include/grass/defs/la.h:7  def: ~/dev/gmath/la.c:96

## G_matvect_extract_vector

```c
int G_matvect_extract_vector(mat_struct *, vtype, int)
```

$GISBASE/include/grass/defs/la.h:30  def: ~/dev/gmath/la.c:825

## G_matvect_get_column

```c
vec_struct *G_matvect_get_column(mat_struct *, int)
```

$GISBASE/include/grass/defs/la.h:27  def: ~/dev/gmath/la.c:745

## G_matvect_get_row

```c
vec_struct *G_matvect_get_row(mat_struct *, int)
```

$GISBASE/include/grass/defs/la.h:28  def: ~/dev/gmath/la.c:784

## G_matvect_product

```c
vec_struct *G_matvect_product(mat_struct *, vec_struct *, vec_struct *)
```

$GISBASE/include/grass/defs/la.h:29  def: ~/dev/gmath/la.c:894

## G_matvect_retrieve_matrix

```c
int G_matvect_retrieve_matrix(vec_struct *)
```

$GISBASE/include/grass/defs/la.h:31  def: ~/dev/gmath/la.c:870

## G_vector_copy

```c
vec_struct *G_vector_copy(const vec_struct *, int)
```

$GISBASE/include/grass/defs/la.h:39  def: ~/dev/gmath/la.c:1355

## G_vector_free

```c
void G_vector_free(vec_struct *)
```

$GISBASE/include/grass/defs/la.h:44  def: ~/dev/gmath/la.c:991

## G_vector_init

```c
vec_struct *G_vector_init(int, int, vtype)
```

$GISBASE/include/grass/defs/la.h:35  def: ~/dev/gmath/la.c:947

## G_vector_norm1

```c
double G_vector_norm1(vec_struct *)
```

$GISBASE/include/grass/defs/la.h:46  def: ~/dev/gmath/la.c:1250

## G_vector_norm_euclid

```c
double G_vector_norm_euclid(vec_struct *)
```

$GISBASE/include/grass/defs/la.h:37  def: ~/dev/gmath/la.c:1135

## G_vector_norm_maxval

```c
double G_vector_norm_maxval(vec_struct *, int)
```

$GISBASE/include/grass/defs/la.h:38  def: ~/dev/gmath/la.c:1180

## G_vector_product

```c
vec_struct *G_vector_product(vec_struct *, vec_struct *, vec_struct *)
```

$GISBASE/include/grass/defs/la.h:40  def: ~/dev/gmath/la.c:1288

## G_vector_set

```c
int G_vector_set(vec_struct *, int, int, vtype, int)
```

$GISBASE/include/grass/defs/la.h:36  def: ~/dev/gmath/la.c:1087

## G_vector_sub

```c
vec_struct *G_vector_sub(vec_struct *, vec_struct *, vec_struct *)
```

$GISBASE/include/grass/defs/la.h:45  def: ~/dev/gmath/la.c:1013

