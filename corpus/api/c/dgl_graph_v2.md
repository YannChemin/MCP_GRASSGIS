# graph_v2 - `dgl/graph_v2.h`

40 documented prototypes. Header: `$GISBASE/include/grass/dgl/graph_v2.h`.

## dgl_add_edge_V2

```c
int dgl_add_edge_V2(dglGraph_s *pgraph, dglInt32_t nHead, dglInt32_t nTail, dglInt32_t nCost, dglInt32_t nEdge, void *pvHeadAttr, void *pvTailAttr, void *pvEdgeAttr, dglInt32_t nFlags)
```

$GISBASE/include/grass/dgl/graph_v2.h:120

## dgl_add_node_V2

```c
int dgl_add_node_V2(dglGraph_s *pgraph, dglInt32_t nId, void *pvNodeAttr, dglInt32_t nFlags)
```

$GISBASE/include/grass/dgl/graph_v2.h:172

## dgl_del_edge_V2

```c
int dgl_del_edge_V2(dglGraph_s *pgraph, dglInt32_t nId)
```

$GISBASE/include/grass/dgl/graph_v2.h:182

## dgl_del_node_V2

```c
int dgl_del_node_V2(dglGraph_s *pgraph, dglInt32_t nId)
```

$GISBASE/include/grass/dgl/graph_v2.h:178

## dgl_del_node_inedge_V2

```c
int dgl_del_node_inedge_V2(dglGraph_s *pgraph, dglInt32_t nNode, dglInt32_t nEdge)
```

$GISBASE/include/grass/dgl/graph_v2.h:176

## dgl_del_node_outedge_V2

```c
int dgl_del_node_outedge_V2(dglGraph_s *pgraph, dglInt32_t nNode, dglInt32_t nEdge)
```

$GISBASE/include/grass/dgl/graph_v2.h:174

## dgl_depthfirst_spanning_V2

```c
int dgl_depthfirst_spanning_V2(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, void *pvVisited, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v2.h:158  def: ~/dev/vector/dglib/graph_v2.c:64

## dgl_dijkstra_V2

```c
int dgl_dijkstra_V2(dglGraph_s *pgraph, dglSPReport_s **ppReport, dglInt32_t *pDistance, dglInt32_t nStart, dglInt32_t nDestination, dglSPClip_fn fnClip, void *pvClipArg, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph_v2.h:143  def: ~/dev/vector/dglib/graph_v2.c:49

## dgl_dijkstra_V2_FLAT

```c
int dgl_dijkstra_V2_FLAT(dglGraph_s *pgraph, dglSPReport_s **ppReport, dglInt32_t *pDistance, dglInt32_t nStart, dglInt32_t nDestination, dglSPClip_fn fnClip, void *pvClipArg, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph_v2.h:139

## dgl_dijkstra_V2_TREE

```c
int dgl_dijkstra_V2_TREE(dglGraph_s *pgraph, dglSPReport_s **ppReport, dglInt32_t *pDistance, dglInt32_t nStart, dglInt32_t nDestination, dglSPClip_fn fnClip, void *pvClipArg, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph_v2.h:135

## dgl_edge_t_first_V2

```c
dglInt32_t *dgl_edge_t_first_V2(dglEdgeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v2.h:209

## dgl_edge_t_initialize_V2

```c
int dgl_edge_t_initialize_V2(dglGraph_s *pGraph, dglEdgeTraverser_s *pTraverser, dglEdgePrioritizer_s *pEP)
```

$GISBASE/include/grass/dgl/graph_v2.h:206

## dgl_edge_t_next_V2

```c
dglInt32_t *dgl_edge_t_next_V2(dglEdgeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v2.h:210

## dgl_edge_t_release_V2

```c
void dgl_edge_t_release_V2(dglEdgeTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph_v2.h:208

## dgl_edgeset_t_first_V2

```c
dglInt32_t *dgl_edgeset_t_first_V2(dglEdgesetTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph_v2.h:203

## dgl_edgeset_t_initialize_V2

```c
int dgl_edgeset_t_initialize_V2(dglGraph_s *pGraph, dglEdgesetTraverser_s *pTraverser, dglInt32_t *pnEdgeset)
```

$GISBASE/include/grass/dgl/graph_v2.h:199

## dgl_edgeset_t_next_V2

```c
dglInt32_t *dgl_edgeset_t_next_V2(dglEdgesetTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph_v2.h:204

## dgl_edgeset_t_release_V2

```c
void dgl_edgeset_t_release_V2(dglEdgesetTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph_v2.h:202

## dgl_flatten_V2

```c
int dgl_flatten_V2(dglGraph_s *pgraph)
```

$GISBASE/include/grass/dgl/graph_v2.h:125

## dgl_get_edge_V2

```c
dglInt32_t *dgl_get_edge_V2(dglGraph_s *pgraph, dglInt32_t nId)
```

$GISBASE/include/grass/dgl/graph_v2.h:181

## dgl_get_node_V2

```c
dglInt32_t *dgl_get_node_V2(dglGraph_s *pgraph, dglInt32_t nId)
```

$GISBASE/include/grass/dgl/graph_v2.h:179

## dgl_getnode_inedgeset_V2

```c
dglInt32_t *dgl_getnode_inedgeset_V2(dglGraph_s *pgraph, dglInt32_t *pnode)
```

$GISBASE/include/grass/dgl/graph_v2.h:185

## dgl_getnode_outedgeset_V2

```c
dglInt32_t *dgl_getnode_outedgeset_V2(dglGraph_s *pgraph, dglInt32_t *pnode)
```

$GISBASE/include/grass/dgl/graph_v2.h:184

## dgl_initialize_V2

```c
int dgl_initialize_V2(dglGraph_s *pgraph)
```

$GISBASE/include/grass/dgl/graph_v2.h:126  def: ~/dev/vector/dglib/graph_v2.c:92

## dgl_minimum_spanning_V2

```c
int dgl_minimum_spanning_V2(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v2.h:168  def: ~/dev/vector/dglib/graph_v2.c:78

## dgl_node_t_find_V2

```c
dglInt32_t *dgl_node_t_find_V2(dglNodeTraverser_s *pT, dglInt32_t nId)
```

$GISBASE/include/grass/dgl/graph_v2.h:194

## dgl_node_t_first_V2

```c
dglInt32_t *dgl_node_t_first_V2(dglNodeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v2.h:192

## dgl_node_t_initialize_V2

```c
int dgl_node_t_initialize_V2(dglGraph_s *pGraph, dglNodeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v2.h:190

## dgl_node_t_next_V2

```c
dglInt32_t *dgl_node_t_next_V2(dglNodeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v2.h:193

## dgl_node_t_release_V2

```c
void dgl_node_t_release_V2(dglNodeTraverser_s *pT)
```

$GISBASE/include/grass/dgl/graph_v2.h:191

## dgl_read_V2

```c
int dgl_read_V2(dglGraph_s *pgraph, int fd, int version)
```

$GISBASE/include/grass/dgl/graph_v2.h:129  def: ~/dev/vector/dglib/graph_v2.c:226

## dgl_release_V2

```c
int dgl_release_V2(dglGraph_s *pgraph)
```

$GISBASE/include/grass/dgl/graph_v2.h:127  def: ~/dev/vector/dglib/graph_v2.c:111

## dgl_sp_cache_initialize_V2

```c
int dgl_sp_cache_initialize_V2(dglGraph_s *pgraph, dglSPCache_s *pCache, dglInt32_t nStart)
```

$GISBASE/include/grass/dgl/graph_v2.h:131

## dgl_sp_cache_release_V2

```c
void dgl_sp_cache_release_V2(dglGraph_s *pgraph, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph_v2.h:133

## dgl_span_depthfirst_spanning_V2_FLAT

```c
int dgl_span_depthfirst_spanning_V2_FLAT(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, void *pvVisited, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v2.h:153

## dgl_span_depthfirst_spanning_V2_TREE

```c
int dgl_span_depthfirst_spanning_V2_TREE(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, void *pvVisited, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v2.h:148

## dgl_span_minimum_spanning_V2_FLAT

```c
int dgl_span_minimum_spanning_V2_FLAT(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v2.h:165

## dgl_span_minimum_spanning_V2_TREE

```c
int dgl_span_minimum_spanning_V2_TREE(dglGraph_s *pgraphIn, dglGraph_s *pgraphOut, dglInt32_t nVertex, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph_v2.h:162

## dgl_unflatten_V2

```c
int dgl_unflatten_V2(dglGraph_s *pgraph)
```

$GISBASE/include/grass/dgl/graph_v2.h:124

## dgl_write_V2

```c
int dgl_write_V2(dglGraph_s *pgraph, int fd)
```

$GISBASE/include/grass/dgl/graph_v2.h:128  def: ~/dev/vector/dglib/graph_v2.c:131

