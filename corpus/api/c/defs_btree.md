# lib/btree - `defs/btree.h`

6 documented prototypes. Header: `$GISBASE/include/grass/defs/btree.h`.

## btree_create

```c
int btree_create(BTREE *, int (*)(const void *, const void *), int)
```

$GISBASE/include/grass/defs/btree.h:5  def: ~/dev/btree/create.c:5

## btree_find

```c
int btree_find(const BTREE *, const void *, void **)
```

$GISBASE/include/grass/defs/btree.h:8  def: ~/dev/btree/find.c:4

## btree_free

```c
int btree_free(BTREE *)
```

$GISBASE/include/grass/defs/btree.h:11  def: ~/dev/btree/free.c:5

## btree_next

```c
int btree_next(BTREE *, void **, void **)
```

$GISBASE/include/grass/defs/btree.h:14  def: ~/dev/btree/next.c:3

## btree_rewind

```c
int btree_rewind(BTREE *)
```

$GISBASE/include/grass/defs/btree.h:17  def: ~/dev/btree/rewind.c:3

## btree_update

```c
int btree_update(BTREE *, const void *, int, const void *, int)
```

$GISBASE/include/grass/defs/btree.h:20  def: ~/dev/btree/update.c:8

