# tavl - `dgl/tavl.h`

25 documented prototypes. Header: `$GISBASE/include/grass/dgl/tavl.h`.

## tavl_assert_delete

```c
void *tavl_assert_delete(struct tavl_table *, void *)
```

$GISBASE/include/grass/dgl/tavl.h:94

## tavl_assert_insert

```c
void tavl_assert_insert(struct tavl_table *, void *)
```

$GISBASE/include/grass/dgl/tavl.h:93

## tavl_comparison_func

```c
typedef int tavl_comparison_func(const void *tavl_a, const void *tavl_b, void *tavl_param)
```

$GISBASE/include/grass/dgl/tavl.h:29

## tavl_copy

```c
struct tavl_table *tavl_copy(const struct tavl_table *, tavl_copy_func *, tavl_item_func *, struct libavl_allocator *)
```

$GISBASE/include/grass/dgl/tavl.h:85  def: ~/dev/vector/dglib/tavl.c:787

## tavl_copy_func

```c
typedef void *tavl_copy_func(void *tavl_item, void *tavl_param)
```

$GISBASE/include/grass/dgl/tavl.h:32

## tavl_create

```c
struct tavl_table *tavl_create(tavl_comparison_func *, void *, struct libavl_allocator *)
```

$GISBASE/include/grass/dgl/tavl.h:83  def: ~/dev/vector/dglib/tavl.c:37

## tavl_delete

```c
void *tavl_delete(struct tavl_table *, const void *)
```

$GISBASE/include/grass/dgl/tavl.h:91  def: ~/dev/vector/dglib/tavl.c:305

## tavl_destroy

```c
void tavl_destroy(struct tavl_table *, tavl_item_func *)
```

$GISBASE/include/grass/dgl/tavl.h:87  def: ~/dev/vector/dglib/tavl.c:853

## tavl_find

```c
void *tavl_find(const struct tavl_table *, const void *)
```

$GISBASE/include/grass/dgl/tavl.h:92  def: ~/dev/vector/dglib/tavl.c:62

## tavl_free

```c
void tavl_free(struct libavl_allocator *, void *)
```

$GISBASE/include/grass/dgl/tavl.h:46  def: ~/dev/vector/dglib/tavl.c:889

## tavl_insert

```c
void *tavl_insert(struct tavl_table *, void *)
```

$GISBASE/include/grass/dgl/tavl.h:89  def: ~/dev/vector/dglib/tavl.c:243

## tavl_item_func

```c
typedef void tavl_item_func(void *tavl_item, void *tavl_param)
```

$GISBASE/include/grass/dgl/tavl.h:31

## tavl_malloc

```c
void *tavl_malloc(struct libavl_allocator *, size_t)
```

$GISBASE/include/grass/dgl/tavl.h:45  def: ~/dev/vector/dglib/tavl.c:882

## tavl_probe

```c
void **tavl_probe(struct tavl_table *, void *)
```

$GISBASE/include/grass/dgl/tavl.h:88  def: ~/dev/vector/dglib/tavl.c:90

## tavl_replace

```c
void *tavl_replace(struct tavl_table *, void *)
```

$GISBASE/include/grass/dgl/tavl.h:90  def: ~/dev/vector/dglib/tavl.c:254

## tavl_t_copy

```c
void *tavl_t_copy(struct tavl_traverser *, const struct tavl_traverser *)
```

$GISBASE/include/grass/dgl/tavl.h:104  def: ~/dev/vector/dglib/tavl.c:656

## tavl_t_cur

```c
void *tavl_t_cur(struct tavl_traverser *)
```

$GISBASE/include/grass/dgl/tavl.h:107  def: ~/dev/vector/dglib/tavl.c:709

## tavl_t_find

```c
void *tavl_t_find(struct tavl_traverser *, struct tavl_table *, void *)
```

$GISBASE/include/grass/dgl/tavl.h:102  def: ~/dev/vector/dglib/tavl.c:593

## tavl_t_first

```c
void *tavl_t_first(struct tavl_traverser *, struct tavl_table *)
```

$GISBASE/include/grass/dgl/tavl.h:100  def: ~/dev/vector/dglib/tavl.c:555

## tavl_t_init

```c
void tavl_t_init(struct tavl_traverser *, struct tavl_table *)
```

$GISBASE/include/grass/dgl/tavl.h:99  def: ~/dev/vector/dglib/tavl.c:546

## tavl_t_insert

```c
void *tavl_t_insert(struct tavl_traverser *, struct tavl_table *, void *)
```

$GISBASE/include/grass/dgl/tavl.h:103  def: ~/dev/vector/dglib/tavl.c:633

## tavl_t_last

```c
void *tavl_t_last(struct tavl_traverser *, struct tavl_table *)
```

$GISBASE/include/grass/dgl/tavl.h:101  def: ~/dev/vector/dglib/tavl.c:573

## tavl_t_next

```c
void *tavl_t_next(struct tavl_traverser *)
```

$GISBASE/include/grass/dgl/tavl.h:105  def: ~/dev/vector/dglib/tavl.c:669

## tavl_t_prev

```c
void *tavl_t_prev(struct tavl_traverser *)
```

$GISBASE/include/grass/dgl/tavl.h:106  def: ~/dev/vector/dglib/tavl.c:690

## tavl_t_replace

```c
void *tavl_t_replace(struct tavl_traverser *, void *)
```

$GISBASE/include/grass/dgl/tavl.h:108  def: ~/dev/vector/dglib/tavl.c:719

