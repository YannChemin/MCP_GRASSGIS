# avl - `dgl/avl.h`

25 documented prototypes. Header: `$GISBASE/include/grass/dgl/avl.h`.

## avl_assert_delete

```c
void *avl_assert_delete(struct avl_table *, void *)
```

$GISBASE/include/grass/dgl/avl.h:92

## avl_assert_insert

```c
void avl_assert_insert(struct avl_table *, void *)
```

$GISBASE/include/grass/dgl/avl.h:91

## avl_comparison_func

```c
typedef int avl_comparison_func(const void *avl_a, const void *avl_b, void *avl_param)
```

$GISBASE/include/grass/dgl/avl.h:29

## avl_copy

```c
struct avl_table *avl_copy(const struct avl_table *, avl_copy_func *, avl_item_func *, struct libavl_allocator *)
```

$GISBASE/include/grass/dgl/avl.h:83  def: ~/dev/vector/dglib/avl.c:698

## avl_copy_func

```c
typedef void *avl_copy_func(void *avl_item, void *avl_param)
```

$GISBASE/include/grass/dgl/avl.h:32

## avl_create

```c
struct avl_table *avl_create(avl_comparison_func *, void *, struct libavl_allocator *)
```

$GISBASE/include/grass/dgl/avl.h:81  def: ~/dev/vector/dglib/avl.c:38

## avl_delete

```c
void *avl_delete(struct avl_table *, const void *)
```

$GISBASE/include/grass/dgl/avl.h:89  def: ~/dev/vector/dglib/avl.c:230

## avl_destroy

```c
void avl_destroy(struct avl_table *, avl_item_func *)
```

$GISBASE/include/grass/dgl/avl.h:85  def: ~/dev/vector/dglib/avl.c:785

## avl_find

```c
void *avl_find(const struct avl_table *, const void *)
```

$GISBASE/include/grass/dgl/avl.h:90  def: ~/dev/vector/dglib/avl.c:64

## avl_free

```c
void avl_free(struct libavl_allocator *, void *)
```

$GISBASE/include/grass/dgl/avl.h:46  def: ~/dev/vector/dglib/avl.c:820

## avl_insert

```c
void *avl_insert(struct avl_table *, void *)
```

$GISBASE/include/grass/dgl/avl.h:87  def: ~/dev/vector/dglib/avl.c:202

## avl_item_func

```c
typedef void avl_item_func(void *avl_item, void *avl_param)
```

$GISBASE/include/grass/dgl/avl.h:31

## avl_malloc

```c
void *avl_malloc(struct libavl_allocator *, size_t)
```

$GISBASE/include/grass/dgl/avl.h:45  def: ~/dev/vector/dglib/avl.c:812

## avl_probe

```c
void **avl_probe(struct avl_table *, void *)
```

$GISBASE/include/grass/dgl/avl.h:86  def: ~/dev/vector/dglib/avl.c:87

## avl_replace

```c
void *avl_replace(struct avl_table *, void *)
```

$GISBASE/include/grass/dgl/avl.h:88  def: ~/dev/vector/dglib/avl.c:213

## avl_t_copy

```c
void *avl_t_copy(struct avl_traverser *, const struct avl_traverser *)
```

$GISBASE/include/grass/dgl/avl.h:102  def: ~/dev/vector/dglib/avl.c:546

## avl_t_cur

```c
void *avl_t_cur(struct avl_traverser *)
```

$GISBASE/include/grass/dgl/avl.h:105  def: ~/dev/vector/dglib/avl.c:655

## avl_t_find

```c
void *avl_t_find(struct avl_traverser *, struct avl_table *, void *)
```

$GISBASE/include/grass/dgl/avl.h:100  def: ~/dev/vector/dglib/avl.c:484

## avl_t_first

```c
void *avl_t_first(struct avl_traverser *, struct avl_table *)
```

$GISBASE/include/grass/dgl/avl.h:98  def: ~/dev/vector/dglib/avl.c:432

## avl_t_init

```c
void avl_t_init(struct avl_traverser *, struct avl_table *)
```

$GISBASE/include/grass/dgl/avl.h:97  def: ~/dev/vector/dglib/avl.c:421

## avl_t_insert

```c
void *avl_t_insert(struct avl_traverser *, struct avl_table *, void *)
```

$GISBASE/include/grass/dgl/avl.h:101  def: ~/dev/vector/dglib/avl.c:520

## avl_t_last

```c
void *avl_t_last(struct avl_traverser *, struct avl_table *)
```

$GISBASE/include/grass/dgl/avl.h:99  def: ~/dev/vector/dglib/avl.c:457

## avl_t_next

```c
void *avl_t_next(struct avl_traverser *)
```

$GISBASE/include/grass/dgl/avl.h:103  def: ~/dev/vector/dglib/avl.c:567

## avl_t_prev

```c
void *avl_t_prev(struct avl_traverser *)
```

$GISBASE/include/grass/dgl/avl.h:104  def: ~/dev/vector/dglib/avl.c:612

## avl_t_replace

```c
void *avl_t_replace(struct avl_traverser *, void *)
```

$GISBASE/include/grass/dgl/avl.h:106  def: ~/dev/vector/dglib/avl.c:665

