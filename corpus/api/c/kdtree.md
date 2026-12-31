# kdtree - `kdtree.h`

11 documented prototypes. Header: `$GISBASE/include/grass/kdtree.h`.

## kdtree_clear

```c
void kdtree_clear(struct kdtree *t)
```

$GISBASE/include/grass/kdtree.h:107  def: ~/dev/btree2/kdtree.c:187

## kdtree_create

```c
struct kdtree *kdtree_create(char ndims, /*!< number of dimensions */ int *btol /*!< optional balancing tolerance */ )
```

k-d tree traversal

$GISBASE/include/grass/kdtree.h:99  def: ~/dev/btree2/kdtree.c:156

## kdtree_destroy

```c
void kdtree_destroy(struct kdtree *t)
```

$GISBASE/include/grass/kdtree.h:104  def: ~/dev/btree2/kdtree.c:226

## kdtree_dnn

```c
int kdtree_dnn( struct kdtree *t, /*!< k-d tree */ double *c, /*!< coordinates */ int **puid, /*!< unique ids of the neighbors */ double **pd, /*!< squared distances to the neighbors */ double maxdist, /*!< radius to search around the given coordinates */ int *skip /*!< unique id to skip */ )
```

$GISBASE/include/grass/kdtree.h:140  def: ~/dev/btree2/kdtree.c:796

## kdtree_init_trav

```c
int kdtree_init_trav(struct kdtrav *trav, struct kdtree *tree)
```

$GISBASE/include/grass/kdtree.h:172  def: ~/dev/btree2/kdtree.c:1007

## kdtree_insert

```c
int kdtree_insert(struct kdtree *t, /*!< k-d tree */ double *c, /*!< coordinates */ int uid, /*!< the point's unique id */ int dc /*!< allow duplicate coordinates */ )
```

$GISBASE/include/grass/kdtree.h:110  def: ~/dev/btree2/kdtree.c:239

## kdtree_knn

```c
int kdtree_knn(struct kdtree *t, /*!< k-d tree */ double *c, /*!< coordinates */ int *uid, /*!< unique ids of the neighbors */ double *d, /*!< squared distances to the neighbors */ int k, /*!< number of neighbors to find */ int *skip /*!< unique id to skip */ )
```

$GISBASE/include/grass/kdtree.h:128  def: ~/dev/btree2/kdtree.c:672

## kdtree_optimize

```c
void kdtree_optimize(struct kdtree *t, /*!< k-d tree */ int level /*!< optimization level */ )
```

$GISBASE/include/grass/kdtree.h:164  def: ~/dev/btree2/kdtree.c:494

## kdtree_remove

```c
int kdtree_remove(struct kdtree *t, /*!< k-d tree */ double *c, /*!< coordinates */ int uid /*!< the point's unique id */ )
```

$GISBASE/include/grass/kdtree.h:118  def: ~/dev/btree2/kdtree.c:353

## kdtree_rnn

```c
int kdtree_rnn(struct kdtree *t, /*!< k-d tree */ double *c, /*!< coordinates for range */ int **puid, /*!< unique ids of the neighbors */ int *skip /*!< unique id to skip */ )
```

$GISBASE/include/grass/kdtree.h:155  def: ~/dev/btree2/kdtree.c:911

## kdtree_traverse

```c
int kdtree_traverse(struct kdtrav *trav, double *c, int *uid)
```

$GISBASE/include/grass/kdtree.h:179  def: ~/dev/btree2/kdtree.c:1022

