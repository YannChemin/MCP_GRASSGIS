# lib/gmath - `defs/gmath.h`

123 documented prototypes. Header: `$GISBASE/include/grass/defs/gmath.h`.

## G_alloc_fmatrix

```c
float **G_alloc_fmatrix(int, int)
```

$GISBASE/include/grass/defs/gmath.h:8  def: ~/dev/gmath/dalloc.c:95

## G_alloc_fvector

```c
float *G_alloc_fvector(size_t)
```

$GISBASE/include/grass/defs/gmath.h:7  def: ~/dev/gmath/dalloc.c:78

## G_alloc_imatrix

```c
int **G_alloc_imatrix(int, int)
```

$GISBASE/include/grass/defs/gmath.h:16  def: ~/dev/gmath/ialloc.c:55

## G_alloc_ivector

```c
int *G_alloc_ivector(size_t)
```

$GISBASE/include/grass/defs/gmath.h:15  def: ~/dev/gmath/ialloc.c:38

## G_alloc_matrix

```c
double **G_alloc_matrix(int, int)
```

$GISBASE/include/grass/defs/gmath.h:6  def: ~/dev/gmath/dalloc.c:55

## G_alloc_vector

```c
double *G_alloc_vector(size_t)
```

$GISBASE/include/grass/defs/gmath.h:5  def: ~/dev/gmath/dalloc.c:38

## G_free_fmatrix

```c
void G_free_fmatrix(float **)
```

$GISBASE/include/grass/defs/gmath.h:12  def: ~/dev/gmath/dalloc.c:173

## G_free_fvector

```c
void G_free_fvector(float *)
```

$GISBASE/include/grass/defs/gmath.h:11  def: ~/dev/gmath/dalloc.c:136

## G_free_imatrix

```c
void G_free_imatrix(int **)
```

$GISBASE/include/grass/defs/gmath.h:18  def: ~/dev/gmath/ialloc.c:96

## G_free_ivector

```c
void G_free_ivector(int *)
```

$GISBASE/include/grass/defs/gmath.h:17  def: ~/dev/gmath/ialloc.c:78

## G_free_matrix

```c
void G_free_matrix(double **)
```

$GISBASE/include/grass/defs/gmath.h:10  def: ~/dev/gmath/dalloc.c:154

## G_free_vector

```c
void G_free_vector(double *)
```

$GISBASE/include/grass/defs/gmath.h:9  def: ~/dev/gmath/dalloc.c:118

## G_lubksb

```c
extern void G_lubksb(double **a, int n, int *indx, double b[])
```

$GISBASE/include/grass/defs/gmath.h:51  def: ~/dev/gmath/lu.c:98

## G_ludcmp

```c
extern int G_ludcmp(double **, int, int *, double *)
```

$GISBASE/include/grass/defs/gmath.h:50  def: ~/dev/gmath/lu.c:17

## G_math_A_to_Asp

```c
extern G_math_spvector **G_math_A_to_Asp(double **, int, double)
```

$GISBASE/include/grass/defs/gmath.h:87  def: ~/dev/gmath/sparse_matrix.c:257

## G_math_Asp_to_A

```c
extern double **G_math_Asp_to_A(G_math_spvector **, int)
```

$GISBASE/include/grass/defs/gmath.h:88  def: ~/dev/gmath/sparse_matrix.c:178

## G_math_Asp_to_sband_matrix

```c
extern double **G_math_Asp_to_sband_matrix(G_math_spvector **, int, int)
```

$GISBASE/include/grass/defs/gmath.h:89  def: ~/dev/gmath/sparse_matrix.c:221

## G_math_Ax_sband

```c
extern void G_math_Ax_sband(double **A, double *x, double *y, int rows, int bandwidth)
```

$GISBASE/include/grass/defs/gmath.h:98  def: ~/dev/gmath/symmetric_band_matrix.c:123

## G_math_Ax_sparse

```c
extern void G_math_Ax_sparse(G_math_spvector **, double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:93  def: ~/dev/gmath/sparse_matrix.c:366

## G_math_add_spvector

```c
extern int G_math_add_spvector(G_math_spvector **, G_math_spvector *, int)
```

$GISBASE/include/grass/defs/gmath.h:86  def: ~/dev/gmath/sparse_matrix.c:32

## G_math_alloc_spmatrix

```c
extern G_math_spvector **G_math_alloc_spmatrix(int)
```

$GISBASE/include/grass/defs/gmath.h:83  def: ~/dev/gmath/sparse_matrix.c:56

## G_math_alloc_spvector

```c
extern G_math_spvector *G_math_alloc_spvector(int)
```

$GISBASE/include/grass/defs/gmath.h:82  def: ~/dev/gmath/sparse_matrix.c:74

## G_math_backward_substitution

```c
extern void G_math_backward_substitution(double **, double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:135  def: ~/dev/gmath/solvers_direct.c:283

## G_math_cholesky_decomposition

```c
extern int G_math_cholesky_decomposition(double **, int, int)
```

$GISBASE/include/grass/defs/gmath.h:133  def: ~/dev/gmath/solvers_direct.c:214

## G_math_cholesky_sband_decomposition

```c
extern void G_math_cholesky_sband_decomposition(double **, double **, int, int)
```

$GISBASE/include/grass/defs/gmath.h:134  def: ~/dev/gmath/solvers_direct_cholesky_band.c:18

## G_math_cholesky_sband_substitution

```c
extern void G_math_cholesky_sband_substitution(double **, double *, double *, int, int)
```

$GISBASE/include/grass/defs/gmath.h:137  def: ~/dev/gmath/solvers_direct_cholesky_band.c:94

## G_math_complex_mult

```c
extern int G_math_complex_mult(double *v1[2], int size1, double *v2[2], int size2, double *v3[2], int size3)
```

$GISBASE/include/grass/defs/gmath.h:46  def: ~/dev/gmath/mult.c:22

## G_math_d_AB

```c
extern void G_math_d_AB(double **, double **, double **, int, int, int)
```

$GISBASE/include/grass/defs/gmath.h:196  def: ~/dev/gmath/blas_level_3.c:169

## G_math_d_A_T

```c
extern int G_math_d_A_T(double **A, int rows)
```

$GISBASE/include/grass/defs/gmath.h:190  def: ~/dev/gmath/blas_level_2.c:338

## G_math_d_Ax

```c
extern void G_math_d_Ax(double **, double *, double *, int, int)
```

$GISBASE/include/grass/defs/gmath.h:182  def: ~/dev/gmath/blas_level_2.c:43

## G_math_d_aA_B

```c
extern void G_math_d_aA_B(double **, double **, double, double **, int, int)
```

$GISBASE/include/grass/defs/gmath.h:194  def: ~/dev/gmath/blas_level_3.c:46

## G_math_d_aAx_by

```c
extern void G_math_d_aAx_by(double **, double *, double *, double, double, double *, int, int)
```

$GISBASE/include/grass/defs/gmath.h:186  def: ~/dev/gmath/blas_level_2.c:179

## G_math_d_asum_norm

```c
extern void G_math_d_asum_norm(double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:144  def: ~/dev/gmath/blas_level_1.c:108

## G_math_d_ax_by

```c
extern void G_math_d_ax_by(double *, double *, double *, double, double, int)
```

$GISBASE/include/grass/defs/gmath.h:147  def: ~/dev/gmath/blas_level_1.c:170

## G_math_d_copy

```c
extern void G_math_d_copy(double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:148  def: ~/dev/gmath/blas_level_1.c:234

## G_math_d_euclid_norm

```c
extern void G_math_d_euclid_norm(double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:145  def: ~/dev/gmath/blas_level_1.c:76

## G_math_d_max_norm

```c
extern void G_math_d_max_norm(double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:146  def: ~/dev/gmath/blas_level_1.c:138

## G_math_d_x_dot_y

```c
extern void G_math_d_x_dot_y(double *, double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:143  def: ~/dev/gmath/blas_level_1.c:44

## G_math_d_x_dyad_y

```c
extern void G_math_d_x_dyad_y(double *, double *, double **, int, int)
```

$GISBASE/include/grass/defs/gmath.h:184  def: ~/dev/gmath/blas_level_2.c:113

## G_math_dasum

```c
extern double G_math_dasum(double *, int)
```

$GISBASE/include/grass/defs/gmath.h:169  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:120

## G_math_daxpy

```c
extern void G_math_daxpy(double *, double *, double, int)
```

$GISBASE/include/grass/defs/gmath.h:178  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:222

## G_math_dcopy

```c
extern void G_math_dcopy(double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:176  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:194

## G_math_ddot

```c
extern double G_math_ddot(double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:165  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:43

## G_math_dnrm2

```c
extern double G_math_dnrm2(double *, int)
```

$GISBASE/include/grass/defs/gmath.h:168  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:95

## G_math_dscal

```c
extern void G_math_dscal(double *, double, int)
```

$GISBASE/include/grass/defs/gmath.h:174  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:171

## G_math_egvorder

```c
extern int G_math_egvorder(double *, double **, long)
```

$GISBASE/include/grass/defs/gmath.h:43  def: ~/dev/gmath/eigen_tools.c:8

## G_math_eigen

```c
extern void G_math_eigen(double **, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:68  def: ~/dev/gmath/ccmath_grass_wrapper.c:303

## G_math_eigval

```c
extern void G_math_eigval(double **, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:67  def: ~/dev/gmath/ccmath_grass_wrapper.c:281

## G_math_evmax

```c
extern double G_math_evmax(double **, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:69  def: ~/dev/gmath/ccmath_grass_wrapper.c:319

## G_math_f_AB

```c
extern void G_math_f_AB(float **, float **, float **, int, int, int)
```

$GISBASE/include/grass/defs/gmath.h:197  def: ~/dev/gmath/blas_level_3.c:211

## G_math_f_A_T

```c
extern int G_math_f_A_T(float **A, int rows)
```

$GISBASE/include/grass/defs/gmath.h:191  def: ~/dev/gmath/blas_level_2.c:371

## G_math_f_Ax

```c
extern void G_math_f_Ax(float **, float *, float *, int, int)
```

$GISBASE/include/grass/defs/gmath.h:183  def: ~/dev/gmath/blas_level_2.c:78

## G_math_f_aA_B

```c
extern void G_math_f_aA_B(float **, float **, float, float **, int, int)
```

$GISBASE/include/grass/defs/gmath.h:195  def: ~/dev/gmath/blas_level_3.c:109

## G_math_f_aAx_by

```c
extern void G_math_f_aAx_by(float **, float *, float *, float, float, float *, int, int)
```

$GISBASE/include/grass/defs/gmath.h:188  def: ~/dev/gmath/blas_level_2.c:262

## G_math_f_asum_norm

```c
extern void G_math_f_asum_norm(float *, float *, int)
```

$GISBASE/include/grass/defs/gmath.h:151  def: ~/dev/gmath/blas_level_1.c:325

## G_math_f_ax_by

```c
extern void G_math_f_ax_by(float *, float *, float *, float, float, int)
```

$GISBASE/include/grass/defs/gmath.h:154  def: ~/dev/gmath/blas_level_1.c:387

## G_math_f_copy

```c
extern void G_math_f_copy(float *, float *, int)
```

$GISBASE/include/grass/defs/gmath.h:155  def: ~/dev/gmath/blas_level_1.c:450

## G_math_f_euclid_norm

```c
extern void G_math_f_euclid_norm(float *, float *, int)
```

$GISBASE/include/grass/defs/gmath.h:152  def: ~/dev/gmath/blas_level_1.c:293

## G_math_f_max_norm

```c
extern void G_math_f_max_norm(float *, float *, int)
```

$GISBASE/include/grass/defs/gmath.h:153  def: ~/dev/gmath/blas_level_1.c:355

## G_math_f_x_dot_y

```c
extern void G_math_f_x_dot_y(float *, float *, float *, int)
```

$GISBASE/include/grass/defs/gmath.h:150  def: ~/dev/gmath/blas_level_1.c:261

## G_math_f_x_dyad_y

```c
extern void G_math_f_x_dyad_y(float *, float *, float **, int, int)
```

$GISBASE/include/grass/defs/gmath.h:185  def: ~/dev/gmath/blas_level_2.c:144

## G_math_findzc

```c
extern int G_math_findzc(double conv[], int size, double zc[], double thresh, int num_orients)
```

$GISBASE/include/grass/defs/gmath.h:54  def: ~/dev/gmath/findzc.c:52

## G_math_forward_substitution

```c
extern void G_math_forward_substitution(double **, double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:136  def: ~/dev/gmath/solvers_direct.c:307

## G_math_free_spmatrix

```c
extern void G_math_free_spmatrix(G_math_spvector **, int)
```

$GISBASE/include/grass/defs/gmath.h:84  def: ~/dev/gmath/sparse_matrix.c:119

## G_math_free_spvector

```c
extern void G_math_free_spvector(G_math_spvector *)
```

$GISBASE/include/grass/defs/gmath.h:85  def: ~/dev/gmath/sparse_matrix.c:96

## G_math_gauss_elimination

```c
extern void G_math_gauss_elimination(double **, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:131  def: ~/dev/gmath/solvers_direct.c:150

## G_math_i_asum_norm

```c
extern void G_math_i_asum_norm(int *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:158  def: ~/dev/gmath/blas_level_1.c:541

## G_math_i_ax_by

```c
extern void G_math_i_ax_by(int *, int *, int *, int, int, int)
```

$GISBASE/include/grass/defs/gmath.h:161  def: ~/dev/gmath/blas_level_1.c:603

## G_math_i_copy

```c
extern void G_math_i_copy(int *, int *, int)
```

$GISBASE/include/grass/defs/gmath.h:162  def: ~/dev/gmath/blas_level_1.c:666

## G_math_i_euclid_norm

```c
extern void G_math_i_euclid_norm(int *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:159  def: ~/dev/gmath/blas_level_1.c:509

## G_math_i_max_norm

```c
extern void G_math_i_max_norm(int *, int *, int)
```

$GISBASE/include/grass/defs/gmath.h:160  def: ~/dev/gmath/blas_level_1.c:571

## G_math_i_x_dot_y

```c
extern void G_math_i_x_dot_y(int *, int *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:157  def: ~/dev/gmath/blas_level_1.c:477

## G_math_idamax

```c
extern double G_math_idamax(double *, int)
```

$GISBASE/include/grass/defs/gmath.h:170  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:145

## G_math_isamax

```c
extern float G_math_isamax(float *, int)
```

$GISBASE/include/grass/defs/gmath.h:173  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:328

## G_math_lu_decomposition

```c
extern void G_math_lu_decomposition(double **, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:132  def: ~/dev/gmath/solvers_direct.c:183

## G_math_matrix_to_sband_matrix

```c
extern double **G_math_matrix_to_sband_matrix(double **, int, int)
```

$GISBASE/include/grass/defs/gmath.h:96  def: ~/dev/gmath/symmetric_band_matrix.c:34

## G_math_max_pow2

```c
extern long G_math_max_pow2(long n)
```

$GISBASE/include/grass/defs/gmath.h:28  def: ~/dev/gmath/max_pow2.c:14

## G_math_min_pow2

```c
extern long G_math_min_pow2(long n)
```

$GISBASE/include/grass/defs/gmath.h:29  def: ~/dev/gmath/max_pow2.c:40

## G_math_minv

```c
extern int G_math_minv(double **, int)
```

$GISBASE/include/grass/defs/gmath.h:64  def: ~/dev/gmath/ccmath_grass_wrapper.c:236

## G_math_print_spmatrix

```c
extern void G_math_print_spmatrix(G_math_spvector **, int)
```

$GISBASE/include/grass/defs/gmath.h:92  def: ~/dev/gmath/sparse_matrix.c:144

## G_math_psinv

```c
extern int G_math_psinv(double **, int)
```

$GISBASE/include/grass/defs/gmath.h:65  def: ~/dev/gmath/ccmath_grass_wrapper.c:249

## G_math_rand

```c
extern float G_math_rand(void)
```

$GISBASE/include/grass/defs/gmath.h:34  def: ~/dev/gmath/rand1.c:15

## G_math_rand_gauss

```c
extern double G_math_rand_gauss(double)
```

$GISBASE/include/grass/defs/gmath.h:25  def: ~/dev/gmath/gauss.c:15

## G_math_ruinv

```c
extern int G_math_ruinv(double **, int)
```

$GISBASE/include/grass/defs/gmath.h:66  def: ~/dev/gmath/ccmath_grass_wrapper.c:261

## G_math_sasum

```c
extern float G_math_sasum(float *, int)
```

$GISBASE/include/grass/defs/gmath.h:172  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:303

## G_math_saxpy

```c
extern void G_math_saxpy(float *, float *, float, int)
```

$GISBASE/include/grass/defs/gmath.h:179  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:406

## G_math_sband_matrix_to_Asp

```c
extern G_math_spvector **G_math_sband_matrix_to_Asp(double **, int, int, double)
```

$GISBASE/include/grass/defs/gmath.h:90  def: ~/dev/gmath/sparse_matrix.c:306

## G_math_sband_matrix_to_matrix

```c
extern double **G_math_sband_matrix_to_matrix(double **, int, int)
```

$GISBASE/include/grass/defs/gmath.h:97  def: ~/dev/gmath/symmetric_band_matrix.c:80

## G_math_scopy

```c
extern void G_math_scopy(float *, float *, int)
```

$GISBASE/include/grass/defs/gmath.h:177  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:378

## G_math_sdot

```c
extern float G_math_sdot(float *, float *, int)
```

$GISBASE/include/grass/defs/gmath.h:166  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:253

## G_math_sdsdot

```c
extern float G_math_sdsdot(float *, float *, float, int)
```

$GISBASE/include/grass/defs/gmath.h:167  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:70

## G_math_snrm2

```c
extern float G_math_snrm2(float *, int)
```

$GISBASE/include/grass/defs/gmath.h:171  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:278

## G_math_solv

```c
extern int G_math_solv(double **, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:60  def: ~/dev/gmath/ccmath_grass_wrapper.c:181

## G_math_solver_bicgstab

```c
extern int G_math_solver_bicgstab(double **, double *, double *, int, int, double)
```

$GISBASE/include/grass/defs/gmath.h:117  def: ~/dev/gmath/solvers_krylov.c:547

## G_math_solver_cg

```c
extern int G_math_solver_cg(double **, double *, double *, int, int, double)
```

$GISBASE/include/grass/defs/gmath.h:114  def: ~/dev/gmath/solvers_krylov.c:316

## G_math_solver_cg_sband

```c
extern int G_math_solver_cg_sband(double **, double *, double *, int, int, int, double)
```

$GISBASE/include/grass/defs/gmath.h:115  def: ~/dev/gmath/solvers_krylov.c:347

## G_math_solver_cholesky

```c
extern int G_math_solver_cholesky(double **, double *, double *, int, int)
```

$GISBASE/include/grass/defs/gmath.h:104  def: ~/dev/gmath/solvers_direct.c:121

## G_math_solver_cholesky_sband

```c
extern void G_math_solver_cholesky_sband(double **, double *, double *, int, int)
```

$GISBASE/include/grass/defs/gmath.h:105  def: ~/dev/gmath/solvers_direct_cholesky_band.c:65

## G_math_solver_gauss

```c
extern int G_math_solver_gauss(double **, double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:102  def: ~/dev/gmath/solvers_direct.c:39

## G_math_solver_gs

```c
extern int G_math_solver_gs(double **, double *, double *, int, int, double, double)
```

$GISBASE/include/grass/defs/gmath.h:109  def: ~/dev/gmath/solvers_classic_iter.c:254

## G_math_solver_jacobi

```c
extern int G_math_solver_jacobi(double **, double *, double *, int, int, double, double)
```

$GISBASE/include/grass/defs/gmath.h:107  def: ~/dev/gmath/solvers_classic_iter.c:195

## G_math_solver_lu

```c
extern int G_math_solver_lu(double **, double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:103  def: ~/dev/gmath/solvers_direct.c:63

## G_math_solver_pcg

```c
extern int G_math_solver_pcg(double **, double *, double *, int, int, double, int)
```

$GISBASE/include/grass/defs/gmath.h:112  def: ~/dev/gmath/solvers_krylov.c:62

## G_math_solver_sparse_bicgstab

```c
extern int G_math_solver_sparse_bicgstab(G_math_spvector **, double *, double *, int, int, double)
```

$GISBASE/include/grass/defs/gmath.h:127  def: ~/dev/gmath/solvers_krylov.c:577

## G_math_solver_sparse_cg

```c
extern int G_math_solver_sparse_cg(G_math_spvector **, double *, double *, int, int, double)
```

$GISBASE/include/grass/defs/gmath.h:125  def: ~/dev/gmath/solvers_krylov.c:377

## G_math_solver_sparse_gs

```c
extern int G_math_solver_sparse_gs(G_math_spvector **, double *, double *, int, int, double, double)
```

$GISBASE/include/grass/defs/gmath.h:121  def: ~/dev/gmath/solvers_classic_iter.c:119

## G_math_solver_sparse_jacobi

```c
extern int G_math_solver_sparse_jacobi(G_math_spvector **, double *, double *, int, int, double, double)
```

$GISBASE/include/grass/defs/gmath.h:119  def: ~/dev/gmath/solvers_classic_iter.c:45

## G_math_solver_sparse_pcg

```c
extern int G_math_solver_sparse_pcg(G_math_spvector **, double *, double *, int, int, double, int)
```

$GISBASE/include/grass/defs/gmath.h:123  def: ~/dev/gmath/solvers_krylov.c:130

## G_math_solvps

```c
extern int G_math_solvps(double **, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:61  def: ~/dev/gmath/ccmath_grass_wrapper.c:194

## G_math_solvru

```c
extern int G_math_solvru(double **, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:63  def: ~/dev/gmath/ccmath_grass_wrapper.c:224

## G_math_solvtd

```c
extern void G_math_solvtd(double *, double *, double *, double *, int)
```

$GISBASE/include/grass/defs/gmath.h:62  def: ~/dev/gmath/ccmath_grass_wrapper.c:210

## G_math_srand

```c
extern void G_math_srand(int)
```

$GISBASE/include/grass/defs/gmath.h:32  def: ~/dev/gmath/rand1.c:25

## G_math_srand_auto

```c
extern int G_math_srand_auto(void)
```

$GISBASE/include/grass/defs/gmath.h:33  def: ~/dev/gmath/rand1.c:35

## G_math_sscal

```c
extern void G_math_sscal(float *, float, int)
```

$GISBASE/include/grass/defs/gmath.h:175  def: ~/dev/gmath/CBLAS_wrapper_blas_level_1.c:354

## G_math_sv2uv

```c
extern int G_math_sv2uv(double *, double **, double **, int, double **, int)
```

$GISBASE/include/grass/defs/gmath.h:73  def: ~/dev/gmath/ccmath_grass_wrapper.c:444

## G_math_sv2val

```c
extern int G_math_sv2val(double *, double **, int, int)
```

$GISBASE/include/grass/defs/gmath.h:71  def: ~/dev/gmath/ccmath_grass_wrapper.c:413

## G_math_svdu1v

```c
extern int G_math_svdu1v(double *, double **, int, double **, int)
```

$GISBASE/include/grass/defs/gmath.h:74  def: ~/dev/gmath/ccmath_grass_wrapper.c:464

## G_math_svduv

```c
extern int G_math_svduv(double *, double **, double **, int, double **, int)
```

$GISBASE/include/grass/defs/gmath.h:72  def: ~/dev/gmath/ccmath_grass_wrapper.c:428

## G_math_svdval

```c
extern int G_math_svdval(double *, double **, int, int)
```

$GISBASE/include/grass/defs/gmath.h:70  def: ~/dev/gmath/ccmath_grass_wrapper.c:398

## del2g

```c
extern int del2g(double *[2], int, double)
```

$GISBASE/include/grass/defs/gmath.h:37  def: ~/dev/gmath/del2g.c:42

## fft

```c
extern int fft(int, double *[2], int, int, int)
```

$GISBASE/include/grass/defs/gmath.h:21  def: ~/dev/gmath/fft.c:120

## fft2

```c
extern int fft2(int, double (*)[2], int, int, int)
```

$GISBASE/include/grass/defs/gmath.h:22  def: ~/dev/gmath/fft.c:64

## getg

```c
extern int getg(double, double *[2], int)
```

$GISBASE/include/grass/defs/gmath.h:40  def: ~/dev/gmath/getg.c:15

