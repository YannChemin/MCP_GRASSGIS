# graph_v1 - `dgl/graph_v1.h`

37 documented prototypes. Header: `$GISBASE/include/grass/dgl/graph_v1.h`.

## dgl_add_edge_V1

```c
int dgl_add_edge_V1(dglGraph_s *pgraph, dglInt32_t nHead, dglInt32_t nTail, dglInt32_t nCost, dglInt32_t nEdge, void *pvHeadAttr, void *pvTailAttr, void *pvEdgeAttr, dglInt32_t nFlags)
```

$GISBASE/include/grass/dgl/graph_v1.h:120

## dgl_add_node_V1

```c
int dgl_add_node_V1(dglGraph_s *pgraph, dglInt32_t nId, void *pvNodeAttr, dglInt32_t nFlags)
```

$GISBASE/include/grass/dgl/graph_v1.h:172

## dgl_del_edge_V1

```c
int dgl_del_edge_V1(dglGraph_s *pgraph, dglInt32_t nId)
```

$GISBASE/include/grass/dgl/graph_v1.h:178

## dgl_del_node_V1

```c
int dgl_del_node_V1(dglGraph_s *pgraph, dglInt32_t nId)
```

$GISBASE/include/grass/dgl/graph_v1.h:174

## dgl_depthfirst_spanning_V1

```c
int dgl_depthfirst_spanning_V1(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, void *pvVisited, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v1.h:158  def: ~/dev/vector/dglib/graph_v1.c:64

## dgl_dijkstra_V1

```c
int dgl_dijkstra_V1(dglGraph_s *pgraph, dglSPReport_s **ppReport, dglInt32_t *pDistance, dglInt32_t nStart, dglInt32_t nDestination, dglSPClip_fn fnClip, void *pvClipArg, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph_v1.h:143  def: ~/dev/vector/dglib/graph_v1.c:49

## dgl_dijkstra_V1_FLAT

```c
int dgl_dijkstra_V1_FLAT(dglGraph_s *pgraph, dglSPReport_s **ppReport, dglInt32_t *pDistance, dglInt32_t nStart, dglInt32_t nDestination, dglSPClip_fn fnClip, void *pvClipArg, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph_v1.h:139

## dgl_dijkstra_V1_TREE

```c
int dgl_dijkstra_V1_TREE(dglGraph_s *pgraph, dglSPReport_s **ppReport, dglInt32_t *pDistance, dglInt32_t nStart, dglInt32_t nDestination, dglSPClip_fn fnClip, void *pvClipArg, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph_v1.h:135

## dgl_edge_t_first_V1

```c
dglInt32_t *dgl_edge_t_first_V1(dglEdgeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v1.h:204

## dgl_edge_t_initialize_V1

```c
int dgl_edge_t_initialize_V1(dglGraph_s *pGraph, dglEdgeTraverser_s *pTraverser, dglEdgePrioritizer_s *pEP)
```

$GISBASE/include/grass/dgl/graph_v1.h:201

## dgl_edge_t_next_V1

```c
dglInt32_t *dgl_edge_t_next_V1(dglEdgeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v1.h:205

## dgl_edge_t_release_V1

```c
void dgl_edge_t_release_V1(dglEdgeTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph_v1.h:203

## dgl_edgeset_t_first_V1

```c
dglInt32_t *dgl_edgeset_t_first_V1(dglEdgesetTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph_v1.h:198

## dgl_edgeset_t_initialize_V1

```c
int dgl_edgeset_t_initialize_V1(dglGraph_s *pGraph, dglEdgesetTraverser_s *pTraverser, dglInt32_t *pnEdgeset)
```

$GISBASE/include/grass/dgl/graph_v1.h:194

## dgl_edgeset_t_next_V1

```c
dglInt32_t *dgl_edgeset_t_next_V1(dglEdgesetTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph_v1.h:199

## dgl_edgeset_t_release_V1

```c
void dgl_edgeset_t_release_V1(dglEdgesetTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph_v1.h:197

## dgl_flatten_V1

```c
int dgl_flatten_V1(dglGraph_s *pgraph)
```

$GISBASE/include/grass/dgl/graph_v1.h:125

## dgl_get_edge_V1

```c
dglInt32_t *dgl_get_edge_V1(dglGraph_s *pgraph, dglInt32_t nId)
```

$GISBASE/include/grass/dgl/graph_v1.h:177

## dgl_get_node_V1

```c
dglInt32_t *dgl_get_node_V1(dglGraph_s *pgraph, dglInt32_t nId)
```

$GISBASE/include/grass/dgl/graph_v1.h:175

## dgl_getnode_outedgeset_V1

```c
dglInt32_t *dgl_getnode_outedgeset_V1(dglGraph_s *pgraph, dglInt32_t *pnode)
```

$GISBASE/include/grass/dgl/graph_v1.h:180

## dgl_initialize_V1

```c
int dgl_initialize_V1(dglGraph_s *pgraph)
```

$GISBASE/include/grass/dgl/graph_v1.h:126  def: ~/dev/vector/dglib/graph_v1.c:92

## dgl_minimum_spanning_V1

```c
int dgl_minimum_spanning_V1(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v1.h:168  def: ~/dev/vector/dglib/graph_v1.c:78

## dgl_node_t_find_V1

```c
dglInt32_t *dgl_node_t_find_V1(dglNodeTraverser_s *pT, dglInt32_t nId)
```

$GISBASE/include/grass/dgl/graph_v1.h:189

## dgl_node_t_first_V1

```c
dglInt32_t *dgl_node_t_first_V1(dglNodeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v1.h:187

## dgl_node_t_initialize_V1

```c
int dgl_node_t_initialize_V1(dglGraph_s *pGraph, dglNodeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v1.h:185

## dgl_node_t_next_V1

```c
dglInt32_t *dgl_node_t_next_V1(dglNodeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v1.h:188

## dgl_node_t_release_V1

```c
void dgl_node_t_release_V1(dglNodeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v1.h:186

## dgl_read_V1

```c
int dgl_read_V1(dglGraph_s *pgraph, int fd)
```

$GISBASE/include/grass/dgl/graph_v1.h:129  def: ~/dev/vector/dglib/graph_v1.c:220

## dgl_release_V1

```c
int dgl_release_V1(dglGraph_s *pgraph)
```

$GISBASE/include/grass/dgl/graph_v1.h:127  def: ~/dev/vector/dglib/graph_v1.c:105

## dgl_sp_cache_initialize_V1

```c
int dgl_sp_cache_initialize_V1(dglGraph_s *pgraph, dglSPCache_s *pCache, dglInt32_t nStart)
```

$GISBASE/include/grass/dgl/graph_v1.h:131

## dgl_sp_cache_release_V1

```c
void dgl_sp_cache_release_V1(dglGraph_s *pgraph, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph_v1.h:133

## dgl_span_depthfirst_spanning_V1_FLAT

```c
int dgl_span_depthfirst_spanning_V1_FLAT(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, void *pvVisited, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v1.h:153

## dgl_span_depthfirst_spanning_V1_TREE

```c
int dgl_span_depthfirst_spanning_V1_TREE(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, void *pvVisited, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v1.h:148

## dgl_span_minimum_spanning_V1_FLAT

```c
int dgl_span_minimum_spanning_V1_FLAT(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v1.h:165

## dgl_span_minimum_spanning_V1_TREE

```c
int dgl_span_minimum_spanning_V1_TREE(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v1.h:162

## dgl_unflatten_V1

```c
int dgl_unflatten_V1(dglGraph_s *pgraph)
```

$GISBASE/include/grass/dgl/graph_v1.h:124

## dgl_write_V1

```c
int dgl_write_V1(dglGraph_s *pgraph, int fd)
```

$GISBASE/include/grass/dgl/graph_v1.h:128  def: ~/dev/vector/dglib/graph_v1.c:125

