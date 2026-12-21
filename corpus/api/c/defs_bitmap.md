# lib/bitmap - `defs/bitmap.h`

16 documented prototypes. Header: `$GISBASE/include/grass/defs/bitmap.h`.

## BM_create

```c
struct BM *BM_create(int, int)
```

$GISBASE/include/grass/defs/bitmap.h:5  def: ~/dev/bitmap/bitmap.c:56

## BM_create_sparse

```c
struct BM *BM_create_sparse(int, int)
```

$GISBASE/include/grass/defs/bitmap.h:15  def: ~/dev/bitmap/sparse.c:41

## BM_destroy

```c
int BM_destroy(struct BM *)
```

$GISBASE/include/grass/defs/bitmap.h:6  def: ~/dev/bitmap/bitmap.c:87

## BM_destroy_sparse

```c
int BM_destroy_sparse(struct BM *)
```

$GISBASE/include/grass/defs/bitmap.h:16  def: ~/dev/bitmap/sparse.c:86

## BM_dump_map_row_sparse

```c
int BM_dump_map_row_sparse(struct BM *, int)
```

$GISBASE/include/grass/defs/bitmap.h:21  def: ~/dev/bitmap/sparse.c:316

## BM_dump_map_sparse

```c
int BM_dump_map_sparse(struct BM *)
```

$GISBASE/include/grass/defs/bitmap.h:20  def: ~/dev/bitmap/sparse.c:288

## BM_file_read

```c
struct BM *BM_file_read(FILE *)
```

$GISBASE/include/grass/defs/bitmap.h:12  def: ~/dev/bitmap/bitmap.c:296

## BM_file_write

```c
int BM_file_write(FILE *, struct BM *)
```

$GISBASE/include/grass/defs/bitmap.h:11  def: ~/dev/bitmap/bitmap.c:255

## BM_file_write_sparse

```c
int BM_file_write_sparse(FILE *, struct BM *)
```

$GISBASE/include/grass/defs/bitmap.h:22  def: ~/dev/bitmap/sparse.c:346

## BM_get

```c
int BM_get(struct BM *, int, int)
```

$GISBASE/include/grass/defs/bitmap.h:9  def: ~/dev/bitmap/bitmap.c:210

## BM_get_map_size

```c
size_t BM_get_map_size(struct BM *)
```

$GISBASE/include/grass/defs/bitmap.h:10  def: ~/dev/bitmap/bitmap.c:233

## BM_get_map_size_sparse

```c
size_t BM_get_map_size_sparse(struct BM *)
```

$GISBASE/include/grass/defs/bitmap.h:19  def: ~/dev/bitmap/sparse.c:260

## BM_get_sparse

```c
int BM_get_sparse(struct BM *, int, int)
```

$GISBASE/include/grass/defs/bitmap.h:18  def: ~/dev/bitmap/sparse.c:236

## BM_set

```c
int BM_set(struct BM *, int, int, int)
```

$GISBASE/include/grass/defs/bitmap.h:8  def: ~/dev/bitmap/bitmap.c:179

## BM_set_mode

```c
int BM_set_mode(int, int)
```

$GISBASE/include/grass/defs/bitmap.h:7  def: ~/dev/bitmap/bitmap.c:144

## BM_set_sparse

```c
int BM_set_sparse(struct BM *, int, int, int)
```

$GISBASE/include/grass/defs/bitmap.h:17  def: ~/dev/bitmap/sparse.c:122

