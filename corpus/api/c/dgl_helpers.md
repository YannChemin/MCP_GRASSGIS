# helpers - `dgl/helpers.h`

7 documented prototypes. Header: `$GISBASE/include/grass/dgl/helpers.h`.

## dgl_edge_prioritizer_add

```c
extern int dgl_edge_prioritizer_add(dglGraph_s *pG, dglInt32_t nId, dglInt32_t nPriId)
```

$GISBASE/include/grass/dgl/helpers.h:24  def: ~/dev/vector/dglib/helpers.c:120

## dgl_edge_prioritizer_del

```c
extern int dgl_edge_prioritizer_del(dglGraph_s *pG, dglInt32_t nId, dglInt32_t nPriId)
```

$GISBASE/include/grass/dgl/helpers.h:22  def: ~/dev/vector/dglib/helpers.c:79

## dgl_mempop

```c
extern unsigned char *dgl_mempop(unsigned char *pstack, long *istack, long size)
```

$GISBASE/include/grass/dgl/helpers.h:18  def: ~/dev/vector/dglib/helpers.c:35

## dgl_mempush

```c
extern unsigned char *dgl_mempush(unsigned char *pstack, long *istack, long size, void *pv)
```

$GISBASE/include/grass/dgl/helpers.h:16  def: ~/dev/vector/dglib/helpers.c:22

## dgl_reduce_edgeset

```c
extern void *dgl_reduce_edgeset(void *pvSet, int *pc, dglInt32_t nKey)
```

$GISBASE/include/grass/dgl/helpers.h:26

## dgl_swapInt32Bytes

```c
extern void dgl_swapInt32Bytes(dglInt32_t *pn)
```

$GISBASE/include/grass/dgl/helpers.h:20  def: ~/dev/vector/dglib/helpers.c:42

## dgl_swapInt64Bytes

```c
extern void dgl_swapInt64Bytes(dglInt64_t *pn)
```

$GISBASE/include/grass/dgl/helpers.h:21  def: ~/dev/vector/dglib/helpers.c:55

