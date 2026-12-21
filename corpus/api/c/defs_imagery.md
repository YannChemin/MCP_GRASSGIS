# lib/imagery - `defs/imagery.h`

137 documented prototypes. Header: `$GISBASE/include/grass/defs/imagery.h`.

## I_AllocClassData

```c
struct ClassData *I_AllocClassData(struct SigSet *, struct ClassSig *, int)
```

$GISBASE/include/grass/defs/imagery.h:182  def: ~/dev/imagery/sigset.c:43

## I_GetClassTitle

```c
const char *I_GetClassTitle(const struct ClassSig *)
```

$GISBASE/include/grass/defs/imagery.h:190  def: ~/dev/imagery/sigset.c:386

## I_GetSigTitle

```c
const char *I_GetSigTitle(const struct SigSet *)
```

$GISBASE/include/grass/defs/imagery.h:188  def: ~/dev/imagery/sigset.c:367

## I_InitSigSet

```c
int I_InitSigSet(struct SigSet *, int)
```

$GISBASE/include/grass/defs/imagery.h:183  def: ~/dev/imagery/sigset.c:64

## I_NewClassSig

```c
struct ClassSig *I_NewClassSig(struct SigSet *)
```

$GISBASE/include/grass/defs/imagery.h:184  def: ~/dev/imagery/sigset.c:77

## I_NewSubSig

```c
struct SubSig *I_NewSubSig(struct SigSet *, struct ClassSig *)
```

$GISBASE/include/grass/defs/imagery.h:185  def: ~/dev/imagery/sigset.c:96

## I_SetClassTitle

```c
int I_SetClassTitle(struct ClassSig *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:189  def: ~/dev/imagery/sigset.c:375

## I_SetSigTitle

```c
int I_SetSigTitle(struct SigSet *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:187  def: ~/dev/imagery/sigset.c:356

## I_SigSetNClasses

```c
int I_SigSetNClasses(struct SigSet *)
```

$GISBASE/include/grass/defs/imagery.h:181  def: ~/dev/imagery/sigset.c:32

## I_SortSigSetBySemanticLabel

```c
char **I_SortSigSetBySemanticLabel(struct SigSet *, const struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:192  def: ~/dev/imagery/sigset.c:476

## I_WriteSigSet

```c
int I_WriteSigSet(FILE *, const struct SigSet *)
```

$GISBASE/include/grass/defs/imagery.h:191  def: ~/dev/imagery/sigset.c:394

## I__list_group_name_fit

```c
void I__list_group_name_fit(char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:107  def: ~/dev/imagery/list_gp.c:95

## I_add_file_to_group_ref

```c
int I_add_file_to_group_ref(const char *, const char *, struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:66  def: ~/dev/imagery/group.c:377

## I_alloc_double2

```c
double **I_alloc_double2(int, int)
```

$GISBASE/include/grass/defs/imagery.h:8  def: ~/dev/imagery/alloc.c:29

## I_alloc_double3

```c
double ***I_alloc_double3(int, int, int)
```

$GISBASE/include/grass/defs/imagery.h:13  def: ~/dev/imagery/alloc.c:106

## I_alloc_int

```c
int *I_alloc_int(int)
```

$GISBASE/include/grass/defs/imagery.h:9  def: ~/dev/imagery/alloc.c:49

## I_alloc_int2

```c
int **I_alloc_int2(int, int)
```

$GISBASE/include/grass/defs/imagery.h:10  def: ~/dev/imagery/alloc.c:62

## I_apply_colormap

```c
int I_apply_colormap(unsigned char *, unsigned char *, unsigned, unsigned char *, unsigned char *)
```

$GISBASE/include/grass/defs/imagery.h:152  def: ~/dev/imagery/iscatt_core.c:897

## I_bands_to_id_scatt

```c
int I_bands_to_id_scatt(const int, const int, const int, int *)
```

$GISBASE/include/grass/defs/imagery.h:148  def: ~/dev/imagery/iscatt_structs.c:68

## I_compute_georef_equations

```c
int I_compute_georef_equations(struct Control_Points *, double *, double *, double *, double *, int)
```

$GISBASE/include/grass/defs/imagery.h:44  def: ~/dev/imagery/georef.c:130

## I_compute_georef_equations_tps

```c
int I_compute_georef_equations_tps(struct Control_Points *, double **, double **, double **, double **)
```

$GISBASE/include/grass/defs/imagery.h:49  def: ~/dev/imagery/georef_tps.c:105

## I_compute_scatts

```c
int I_compute_scatts(struct Cell_head *, struct scCats *, const char **, const char **, int, struct scCats *, const char **)
```

$GISBASE/include/grass/defs/imagery.h:141  def: ~/dev/imagery/iscatt_core.c:689

## I_create_cat_rast

```c
int I_create_cat_rast(struct Cell_head *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:144  def: ~/dev/imagery/iscatt_core.c:57

## I_find_group

```c
int I_find_group(const char *)
```

$GISBASE/include/grass/defs/imagery.h:20  def: ~/dev/imagery/find.c:20

## I_find_group2

```c
int I_find_group2(const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:21  def: ~/dev/imagery/find.c:38

## I_find_group_file

```c
int I_find_group_file(const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:22  def: ~/dev/imagery/find.c:50

## I_find_group_file2

```c
int I_find_group_file2(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:23  def: ~/dev/imagery/find.c:68

## I_find_signature

```c
const char *I_find_signature(I_SIGFILE_TYPE, char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:29  def: ~/dev/imagery/find.c:203

## I_find_signature2

```c
const char *I_find_signature2(I_SIGFILE_TYPE, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:30  def: ~/dev/imagery/find.c:239

## I_find_subgroup

```c
int I_find_subgroup(const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:24  def: ~/dev/imagery/find.c:85

## I_find_subgroup2

```c
int I_find_subgroup2(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:25  def: ~/dev/imagery/find.c:109

## I_find_subgroup_file

```c
int I_find_subgroup_file(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:26  def: ~/dev/imagery/find.c:133

## I_find_subgroup_file2

```c
int I_find_subgroup_file2(const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:27  def: ~/dev/imagery/find.c:161

## I_fopen_group_file_append

```c
FILE *I_fopen_group_file_append(const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:34  def: ~/dev/imagery/fopen.c:81

## I_fopen_group_file_new

```c
FILE *I_fopen_group_file_new(const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:33  def: ~/dev/imagery/fopen.c:69

## I_fopen_group_file_old

```c
FILE *I_fopen_group_file_old(const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:35  def: ~/dev/imagery/fopen.c:102

## I_fopen_group_file_old2

```c
FILE *I_fopen_group_file_old2(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:36  def: ~/dev/imagery/fopen.c:117

## I_fopen_group_ref_new

```c
FILE *I_fopen_group_ref_new(const char *)
```

$GISBASE/include/grass/defs/imagery.h:125  def: ~/dev/imagery/ref.c:22

## I_fopen_group_ref_old

```c
FILE *I_fopen_group_ref_old(const char *)
```

$GISBASE/include/grass/defs/imagery.h:126  def: ~/dev/imagery/ref.c:27

## I_fopen_group_ref_old2

```c
FILE *I_fopen_group_ref_old2(const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:127  def: ~/dev/imagery/ref.c:32

## I_fopen_signature_file_new

```c
FILE *I_fopen_signature_file_new(const char *)
```

$GISBASE/include/grass/defs/imagery.h:177  def: ~/dev/imagery/sigfile.c:26

## I_fopen_signature_file_old

```c
FILE *I_fopen_signature_file_old(const char *)
```

$GISBASE/include/grass/defs/imagery.h:178  def: ~/dev/imagery/sigfile.c:52

## I_fopen_sigset_file_new

```c
FILE *I_fopen_sigset_file_new(const char *)
```

$GISBASE/include/grass/defs/imagery.h:195  def: ~/dev/imagery/sigsetfile.c:26

## I_fopen_sigset_file_old

```c
FILE *I_fopen_sigset_file_old(const char *)
```

$GISBASE/include/grass/defs/imagery.h:196  def: ~/dev/imagery/sigsetfile.c:48

## I_fopen_subgroup_file_append

```c
FILE *I_fopen_subgroup_file_append(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:38  def: ~/dev/imagery/fopen.c:145

## I_fopen_subgroup_file_new

```c
FILE *I_fopen_subgroup_file_new(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:37  def: ~/dev/imagery/fopen.c:123

## I_fopen_subgroup_file_old

```c
FILE *I_fopen_subgroup_file_old(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:39  def: ~/dev/imagery/fopen.c:167

## I_fopen_subgroup_file_old2

```c
FILE *I_fopen_subgroup_file_old2(const char *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:40  def: ~/dev/imagery/fopen.c:173

## I_fopen_subgroup_ref_new

```c
FILE *I_fopen_subgroup_ref_new(const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:128  def: ~/dev/imagery/ref.c:46

## I_fopen_subgroup_ref_old

```c
FILE *I_fopen_subgroup_ref_old(const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:129  def: ~/dev/imagery/ref.c:51

## I_fopen_subgroup_ref_old2

```c
FILE *I_fopen_subgroup_ref_old2(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:130  def: ~/dev/imagery/ref.c:59

## I_free

```c
int I_free(void *)
```

$GISBASE/include/grass/defs/imagery.h:7  def: ~/dev/imagery/alloc.c:21

## I_free_double2

```c
int I_free_double2(double **)
```

$GISBASE/include/grass/defs/imagery.h:12  def: ~/dev/imagery/alloc.c:93

## I_free_double3

```c
int I_free_double3(double ***)
```

$GISBASE/include/grass/defs/imagery.h:14  def: ~/dev/imagery/alloc.c:128

## I_free_group_ref

```c
int I_free_group_ref(struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:69  def: ~/dev/imagery/group.c:472

## I_free_int2

```c
int I_free_int2(int **)
```

$GISBASE/include/grass/defs/imagery.h:11  def: ~/dev/imagery/alloc.c:80

## I_free_signatures

```c
int I_free_signatures(struct Signature *)
```

$GISBASE/include/grass/defs/imagery.h:169  def: ~/dev/imagery/sig.c:60

## I_free_signatures_list

```c
void I_free_signatures_list(int, char ***)
```

$GISBASE/include/grass/defs/imagery.h:164  def: ~/dev/imagery/manage_signatures.c:266

## I_georef

```c
int I_georef(double, double, double *, double *, double *, double *, int)
```

$GISBASE/include/grass/defs/imagery.h:46  def: ~/dev/imagery/georef.c:74

## I_georef_tps

```c
int I_georef_tps(double, double, double *, double *, double *, double *, struct Control_Points *, int)
```

$GISBASE/include/grass/defs/imagery.h:51  def: ~/dev/imagery/georef_tps.c:60

## I_get_control_points

```c
int I_get_control_points(const char *, struct Control_Points *)
```

$GISBASE/include/grass/defs/imagery.h:121  def: ~/dev/imagery/points.c:111

## I_get_group

```c
int I_get_group(char *)
```

$GISBASE/include/grass/defs/imagery.h:55  def: ~/dev/imagery/group.c:34

## I_get_group_ref

```c
int I_get_group_ref(const char *, struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:59  def: ~/dev/imagery/group.c:108

## I_get_group_ref2

```c
int I_get_group_ref2(const char *, const char *, struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:60  def: ~/dev/imagery/group.c:125

## I_get_group_title

```c
int I_get_group_title(const char *, char *, int)
```

$GISBASE/include/grass/defs/imagery.h:203  def: ~/dev/imagery/title.c:4

## I_get_signatures_dir

```c
void I_get_signatures_dir(char *, I_SIGFILE_TYPE)
```

$GISBASE/include/grass/defs/imagery.h:158  def: ~/dev/imagery/manage_signatures.c:28

## I_get_subgroup

```c
int I_get_subgroup(const char *, char *)
```

$GISBASE/include/grass/defs/imagery.h:57  def: ~/dev/imagery/group.c:64

## I_get_subgroup_ref

```c
int I_get_subgroup_ref(const char *, const char *, struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:61  def: ~/dev/imagery/group.c:143

## I_get_subgroup_ref2

```c
int I_get_subgroup_ref2(const char *, const char *, const char *, struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:62  def: ~/dev/imagery/group.c:162

## I_get_target

```c
int I_get_target(const char *, char *, char *)
```

$GISBASE/include/grass/defs/imagery.h:199  def: ~/dev/imagery/target.c:21

## I_get_to_eol

```c
int I_get_to_eol(char *, int, FILE *)
```

$GISBASE/include/grass/defs/imagery.h:17  def: ~/dev/imagery/eol.c:13

## I_iclass_add_signature

```c
void I_iclass_add_signature(struct Signature *, IClass_statistics *)
```

$GISBASE/include/grass/defs/imagery.h:101  def: ~/dev/imagery/iclass_signatures.c:62

## I_iclass_analysis

```c
int I_iclass_analysis(IClass_statistics *, struct Ref *, struct Map_info *, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:73  def: ~/dev/imagery/iclass.c:48

## I_iclass_create_raster

```c
void I_iclass_create_raster(IClass_statistics *, struct Ref *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:76  def: ~/dev/imagery/iclass.c:158

## I_iclass_free_statistics

```c
void I_iclass_free_statistics(IClass_statistics *)
```

$GISBASE/include/grass/defs/imagery.h:97  def: ~/dev/imagery/iclass_statistics.c:105

## I_iclass_init_group

```c
int I_iclass_init_group(const char *, const char *, struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:75  def: ~/dev/imagery/iclass.c:103

## I_iclass_init_signatures

```c
int I_iclass_init_signatures(struct Signature *, struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:100  def: ~/dev/imagery/iclass_signatures.c:43

## I_iclass_init_statistics

```c
void I_iclass_init_statistics(IClass_statistics *, int, const char *, const char *, float)
```

$GISBASE/include/grass/defs/imagery.h:95  def: ~/dev/imagery/iclass_statistics.c:43

## I_iclass_statistics_get_cat

```c
void I_iclass_statistics_get_cat(IClass_statistics *, int *)
```

$GISBASE/include/grass/defs/imagery.h:80  def: ~/dev/imagery/iclass_statistics.c:469

## I_iclass_statistics_get_color

```c
void I_iclass_statistics_get_color(IClass_statistics *, const char **)
```

$GISBASE/include/grass/defs/imagery.h:82  def: ~/dev/imagery/iclass_statistics.c:500

## I_iclass_statistics_get_histo

```c
int I_iclass_statistics_get_histo(IClass_statistics *, int, int, int *)
```

$GISBASE/include/grass/defs/imagery.h:93  def: ~/dev/imagery/iclass_statistics.c:668

## I_iclass_statistics_get_max

```c
int I_iclass_statistics_get_max(IClass_statistics *, int, int *)
```

$GISBASE/include/grass/defs/imagery.h:84  def: ~/dev/imagery/iclass_statistics.c:572

## I_iclass_statistics_get_mean

```c
int I_iclass_statistics_get_mean(IClass_statistics *, int, float *)
```

$GISBASE/include/grass/defs/imagery.h:89  def: ~/dev/imagery/iclass_statistics.c:618

## I_iclass_statistics_get_min

```c
int I_iclass_statistics_get_min(IClass_statistics *, int, int *)
```

$GISBASE/include/grass/defs/imagery.h:86  def: ~/dev/imagery/iclass_statistics.c:549

## I_iclass_statistics_get_name

```c
void I_iclass_statistics_get_name(IClass_statistics *, const char **)
```

$GISBASE/include/grass/defs/imagery.h:81  def: ~/dev/imagery/iclass_statistics.c:484

## I_iclass_statistics_get_nbands

```c
void I_iclass_statistics_get_nbands(IClass_statistics *, int *)
```

$GISBASE/include/grass/defs/imagery.h:79  def: ~/dev/imagery/iclass_statistics.c:458

## I_iclass_statistics_get_ncells

```c
void I_iclass_statistics_get_ncells(IClass_statistics *, int *)
```

$GISBASE/include/grass/defs/imagery.h:83  def: ~/dev/imagery/iclass_statistics.c:512

## I_iclass_statistics_get_nstd

```c
void I_iclass_statistics_get_nstd(IClass_statistics *, float *)
```

$GISBASE/include/grass/defs/imagery.h:91  def: ~/dev/imagery/iclass_statistics.c:523

## I_iclass_statistics_get_product

```c
int I_iclass_statistics_get_product(IClass_statistics *, int, int, float *)
```

$GISBASE/include/grass/defs/imagery.h:94  def: ~/dev/imagery/iclass_statistics.c:700

## I_iclass_statistics_get_range_max

```c
int I_iclass_statistics_get_range_max(IClass_statistics *, int, int *)
```

$GISBASE/include/grass/defs/imagery.h:85  def: ~/dev/imagery/iclass_statistics.c:746

## I_iclass_statistics_get_range_min

```c
int I_iclass_statistics_get_range_min(IClass_statistics *, int, int *)
```

$GISBASE/include/grass/defs/imagery.h:87  def: ~/dev/imagery/iclass_statistics.c:723

## I_iclass_statistics_get_stddev

```c
int I_iclass_statistics_get_stddev(IClass_statistics *, int, float *)
```

$GISBASE/include/grass/defs/imagery.h:90  def: ~/dev/imagery/iclass_statistics.c:641

## I_iclass_statistics_get_sum

```c
int I_iclass_statistics_get_sum(IClass_statistics *, int, float *)
```

$GISBASE/include/grass/defs/imagery.h:88  def: ~/dev/imagery/iclass_statistics.c:595

## I_iclass_statistics_set_nstd

```c
void I_iclass_statistics_set_nstd(IClass_statistics *, float)
```

$GISBASE/include/grass/defs/imagery.h:92  def: ~/dev/imagery/iclass_statistics.c:534

## I_iclass_write_signatures

```c
int I_iclass_write_signatures(struct Signature *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:102  def: ~/dev/imagery/iclass_signatures.c:106

## I_id_scatt_to_bands

```c
int I_id_scatt_to_bands(const int, const int, int *, int *)
```

$GISBASE/include/grass/defs/imagery.h:147  def: ~/dev/imagery/iscatt_structs.c:39

## I_init_group_ref

```c
int I_init_group_ref(struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:68  def: ~/dev/imagery/group.c:455

## I_init_ref_color_nums

```c
int I_init_ref_color_nums(struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:63  def: ~/dev/imagery/group.c:247

## I_init_signatures

```c
int I_init_signatures(struct Signature *, int)
```

$GISBASE/include/grass/defs/imagery.h:167  def: ~/dev/imagery/sig.c:14

## I_insert_patch_to_cat_rast

```c
int I_insert_patch_to_cat_rast(const char *, struct Cell_head *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:145  def: ~/dev/imagery/iscatt_core.c:231

## I_list_group

```c
int I_list_group(const char *, const struct Ref *, FILE *)
```

$GISBASE/include/grass/defs/imagery.h:105  def: ~/dev/imagery/list_gp.c:24

## I_list_group_simple

```c
int I_list_group_simple(const struct Ref *, FILE *)
```

$GISBASE/include/grass/defs/imagery.h:106  def: ~/dev/imagery/list_gp.c:71

## I_list_subgroup

```c
int I_list_subgroup(const char *, const char *, const struct Ref *, FILE *)
```

$GISBASE/include/grass/defs/imagery.h:112  def: ~/dev/imagery/list_subgp.c:77

## I_list_subgroup_simple

```c
int I_list_subgroup_simple(const struct Ref *, FILE *)
```

$GISBASE/include/grass/defs/imagery.h:113  def: ~/dev/imagery/list_subgp.c:130

## I_list_subgroups

```c
char **I_list_subgroups(const char *, int *)
```

$GISBASE/include/grass/defs/imagery.h:110  def: ~/dev/imagery/list_subgp.c:49

## I_list_subgroups2

```c
char **I_list_subgroups2(const char *, const char *, int *)
```

$GISBASE/include/grass/defs/imagery.h:111  def: ~/dev/imagery/list_subgp.c:63

## I_location_info

```c
char *I_location_info(const char *)
```

$GISBASE/include/grass/defs/imagery.h:116  def: ~/dev/imagery/loc_info.c:7

## I_make_signatures_dir

```c
void I_make_signatures_dir(I_SIGFILE_TYPE)
```

$GISBASE/include/grass/defs/imagery.h:159  def: ~/dev/imagery/manage_signatures.c:52

## I_malloc

```c
void *I_malloc(size_t)
```

$GISBASE/include/grass/defs/imagery.h:5  def: ~/dev/imagery/alloc.c:5

## I_merge_arrays

```c
int I_merge_arrays(unsigned char *, unsigned char *, unsigned, unsigned, double)
```

$GISBASE/include/grass/defs/imagery.h:150  def: ~/dev/imagery/iscatt_core.c:854

## I_new_control_point

```c
int I_new_control_point(struct Control_Points *, double, double, double, double, int)
```

$GISBASE/include/grass/defs/imagery.h:119  def: ~/dev/imagery/points.c:55

## I_new_signature

```c
int I_new_signature(struct Signature *)
```

$GISBASE/include/grass/defs/imagery.h:168  def: ~/dev/imagery/sig.c:30

## I_put_control_points

```c
int I_put_control_points(const char *, const struct Control_Points *)
```

$GISBASE/include/grass/defs/imagery.h:122  def: ~/dev/imagery/points.c:145

## I_put_group

```c
int I_put_group(const char *)
```

$GISBASE/include/grass/defs/imagery.h:56  def: ~/dev/imagery/group.c:51

## I_put_group_ref

```c
int I_put_group_ref(const char *, const struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:64  def: ~/dev/imagery/group.c:303

## I_put_group_title

```c
int I_put_group_title(const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:204  def: ~/dev/imagery/title.c:20

## I_put_subgroup

```c
int I_put_subgroup(const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:58  def: ~/dev/imagery/group.c:83

## I_put_subgroup_ref

```c
int I_put_subgroup_ref(const char *, const char *, const struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:65  def: ~/dev/imagery/group.c:323

## I_put_target

```c
int I_put_target(const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:200  def: ~/dev/imagery/target.c:59

## I_rasterize

```c
int I_rasterize(double *, int, unsigned char, struct Cell_head *, unsigned char *)
```

$GISBASE/include/grass/defs/imagery.h:154  def: ~/dev/imagery/iscatt_core.c:939

## I_read_one_signature

```c
int I_read_one_signature(FILE *, struct Signature *)
```

$GISBASE/include/grass/defs/imagery.h:170  def: ~/dev/imagery/sig.c:88

## I_read_signatures

```c
int I_read_signatures(FILE *, struct Signature *)
```

$GISBASE/include/grass/defs/imagery.h:171  def: ~/dev/imagery/sig.c:147

## I_realloc

```c
void *I_realloc(void *, size_t)
```

$GISBASE/include/grass/defs/imagery.h:6  def: ~/dev/imagery/alloc.c:14

## I_sc_add_cat

```c
int I_sc_add_cat(struct scCats *)
```

$GISBASE/include/grass/defs/imagery.h:135  def: ~/dev/imagery/iscatt_structs.c:153

## I_sc_free_cats

```c
void I_sc_free_cats(struct scCats *)
```

$GISBASE/include/grass/defs/imagery.h:134  def: ~/dev/imagery/iscatt_structs.c:117

## I_sc_init_cats

```c
void I_sc_init_cats(struct scCats *, int, int)
```

$GISBASE/include/grass/defs/imagery.h:133  def: ~/dev/imagery/iscatt_structs.c:87

## I_sc_insert_scatt_data

```c
int I_sc_insert_scatt_data(struct scCats *, struct scdScattData *, int, int)
```

$GISBASE/include/grass/defs/imagery.h:136  def: ~/dev/imagery/iscatt_structs.c:206

## I_scd_init_scatt_data

```c
void I_scd_init_scatt_data(struct scdScattData *, int, int, void *)
```

$GISBASE/include/grass/defs/imagery.h:138  def: ~/dev/imagery/iscatt_structs.c:257

## I_signatures_copy

```c
int I_signatures_copy(I_SIGFILE_TYPE, const char *, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:161  def: ~/dev/imagery/manage_signatures.c:113

## I_signatures_list_by_type

```c
int I_signatures_list_by_type(I_SIGFILE_TYPE, const char *, char ***)
```

$GISBASE/include/grass/defs/imagery.h:163  def: ~/dev/imagery/manage_signatures.c:239

## I_signatures_remove

```c
int I_signatures_remove(I_SIGFILE_TYPE, const char *)
```

$GISBASE/include/grass/defs/imagery.h:160  def: ~/dev/imagery/manage_signatures.c:74

## I_signatures_rename

```c
int I_signatures_rename(I_SIGFILE_TYPE, const char *, const char *)
```

$GISBASE/include/grass/defs/imagery.h:162  def: ~/dev/imagery/manage_signatures.c:173

## I_sort_signatures_by_semantic_label

```c
char **I_sort_signatures_by_semantic_label(struct Signature *, const struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:173  def: ~/dev/imagery/sig.c:323

## I_stddev

```c
double I_stddev(double, double, int)
```

$GISBASE/include/grass/defs/imagery.h:208  def: ~/dev/imagery/var.c:15

## I_transfer_group_ref_file

```c
int I_transfer_group_ref_file(const struct Ref *, int, struct Ref *)
```

$GISBASE/include/grass/defs/imagery.h:67  def: ~/dev/imagery/group.c:424

## I_variance

```c
double I_variance(double, double, int)
```

$GISBASE/include/grass/defs/imagery.h:207  def: ~/dev/imagery/var.c:7

## I_write_signatures

```c
int I_write_signatures(FILE *, struct Signature *)
```

$GISBASE/include/grass/defs/imagery.h:172  def: ~/dev/imagery/sig.c:245

