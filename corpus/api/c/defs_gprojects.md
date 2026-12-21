# lib/proj - `defs/gprojects.h`

27 documented prototypes. Header: `$GISBASE/include/grass/defs/gprojects.h`.

## GPJ__get_datum_params

```c
int GPJ__get_datum_params(const struct Key_Value *, char **, char **)
```

$GISBASE/include/grass/defs/gprojects.h:48  def: ~/dev/proj/datum.c:170

## GPJ__get_ellipsoid_params

```c
int GPJ__get_ellipsoid_params(const struct Key_Value *, double *, double *, double *)
```

$GISBASE/include/grass/defs/gprojects.h:56  def: ~/dev/proj/ellipse.c:71

## GPJ_free_datum

```c
void GPJ_free_datum(struct gpj_datum *)
```

$GISBASE/include/grass/defs/gprojects.h:49  def: ~/dev/proj/datum.c:393

## GPJ_free_datum_transform

```c
void GPJ_free_datum_transform(struct gpj_datum_transform_list *)
```

$GISBASE/include/grass/defs/gprojects.h:51  def: ~/dev/proj/datum.c:320

## GPJ_free_ellps

```c
void GPJ_free_ellps(struct gpj_ellps *)
```

$GISBASE/include/grass/defs/gprojects.h:58  def: ~/dev/proj/ellipse.c:299

## GPJ_get_datum_by_name

```c
int GPJ_get_datum_by_name(const char *, struct gpj_datum *)
```

$GISBASE/include/grass/defs/gprojects.h:45  def: ~/dev/proj/datum.c:35

## GPJ_get_datum_params

```c
int GPJ_get_datum_params(char **, char **)
```

$GISBASE/include/grass/defs/gprojects.h:47  def: ~/dev/proj/datum.c:132

## GPJ_get_datum_transform_by_name

```c
struct gpj_datum_transform_list *GPJ_get_datum_transform_by_name(const char *)
```

$GISBASE/include/grass/defs/gprojects.h:50

## GPJ_get_default_datum_params_by_name

```c
int GPJ_get_default_datum_params_by_name(const char *, char **)
```

$GISBASE/include/grass/defs/gprojects.h:46  def: ~/dev/proj/datum.c:83

## GPJ_get_ellipsoid_by_name

```c
int GPJ_get_ellipsoid_by_name(const char *, struct gpj_ellps *)
```

$GISBASE/include/grass/defs/gprojects.h:54  def: ~/dev/proj/ellipse.c:156

## GPJ_get_ellipsoid_params

```c
int GPJ_get_ellipsoid_params(double *, double *, double *)
```

$GISBASE/include/grass/defs/gprojects.h:55  def: ~/dev/proj/ellipse.c:41

## GPJ_grass_to_osr

```c
OGRSpatialReferenceH GPJ_grass_to_osr(const struct Key_Value *, const struct Key_Value *)
```

$GISBASE/include/grass/defs/gprojects.h:33  def: ~/dev/proj/convert.c:158

## GPJ_grass_to_osr2

```c
OGRSpatialReferenceH GPJ_grass_to_osr2(const struct Key_Value *, const struct Key_Value *, const struct Key_Value *)
```

$GISBASE/include/grass/defs/gprojects.h:35  def: ~/dev/proj/convert.c:345

## GPJ_grass_to_wkt

```c
char *GPJ_grass_to_wkt(const struct Key_Value *, const struct Key_Value *, int, int)
```

$GISBASE/include/grass/defs/gprojects.h:29  def: ~/dev/proj/convert.c:110

## GPJ_grass_to_wkt2

```c
char *GPJ_grass_to_wkt2(const struct Key_Value *, const struct Key_Value *, const struct Key_Value *, int, int)
```

$GISBASE/include/grass/defs/gprojects.h:31  def: ~/dev/proj/convert.c:141

## GPJ_init_transform

```c
int GPJ_init_transform(const struct pj_info *, const struct pj_info *, struct pj_info *)
```

$GISBASE/include/grass/defs/gprojects.h:5  def: ~/dev/proj/do_proj.c:420

## GPJ_osr_to_grass

```c
int GPJ_osr_to_grass(struct Cell_head *, struct Key_Value **, struct Key_Value **, OGRSpatialReferenceH, int)
```

$GISBASE/include/grass/defs/gprojects.h:39  def: ~/dev/proj/convert.c:411

## GPJ_set_csv_loc

```c
const char *GPJ_set_csv_loc(const char *)
```

$GISBASE/include/grass/defs/gprojects.h:38  def: ~/dev/proj/convert.c:995

## GPJ_transform

```c
int GPJ_transform(const struct pj_info *, const struct pj_info *, const struct pj_info *, int, double *, double *, double *)
```

$GISBASE/include/grass/defs/gprojects.h:7  def: ~/dev/proj/do_proj.c:868

## GPJ_transform_array

```c
int GPJ_transform_array(const struct pj_info *, const struct pj_info *, const struct pj_info *, int, double *, double *, double *, int)
```

$GISBASE/include/grass/defs/gprojects.h:9  def: ~/dev/proj/do_proj.c:1027

## GPJ_wkt_to_grass

```c
int GPJ_wkt_to_grass(struct Cell_head *, struct Key_Value **, struct Key_Value **, const char *, int)
```

$GISBASE/include/grass/defs/gprojects.h:41  def: ~/dev/proj/convert.c:968

## pj_do_proj

```c
int pj_do_proj(double *, double *, const struct pj_info *, const struct pj_info *)
```

$GISBASE/include/grass/defs/gprojects.h:14  def: ~/dev/proj/do_proj.c:1229

## pj_do_transform

```c
int pj_do_transform(int, double *, double *, double *, const struct pj_info *, const struct pj_info *)
```

$GISBASE/include/grass/defs/gprojects.h:16  def: ~/dev/proj/do_proj.c:1316

## pj_get_kv

```c
int pj_get_kv(struct pj_info *, const struct Key_Value *, const struct Key_Value *)
```

$GISBASE/include/grass/defs/gprojects.h:21  def: ~/dev/proj/get_proj.c:57

## pj_get_string

```c
int pj_get_string(struct pj_info *, char *)
```

$GISBASE/include/grass/defs/gprojects.h:23  def: ~/dev/proj/get_proj.c:316

## pj_print_proj_params

```c
int pj_print_proj_params(const struct pj_info *, const struct pj_info *)
```

$GISBASE/include/grass/defs/gprojects.h:26  def: ~/dev/proj/get_proj.c:471

## set_proj_share

```c
const char *set_proj_share(const char *)
```

$GISBASE/include/grass/defs/gprojects.h:25  def: ~/dev/proj/get_proj.c:435

