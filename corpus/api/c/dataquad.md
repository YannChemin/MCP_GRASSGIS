# dataquad - `dataquad.h`

8 documented prototypes. Header: `$GISBASE/include/grass/dataquad.h`.

## quad_add_data

```c
int quad_add_data(struct triple *, struct quaddata *, double)
```

$GISBASE/include/grass/dataquad.h:56  def: ~/dev/rst/data/dataquad.c:135

## quad_compare

```c
int quad_compare(struct triple *, struct quaddata *)
```

$GISBASE/include/grass/dataquad.h:55  def: ~/dev/rst/data/dataquad.c:91

## quad_data_new

```c
struct quaddata *quad_data_new(double, double, double, double, int, int, int, int)
```

$GISBASE/include/grass/dataquad.h:53  def: ~/dev/rst/data/dataquad.c:55

## quad_divide_data

```c
struct quaddata **quad_divide_data(struct quaddata *, int, double)
```

$GISBASE/include/grass/dataquad.h:59  def: ~/dev/rst/data/dataquad.c:222

## quad_division_check

```c
int quad_division_check(struct quaddata *, int)
```

$GISBASE/include/grass/dataquad.h:58  def: ~/dev/rst/data/dataquad.c:205

## quad_get_points

```c
int quad_get_points(struct quaddata *, struct quaddata *, int)
```

$GISBASE/include/grass/dataquad.h:60  def: ~/dev/rst/data/dataquad.c:301

## quad_intersect

```c
int quad_intersect(struct quaddata *, struct quaddata *)
```

$GISBASE/include/grass/dataquad.h:57  def: ~/dev/rst/data/dataquad.c:172

## quad_point_new

```c
struct triple *quad_point_new(double, double, double, double)
```

$GISBASE/include/grass/dataquad.h:52  def: ~/dev/rst/data/dataquad.c:32

