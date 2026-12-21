# lib/rtree - `rtree.h`

32 documented prototypes. Header: `$GISBASE/include/grass/rtree.h`.

## RTreeAllocBoundary

```c
RectReal *RTreeAllocBoundary(struct RTree *t)
```

$GISBASE/include/grass/rtree.h:220  def: ~/dev/vector/rtree/rect.c:78

## RTreeAllocNode

```c
struct RTree_Node *RTreeAllocNode(struct RTree *, int)
```

$GISBASE/include/grass/rtree.h:211  def: ~/dev/vector/rtree/node.c:71

## RTreeAllocRect

```c
struct RTree_Rect *RTreeAllocRect(struct RTree *t)
```

$GISBASE/include/grass/rtree.h:218  def: ~/dev/vector/rtree/rect.c:39

## RTreeContained

```c
int RTreeContained(struct RTree_Rect *, struct RTree_Rect *, struct RTree *)
```

$GISBASE/include/grass/rtree.h:207  def: ~/dev/vector/rtree/rect.c:606

## RTreeContains

```c
int RTreeContains(struct RTree_Rect *, struct RTree_Rect *, struct RTree *)
```

$GISBASE/include/grass/rtree.h:208  def: ~/dev/vector/rtree/rect.c:631

## RTreeCopyNode

```c
void RTreeCopyNode(struct RTree_Node *, struct RTree_Node *, struct RTree *)
```

$GISBASE/include/grass/rtree.h:213  def: ~/dev/vector/rtree/node.c:106

## RTreeCreateTree

```c
struct RTree *RTreeCreateTree(int, off_t, int)
```

$GISBASE/include/grass/rtree.h:203  def: ~/dev/vector/rtree/index.c:62

## RTreeDeleteRect

```c
int RTreeDeleteRect(struct RTree_Rect *, int, struct RTree *)
```

$GISBASE/include/grass/rtree.h:201  def: ~/dev/vector/rtree/index.c:351

## RTreeDestroyNode

```c
void RTreeDestroyNode(struct RTree_Node *, int)
```

$GISBASE/include/grass/rtree.h:215  def: ~/dev/vector/rtree/node.c:287

## RTreeDestroyTree

```c
void RTreeDestroyTree(struct RTree *)
```

$GISBASE/include/grass/rtree.h:205  def: ~/dev/vector/rtree/index.c:231

## RTreeFlushBuffer

```c
void RTreeFlushBuffer(struct RTree *)
```

$GISBASE/include/grass/rtree.h:227  def: ~/dev/vector/rtree/io.c:241

## RTreeFreeBoundary

```c
void RTreeFreeBoundary(struct RTree_Rect *r)
```

$GISBASE/include/grass/rtree.h:221  def: ~/dev/vector/rtree/rect.c:95

## RTreeFreeNode

```c
void RTreeFreeNode(struct RTree_Node *)
```

$GISBASE/include/grass/rtree.h:214  def: ~/dev/vector/rtree/node.c:92

## RTreeFreeRect

```c
void RTreeFreeRect(struct RTree_Rect *r)
```

$GISBASE/include/grass/rtree.h:219  def: ~/dev/vector/rtree/rect.c:60

## RTreeGetNodePos

```c
off_t RTreeGetNodePos(struct RTree *)
```

$GISBASE/include/grass/rtree.h:226  def: ~/dev/vector/rtree/io.c:71

## RTreeInitNode

```c
void RTreeInitNode(struct RTree *, struct RTree_Node *, int)
```

$GISBASE/include/grass/rtree.h:212  def: ~/dev/vector/rtree/node.c:59

## RTreeInsertRect

```c
int RTreeInsertRect(struct RTree_Rect *, int, struct RTree *)
```

$GISBASE/include/grass/rtree.h:190  def: ~/dev/vector/rtree/index.c:324

## RTreeOverlap

```c
int RTreeOverlap(struct RTree_Rect *, struct RTree_Rect *, struct RTree *)
```

$GISBASE/include/grass/rtree.h:206  def: ~/dev/vector/rtree/rect.c:587

## RTreePrintRect

```c
void RTreePrintRect(struct RTree_Rect *, int, struct RTree *)
```

$GISBASE/include/grass/rtree.h:202  def: ~/dev/vector/rtree/rect.c:301

## RTreeReadNode

```c
size_t RTreeReadNode(struct RTree_Node *, off_t, struct RTree *)
```

$GISBASE/include/grass/rtree.h:224  def: ~/dev/vector/rtree/io.c:94

## RTreeSearch

```c
int RTreeSearch(struct RTree *, struct RTree_Rect *, SearchHitCallback *, void *)
```

$GISBASE/include/grass/rtree.h:188  def: ~/dev/vector/rtree/index.c:307

## RTreeSetOverflow

```c
void RTreeSetOverflow(struct RTree *, char)
```

$GISBASE/include/grass/rtree.h:204  def: ~/dev/vector/rtree/index.c:214

## RTreeSetRect1D

```c
void RTreeSetRect1D(struct RTree_Rect *r, struct RTree *t, double x_min, double x_max)
```

$GISBASE/include/grass/rtree.h:191  def: ~/dev/vector/rtree/rect.c:125

## RTreeSetRect2D

```c
void RTreeSetRect2D(struct RTree_Rect *r, struct RTree *t, double x_min, double x_max, double y_min, double y_max)
```

$GISBASE/include/grass/rtree.h:193  def: ~/dev/vector/rtree/rect.c:146

## RTreeSetRect3D

```c
void RTreeSetRect3D(struct RTree_Rect *r, struct RTree *t, double x_min, double x_max, double y_min, double y_max, double z_min, double z_max)
```

$GISBASE/include/grass/rtree.h:195  def: ~/dev/vector/rtree/rect.c:171

## RTreeSetRect4D

```c
void RTreeSetRect4D(struct RTree_Rect *r, struct RTree *t, double x_min, double x_max, double y_min, double y_max, double z_min, double z_max, double t_min, double t_max)
```

$GISBASE/include/grass/rtree.h:198  def: ~/dev/vector/rtree/rect.c:201

## RTreeWriteNode

```c
size_t RTreeWriteNode(struct RTree_Node *, struct RTree *)
```

$GISBASE/include/grass/rtree.h:225  def: ~/dev/vector/rtree/io.c:174

## SearchHitCallback

```c
typedef int SearchHitCallback(int id, const struct RTree_Rect *rect, void *arg)
```

$GISBASE/include/grass/rtree.h:83

## rt_delete_fn

```c
typedef int rt_delete_fn(struct RTree_Rect *, union RTree_Child, struct RTree *)
```

$GISBASE/include/grass/rtree.h:91

## rt_insert_fn

```c
typedef int rt_insert_fn(struct RTree_Rect *, union RTree_Child, int, struct RTree *)
```

$GISBASE/include/grass/rtree.h:89

## rt_search_fn

```c
typedef int rt_search_fn(struct RTree *, struct RTree_Rect *, SearchHitCallback *, void *)
```

$GISBASE/include/grass/rtree.h:87

## rt_valid_child_fn

```c
typedef int rt_valid_child_fn(union RTree_Child *)
```

$GISBASE/include/grass/rtree.h:93

