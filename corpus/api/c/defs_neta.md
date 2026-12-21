# neta - `defs/neta.h`

23 documented prototypes. Header: `$GISBASE/include/grass/defs/neta.h`.

## NetA_add_point_on_node

```c
void NetA_add_point_on_node(struct Map_info *In, struct Map_info *Out, int node, struct line_cats *Cats)
```

$GISBASE/include/grass/defs/neta.h:24  def: ~/dev/vector/neta/utils.c:33

## NetA_articulation_points

```c
int NetA_articulation_points(dglGraph_s *graph, struct ilist *articulation_list)
```

$GISBASE/include/grass/defs/neta.h:6  def: ~/dev/vector/neta/articulation_point.c:31

## NetA_betweenness_closeness

```c
int NetA_betweenness_closeness(dglGraph_s *graph, double *betweenness, double *closeness)
```

$GISBASE/include/grass/defs/neta.h:37  def: ~/dev/vector/neta/centrality.c:124

## NetA_compute_bridges

```c
int NetA_compute_bridges(dglGraph_s *graph, struct ilist *bridge_list)
```

$GISBASE/include/grass/defs/neta.h:5  def: ~/dev/vector/neta/bridge.c:32

## NetA_degree_centrality

```c
void NetA_degree_centrality(dglGraph_s *graph, double *degree)
```

$GISBASE/include/grass/defs/neta.h:34  def: ~/dev/vector/neta/centrality.c:31

## NetA_distance_from_points

```c
int NetA_distance_from_points(dglGraph_s *graph, struct ilist *from, int *dst, dglInt32_t **prev)
```

$GISBASE/include/grass/defs/neta.h:41  def: ~/dev/vector/neta/path.c:39

## NetA_distance_to_points

```c
int NetA_distance_to_points(dglGraph_s *graph, struct ilist *to, int *dst, dglInt32_t **nxt)
```

$GISBASE/include/grass/defs/neta.h:43  def: ~/dev/vector/neta/path.c:137

## NetA_eigenvector_centrality

```c
int NetA_eigenvector_centrality(dglGraph_s *graph, int iterations, double error, double *eigenvector)
```

$GISBASE/include/grass/defs/neta.h:35  def: ~/dev/vector/neta/centrality.c:53

## NetA_find_path

```c
int NetA_find_path(dglGraph_s *graph, int from, int to, int *edges, struct ilist *list)
```

$GISBASE/include/grass/defs/neta.h:45  def: ~/dev/vector/neta/path.c:243

## NetA_flow

```c
int NetA_flow(dglGraph_s *graph, struct ilist *source_list, struct ilist *sink_list, int *flow)
```

$GISBASE/include/grass/defs/neta.h:17  def: ~/dev/vector/neta/flow.c:46

## NetA_get_node_costs

```c
int NetA_get_node_costs(struct Map_info *In, int layer, char *column, int *node_costs)
```

$GISBASE/include/grass/defs/neta.h:27  def: ~/dev/vector/neta/utils.c:105

## NetA_init_timetable_from_db

```c
int NetA_init_timetable_from_db(struct Map_info *In, int route_layer, int walk_layer, char *route_id, char *times, char *to_stop, char *walk_length, neta_timetable *timetable, int **route_ids, int **stop_ids)
```

$GISBASE/include/grass/defs/neta.h:80  def: ~/dev/vector/neta/timetables.c:116

## NetA_initialise_varray

```c
int NetA_initialise_varray(struct Map_info *In, int layer, int mask_type, char *where, char *cat, struct varray **varray)
```

$GISBASE/include/grass/defs/neta.h:31  def: ~/dev/vector/neta/utils.c:238

## NetA_min_cut

```c
int NetA_min_cut(dglGraph_s *graph, struct ilist *source_list, struct ilist *sink_list, int *flow, struct ilist *cut)
```

$GISBASE/include/grass/defs/neta.h:19  def: ~/dev/vector/neta/flow.c:176

## NetA_points_to_nodes

```c
void NetA_points_to_nodes(struct Map_info *In, struct ilist *point_list)
```

$GISBASE/include/grass/defs/neta.h:26  def: ~/dev/vector/neta/utils.c:72

## NetA_spanning_tree

```c
int NetA_spanning_tree(dglGraph_s *graph, struct ilist *tree_list)
```

$GISBASE/include/grass/defs/neta.h:14  def: ~/dev/vector/neta/spanningtree.c:89

## NetA_split_vertices

```c
int NetA_split_vertices(dglGraph_s *in, dglGraph_s *out, int *node_costs)
```

$GISBASE/include/grass/defs/neta.h:21  def: ~/dev/vector/neta/flow.c:268

## NetA_strongly_connected_components

```c
int NetA_strongly_connected_components(dglGraph_s *graph, int *component)
```

$GISBASE/include/grass/defs/neta.h:11  def: ~/dev/vector/neta/components.c:158

## NetA_timetable_get_route_time

```c
int NetA_timetable_get_route_time(neta_timetable *timetable, int stop, int route)
```

$GISBASE/include/grass/defs/neta.h:89  def: ~/dev/vector/neta/timetables.c:531

## NetA_timetable_result_release

```c
void NetA_timetable_result_release(neta_timetable_result *result)
```

$GISBASE/include/grass/defs/neta.h:91  def: ~/dev/vector/neta/timetables.c:547

## NetA_timetable_shortest_path

```c
int NetA_timetable_shortest_path(neta_timetable *timetable, int from_stop, int to_stop, int start_time, int min_change, int max_changes, int walking_change, neta_timetable_result *result)
```

$GISBASE/include/grass/defs/neta.h:85  def: ~/dev/vector/neta/timetables.c:389

## NetA_varray_to_nodes

```c
void NetA_varray_to_nodes(struct Map_info *map, struct varray *varray, struct ilist *nodes, int *nodes_to_features)
```

$GISBASE/include/grass/defs/neta.h:29  def: ~/dev/vector/neta/utils.c:182

## NetA_weakly_connected_components

```c
int NetA_weakly_connected_components(dglGraph_s *graph, int *component)
```

$GISBASE/include/grass/defs/neta.h:10  def: ~/dev/vector/neta/components.c:51

