# heap - `dgl/heap.h`

7 documented prototypes. Header: `$GISBASE/include/grass/dgl/heap.h`.

## dglHeapExtractMax

```c
extern int dglHeapExtractMax(dglHeap_s *pheap, dglHeapNode_s *pnoderet)
```

$GISBASE/include/grass/dgl/heap.h:47  def: ~/dev/vector/dglib/heap.c:122

## dglHeapExtractMin

```c
extern int dglHeapExtractMin(dglHeap_s *pheap, dglHeapNode_s *pnoderet)
```

$GISBASE/include/grass/dgl/heap.h:52  def: ~/dev/vector/dglib/heap.c:64

## dglHeapFree

```c
extern void dglHeapFree(dglHeap_s *pheap, dglHeapCancelItem_fn pfnCancelItem)
```

$GISBASE/include/grass/dgl/heap.h:42  def: ~/dev/vector/dglib/heap.c:23

## dglHeapInit

```c
extern void dglHeapInit(dglHeap_s *pheap)
```

$GISBASE/include/grass/dgl/heap.h:39  def: ~/dev/vector/dglib/heap.c:15

## dglHeapInsertMax

```c
extern int dglHeapInsertMax(dglHeap_s *pheap, long key, unsigned char flags, dglHeapData_u value)
```

$GISBASE/include/grass/dgl/heap.h:44  def: ~/dev/vector/dglib/heap.c:96

## dglHeapInsertMin

```c
extern int dglHeapInsertMin(dglHeap_s *pheap, long key, unsigned char flags, dglHeapData_u value)
```

$GISBASE/include/grass/dgl/heap.h:49  def: ~/dev/vector/dglib/heap.c:38

## void

```c
typedef void (*dglHeapCancelItem_fn)(dglHeap_s *pheap, dglHeapNode_s *pitem)
```

$GISBASE/include/grass/dgl/heap.h:41

