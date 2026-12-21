# lib/btree - `defs/rbtree.h`

11 documented prototypes. Header: `$GISBASE/include/grass/defs/rbtree.h`.

## rbtree_clear

```c
void rbtree_clear(struct RB_TREE *)
```

$GISBASE/include/grass/defs/rbtree.h:6  def: ~/dev/btree2/rbtree.c:488

## rbtree_create

```c
struct RB_TREE *rbtree_create(rb_compare_fn *, size_t)
```

$GISBASE/include/grass/defs/rbtree.h:5  def: ~/dev/btree2/rbtree.c:47

## rbtree_debug

```c
int rbtree_debug(struct RB_TREE *, struct RB_NODE *)
```

$GISBASE/include/grass/defs/rbtree.h:19  def: ~/dev/btree2/rbtree.c:528

## rbtree_destroy

```c
void rbtree_destroy(struct RB_TREE *)
```

$GISBASE/include/grass/defs/rbtree.h:7  def: ~/dev/btree2/rbtree.c:518

## rbtree_find

```c
void *rbtree_find(struct RB_TREE *, const void *)
```

$GISBASE/include/grass/defs/rbtree.h:10  def: ~/dev/btree2/rbtree.c:241

## rbtree_init_trav

```c
int rbtree_init_trav(struct RB_TRAV *, struct RB_TREE *)
```

$GISBASE/include/grass/defs/rbtree.h:13  def: ~/dev/btree2/rbtree.c:262

## rbtree_insert

```c
int rbtree_insert(struct RB_TREE *, void *)
```

$GISBASE/include/grass/defs/rbtree.h:8  def: ~/dev/btree2/rbtree.c:71

## rbtree_remove

```c
int rbtree_remove(struct RB_TREE *, const void *)
```

$GISBASE/include/grass/defs/rbtree.h:9  def: ~/dev/btree2/rbtree.c:152

## rbtree_traverse

```c
void *rbtree_traverse(struct RB_TRAV *)
```

$GISBASE/include/grass/defs/rbtree.h:14  def: ~/dev/btree2/rbtree.c:279

## rbtree_traverse_backwd

```c
void *rbtree_traverse_backwd(struct RB_TRAV *trav)
```

$GISBASE/include/grass/defs/rbtree.h:15  def: ~/dev/btree2/rbtree.c:305

## rbtree_traverse_start

```c
void *rbtree_traverse_start(struct RB_TRAV *, const void *)
```

$GISBASE/include/grass/defs/rbtree.h:16  def: ~/dev/btree2/rbtree.c:333

