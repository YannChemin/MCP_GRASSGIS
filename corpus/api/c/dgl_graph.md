# graph - `dgl/graph.h`

84 documented prototypes. Header: `$GISBASE/include/grass/dgl/graph.h`.

## dglAddEdge

```c
int dglAddEdge(dglGraph_s *pGraph, dglInt32_t nHead, dglInt32_t nTail, dglInt32_t nCost, dglInt32_t nEdge)
```

$GISBASE/include/grass/dgl/graph.h:310  def: ~/dev/vector/dglib/graph.c:574

## dglAddEdgeX

```c
int dglAddEdgeX(dglGraph_s *pGraph, dglInt32_t nHead, dglInt32_t nTail, dglInt32_t nCost, dglInt32_t nEdge, void *pvFnodeAttr, void *pvTnodeAttr, void *pvEdgeAttr, dglInt32_t nFlags)
```

$GISBASE/include/grass/dgl/graph.h:313  def: ~/dev/vector/dglib/graph.c:608

## dglAddNode

```c
int dglAddNode(dglGraph_s *pGraph, dglInt32_t nNodeId, void *pvNodeAttr, dglInt32_t nFlags)
```

$GISBASE/include/grass/dgl/graph.h:279  def: ~/dev/vector/dglib/graph.c:643

## dglDelEdge

```c
int dglDelEdge(dglGraph_s *pGraph, dglInt32_t nEdgeId)
```

$GISBASE/include/grass/dgl/graph.h:308  def: ~/dev/vector/dglib/graph.c:557

## dglDelNode

```c
int dglDelNode(dglGraph_s *pGraph, dglInt32_t nNodeId)
```

$GISBASE/include/grass/dgl/graph.h:281  def: ~/dev/vector/dglib/graph.c:666

## dglDepthComponents

```c
int dglDepthComponents(dglGraph_s *pgraphInput, dglGraph_s *pgraphComponents, int cgraphComponents, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph.h:372  def: ~/dev/vector/dglib/graph.c:854

## dglDepthSpanning

```c
int dglDepthSpanning(dglGraph_s *pgraphInput, dglGraph_s *pgraphOutput, dglInt32_t nVertexNode, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph.h:368  def: ~/dev/vector/dglib/graph.c:792

## dglEdgeGet_Attr

```c
dglInt32_t *dglEdgeGet_Attr(dglGraph_s *pGraph, dglInt32_t *pnEdge)
```

$GISBASE/include/grass/dgl/graph.h:303  def: ~/dev/vector/dglib/graph.c:499

## dglEdgeGet_Cost

```c
dglInt32_t dglEdgeGet_Cost(dglGraph_s *pGraph, dglInt32_t *pnEdge)
```

$GISBASE/include/grass/dgl/graph.h:300  def: ~/dev/vector/dglib/graph.c:391

## dglEdgeGet_Head

```c
dglInt32_t *dglEdgeGet_Head(dglGraph_s *pGraph, dglInt32_t *pnEdge)
```

$GISBASE/include/grass/dgl/graph.h:301  def: ~/dev/vector/dglib/graph.c:431

## dglEdgeGet_Id

```c
dglInt32_t dglEdgeGet_Id(dglGraph_s *pGraph, dglInt32_t *pnEdge)
```

$GISBASE/include/grass/dgl/graph.h:299  def: ~/dev/vector/dglib/graph.c:411

## dglEdgeGet_Tail

```c
dglInt32_t *dglEdgeGet_Tail(dglGraph_s *pGraph, dglInt32_t *pnEdge)
```

$GISBASE/include/grass/dgl/graph.h:302  def: ~/dev/vector/dglib/graph.c:465

## dglEdgeSet_Attr

```c
int dglEdgeSet_Attr(dglGraph_s *pGraph, dglInt32_t *pnAttr, dglInt32_t *pnEdge)
```

$GISBASE/include/grass/dgl/graph.h:304  def: ~/dev/vector/dglib/graph.c:519

## dglEdge_T_First

```c
dglInt32_t *dglEdge_T_First(dglEdgeTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph.h:439  def: ~/dev/vector/dglib/graph.c:1395

## dglEdge_T_Initialize

```c
int dglEdge_T_Initialize(dglEdgeTraverser_s *pTraverser, dglGraph_s *pGraph, dglEdgePrioritizer_s *pEdgePrioritizer)
```

$GISBASE/include/grass/dgl/graph.h:436  def: ~/dev/vector/dglib/graph.c:1363

## dglEdge_T_Next

```c
dglInt32_t *dglEdge_T_Next(dglEdgeTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph.h:440  def: ~/dev/vector/dglib/graph.c:1410

## dglEdge_T_Release

```c
void dglEdge_T_Release(dglEdgeTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph.h:438  def: ~/dev/vector/dglib/graph.c:1379

## dglEdgesetGet_EdgeCount

```c
dglInt32_t dglEdgesetGet_EdgeCount(dglGraph_s *pGraph, dglInt32_t *pnOutEdgeset)
```

$GISBASE/include/grass/dgl/graph.h:296  def: ~/dev/vector/dglib/graph.c:371

## dglEdgeset_T_First

```c
dglInt32_t *dglEdgeset_T_First(dglEdgesetTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph.h:430  def: ~/dev/vector/dglib/graph.c:1445

## dglEdgeset_T_Initialize

```c
int dglEdgeset_T_Initialize(dglEdgesetTraverser_s *pTraverser, dglGraph_s *pGraph, dglInt32_t *pnEdgeset)
```

$GISBASE/include/grass/dgl/graph.h:427  def: ~/dev/vector/dglib/graph.c:1425

## dglEdgeset_T_Next

```c
dglInt32_t *dglEdgeset_T_Next(dglEdgesetTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph.h:431  def: ~/dev/vector/dglib/graph.c:1460

## dglEdgeset_T_Release

```c
void dglEdgeset_T_Release(dglEdgesetTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph.h:429  def: ~/dev/vector/dglib/graph.c:1441

## dglErrno

```c
int dglErrno(dglGraph_s *pgraph)
```

$GISBASE/include/grass/dgl/graph.h:383  def: ~/dev/vector/dglib/graph.c:1085

## dglFlatten

```c
int dglFlatten(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:272  def: ~/dev/vector/dglib/graph.c:126

## dglFreeSPReport

```c
void dglFreeSPReport(dglGraph_s *pGraph, dglSPReport_s *pSPReport)
```

$GISBASE/include/grass/dgl/graph.h:366  def: ~/dev/vector/dglib/graph.c:1037

## dglGetEdge

```c
dglInt32_t *dglGetEdge(dglGraph_s *pGraph, dglInt32_t nEdgeId)
```

$GISBASE/include/grass/dgl/graph.h:306  def: ~/dev/vector/dglib/graph.c:540

## dglGetNode

```c
dglInt32_t *dglGetNode(dglGraph_s *pGraph, dglInt32_t nNodeId)
```

$GISBASE/include/grass/dgl/graph.h:278  def: ~/dev/vector/dglib/graph.c:141

## dglGet_AloneNodeCount

```c
int dglGet_AloneNodeCount(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:397  def: ~/dev/vector/dglib/graph.c:1186

## dglGet_Cost

```c
dglInt64_t dglGet_Cost(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:404  def: ~/dev/vector/dglib/graph.c:1241

## dglGet_EdgeAttrSize

```c
int dglGet_EdgeAttrSize(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:393  def: ~/dev/vector/dglib/graph.c:1166

## dglGet_EdgeCount

```c
int dglGet_EdgeCount(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:398  def: ~/dev/vector/dglib/graph.c:1191

## dglGet_EdgePrioritizer

```c
dglEdgePrioritizer_s *dglGet_EdgePrioritizer(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:410  def: ~/dev/vector/dglib/graph.c:1271

## dglGet_EdgeSize

```c
int dglGet_EdgeSize(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:403  def: ~/dev/vector/dglib/graph.c:1226

## dglGet_Endianess

```c
int dglGet_Endianess(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:391  def: ~/dev/vector/dglib/graph.c:1156

## dglGet_Family

```c
dglInt32_t dglGet_Family(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:406  def: ~/dev/vector/dglib/graph.c:1251

## dglGet_HeadNodeCount

```c
int dglGet_HeadNodeCount(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:395  def: ~/dev/vector/dglib/graph.c:1176

## dglGet_NodeAttrSize

```c
int dglGet_NodeAttrSize(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:392  def: ~/dev/vector/dglib/graph.c:1161

## dglGet_NodeCount

```c
int dglGet_NodeCount(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:394  def: ~/dev/vector/dglib/graph.c:1171

## dglGet_NodePrioritizer

```c
dglNodePrioritizer_s *dglGet_NodePrioritizer(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:411  def: ~/dev/vector/dglib/graph.c:1276

## dglGet_NodeSize

```c
int dglGet_NodeSize(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:402  def: ~/dev/vector/dglib/graph.c:1211

## dglGet_Opaque

```c
dglInt32_t *dglGet_Opaque(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:400  def: ~/dev/vector/dglib/graph.c:1201

## dglGet_Options

```c
dglInt32_t dglGet_Options(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:408  def: ~/dev/vector/dglib/graph.c:1261

## dglGet_State

```c
int dglGet_State(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:399  def: ~/dev/vector/dglib/graph.c:1196

## dglGet_TailNodeCount

```c
int dglGet_TailNodeCount(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:396  def: ~/dev/vector/dglib/graph.c:1181

## dglGet_Version

```c
int dglGet_Version(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:389  def: ~/dev/vector/dglib/graph.c:1147

## dglIOContextInitialize

```c
int dglIOContextInitialize(dglGraph_s *, dglIOContext_s *)
```

$GISBASE/include/grass/dgl/graph.h:333  def: ~/dev/vector/dglib/graph.c:1488

## dglIOContextRelease

```c
void dglIOContextRelease(dglIOContext_s *)
```

$GISBASE/include/grass/dgl/graph.h:334  def: ~/dev/vector/dglib/graph.c:1498

## dglInitialize

```c
int dglInitialize(dglGraph_s *pGraph, dglByte_t Version, dglInt32_t NodeAttrSize, dglInt32_t EdgeAttrSize, dglInt32_t *pOpaqueSet)
```

$GISBASE/include/grass/dgl/graph.h:267  def: ~/dev/vector/dglib/graph.c:41

## dglInitializeSPCache

```c
int dglInitializeSPCache(dglGraph_s *pgraph, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph.h:364  def: ~/dev/vector/dglib/graph.c:1053

## dglMinimumSpanning

```c
int dglMinimumSpanning(dglGraph_s *pgraphInput, dglGraph_s *pgraphOutput, dglInt32_t nVertexNode, dglSpanClip_fn fnClip, void *pvClipArg)
```

$GISBASE/include/grass/dgl/graph.h:376  def: ~/dev/vector/dglib/graph.c:995

## dglNodeGet_Attr

```c
dglInt32_t *dglNodeGet_Attr(dglGraph_s *pGraph, dglInt32_t *pnNode)
```

$GISBASE/include/grass/dgl/graph.h:286  def: ~/dev/vector/dglib/graph.c:237

## dglNodeGet_Id

```c
dglInt32_t dglNodeGet_Id(dglGraph_s *pGraph, dglInt32_t *pnNode)
```

$GISBASE/include/grass/dgl/graph.h:282  def: ~/dev/vector/dglib/graph.c:197

## dglNodeGet_InDegree

```c
int dglNodeGet_InDegree(dglGraph_s *pGraph, dglInt32_t *pnNode)
```

$GISBASE/include/grass/dgl/graph.h:289  def: ~/dev/vector/dglib/graph.c:275

## dglNodeGet_InEdgeset

```c
dglInt32_t *dglNodeGet_InEdgeset(dglGraph_s *pGraph, dglInt32_t *pnNode)
```

$GISBASE/include/grass/dgl/graph.h:284  def: ~/dev/vector/dglib/graph.c:174

## dglNodeGet_OutDegree

```c
int dglNodeGet_OutDegree(dglGraph_s *pGraph, dglInt32_t *pnNode)
```

$GISBASE/include/grass/dgl/graph.h:290  def: ~/dev/vector/dglib/graph.c:306

## dglNodeGet_OutEdgeset

```c
dglInt32_t *dglNodeGet_OutEdgeset(dglGraph_s *pGraph, dglInt32_t *pnNode)
```

$GISBASE/include/grass/dgl/graph.h:283  def: ~/dev/vector/dglib/graph.c:156

## dglNodeGet_Status

```c
dglInt32_t dglNodeGet_Status(dglGraph_s *pGraph, dglInt32_t *pnNode)
```

$GISBASE/include/grass/dgl/graph.h:285  def: ~/dev/vector/dglib/graph.c:217

## dglNodeGet_Valence

```c
int dglNodeGet_Valence(dglGraph_s *pGraph, dglInt32_t *pnNode)
```

$GISBASE/include/grass/dgl/graph.h:291  def: ~/dev/vector/dglib/graph.c:339

## dglNodeSet_Attr

```c
void dglNodeSet_Attr(dglGraph_s *pGraph, dglInt32_t *pnNode, dglInt32_t *pnAttr)
```

$GISBASE/include/grass/dgl/graph.h:287  def: ~/dev/vector/dglib/graph.c:256

## dglNode_T_Find

```c
dglInt32_t *dglNode_T_Find(dglNodeTraverser_s *pTraverser, dglInt32_t nNodeId)
```

$GISBASE/include/grass/dgl/graph.h:422  def: ~/dev/vector/dglib/graph.c:1345

## dglNode_T_First

```c
dglInt32_t *dglNode_T_First(dglNodeTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph.h:418  def: ~/dev/vector/dglib/graph.c:1315

## dglNode_T_Initialize

```c
int dglNode_T_Initialize(dglNodeTraverser_s *pTraverser, dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:416  def: ~/dev/vector/dglib/graph.c:1284

## dglNode_T_Last

```c
dglInt32_t *dglNode_T_Last(dglNodeTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph.h:419

## dglNode_T_Next

```c
dglInt32_t *dglNode_T_Next(dglNodeTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph.h:420  def: ~/dev/vector/dglib/graph.c:1330

## dglNode_T_Prev

```c
dglInt32_t *dglNode_T_Prev(dglNodeTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph.h:421

## dglNode_T_Release

```c
void dglNode_T_Release(dglNodeTraverser_s *pTraverser)
```

$GISBASE/include/grass/dgl/graph.h:417  def: ~/dev/vector/dglib/graph.c:1299

## dglRead

```c
int dglRead(dglGraph_s *pGraph, int fd)
```

$GISBASE/include/grass/dgl/graph.h:321  def: ~/dev/vector/dglib/graph.c:710

## dglReadChunk

```c
int dglReadChunk(dglIOContext_s *, dglByte_t *pbChunk, int cbChunk)
```

$GISBASE/include/grass/dgl/graph.h:343  def: ~/dev/vector/dglib/graph.c:1615

## dglRelease

```c
int dglRelease(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:270  def: ~/dev/vector/dglib/graph.c:96

## dglReleaseSPCache

```c
void dglReleaseSPCache(dglGraph_s *pgraph, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph.h:365  def: ~/dev/vector/dglib/graph.c:1068

## dglResetStats

```c
void dglResetStats(dglGraph_s *pgraph)
```

$GISBASE/include/grass/dgl/graph.h:273  def: ~/dev/vector/dglib/graph.c:31

## dglSet_Cost

```c
void dglSet_Cost(dglGraph_s *pGraph, dglInt64_t nnCost)
```

$GISBASE/include/grass/dgl/graph.h:405  def: ~/dev/vector/dglib/graph.c:1246

## dglSet_Family

```c
void dglSet_Family(dglGraph_s *pGraph, dglInt32_t nFamily)
```

$GISBASE/include/grass/dgl/graph.h:407  def: ~/dev/vector/dglib/graph.c:1256

## dglSet_Opaque

```c
void dglSet_Opaque(dglGraph_s *pGraph, dglInt32_t *pOpaque)
```

$GISBASE/include/grass/dgl/graph.h:401  def: ~/dev/vector/dglib/graph.c:1206

## dglSet_Options

```c
void dglSet_Options(dglGraph_s *pGraph, dglInt32_t nOptions)
```

$GISBASE/include/grass/dgl/graph.h:409  def: ~/dev/vector/dglib/graph.c:1266

## dglSet_Version

```c
void dglSet_Version(dglGraph_s *pGraph, int Version)
```

$GISBASE/include/grass/dgl/graph.h:390  def: ~/dev/vector/dglib/graph.c:1151

## dglShortestDistance

```c
int dglShortestDistance(dglGraph_s *pGraph, dglInt32_t *pnDistance, dglInt32_t nStartNode, dglInt32_t nDestinationNode, dglSPClip_fn fnClip, void *pvClipArg, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph.h:355  def: ~/dev/vector/dglib/graph.c:765

## dglShortestDistanceGraph

```c
int dglShortestDistanceGraph(dglGraph_s *pGraph, dglGraph_s *pGraphOut, dglInt32_t nStartNode, dglInt32_t nDestinationNode, dglSPClip_fn fnClip, void *pvClipArg, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph.h:359

## dglShortestPath

```c
int dglShortestPath(dglGraph_s *pGraph, dglSPReport_s **ppReport, dglInt32_t nStartNode, dglInt32_t nDestinationNode, dglSPClip_fn fnClip, void *pvClipArg, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph.h:348  def: ~/dev/vector/dglib/graph.c:739

## dglShortestPathGraph

```c
int dglShortestPathGraph(dglGraph_s *pGraph, dglGraph_s *pGraphOut, dglInt32_t nStartNode, dglInt32_t nDestinationNode, dglSPClip_fn fnClip, void *pvClipArg, dglSPCache_s *pCache)
```

$GISBASE/include/grass/dgl/graph.h:351

## dglStrerror

```c
char *dglStrerror(dglGraph_s *pgraph)
```

$GISBASE/include/grass/dgl/graph.h:384  def: ~/dev/vector/dglib/graph.c:1090

## dglUnflatten

```c
int dglUnflatten(dglGraph_s *pGraph)
```

$GISBASE/include/grass/dgl/graph.h:271  def: ~/dev/vector/dglib/graph.c:111

## dglWrite

```c
int dglWrite(dglGraph_s *pGraph, int fd)
```

$GISBASE/include/grass/dgl/graph.h:320  def: ~/dev/vector/dglib/graph.c:688

## dglWriteChunk

```c
int dglWriteChunk(dglIOContext_s *, dglWriteChunk_fn, void *pvArg)
```

$GISBASE/include/grass/dgl/graph.h:342  def: ~/dev/vector/dglib/graph.c:1502

