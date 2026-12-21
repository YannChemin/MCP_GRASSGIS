# lib/cluster - `defs/cluster.h`

19 documented prototypes. Header: `$GISBASE/include/grass/defs/cluster.h`.

## I_cluster_assign

```c
int I_cluster_assign(struct Cluster *, int *)
```

$GISBASE/include/grass/defs/cluster.h:5  def: ~/dev/cluster/c_assign.c:24

## I_cluster_begin

```c
int I_cluster_begin(struct Cluster *, int)
```

$GISBASE/include/grass/defs/cluster.h:8  def: ~/dev/cluster/c_begin.c:26

## I_cluster_begin_point_set

```c
int I_cluster_begin_point_set(struct Cluster *, int)
```

$GISBASE/include/grass/defs/cluster.h:34  def: ~/dev/cluster/c_point.c:69

## I_cluster_clear

```c
int I_cluster_clear(struct Cluster *)
```

$GISBASE/include/grass/defs/cluster.h:11  def: ~/dev/cluster/c_clear.c:21

## I_cluster_distinct

```c
int I_cluster_distinct(struct Cluster *, double)
```

$GISBASE/include/grass/defs/cluster.h:14  def: ~/dev/cluster/c_distinct.c:22

## I_cluster_end_point_set

```c
int I_cluster_end_point_set(struct Cluster *, int)
```

$GISBASE/include/grass/defs/cluster.h:36  def: ~/dev/cluster/c_point.c:107

## I_cluster_exec

```c
int I_cluster_exec(struct Cluster *, int, int, double, double, int, int (*)(struct Cluster *, int), int *)
```

$GISBASE/include/grass/defs/cluster.h:17  def: ~/dev/cluster/c_exec.c:30

## I_cluster_exec_allocate

```c
int I_cluster_exec_allocate(struct Cluster *)
```

$GISBASE/include/grass/defs/cluster.h:20  def: ~/dev/cluster/c_execmem.c:22

## I_cluster_exec_free

```c
int I_cluster_exec_free(struct Cluster *)
```

$GISBASE/include/grass/defs/cluster.h:21  def: ~/dev/cluster/c_execmem.c:51

## I_cluster_means

```c
int I_cluster_means(struct Cluster *)
```

$GISBASE/include/grass/defs/cluster.h:24  def: ~/dev/cluster/c_means.c:22

## I_cluster_merge

```c
int I_cluster_merge(struct Cluster *)
```

$GISBASE/include/grass/defs/cluster.h:27  def: ~/dev/cluster/c_merge.c:21

## I_cluster_nclasses

```c
int I_cluster_nclasses(struct Cluster *, int)
```

$GISBASE/include/grass/defs/cluster.h:30  def: ~/dev/cluster/c_nclasses.c:22

## I_cluster_point

```c
int I_cluster_point(struct Cluster *, DCELL *)
```

$GISBASE/include/grass/defs/cluster.h:33  def: ~/dev/cluster/c_point.c:30

## I_cluster_point_part

```c
int I_cluster_point_part(struct Cluster *, DCELL, int, int)
```

$GISBASE/include/grass/defs/cluster.h:35  def: ~/dev/cluster/c_point.c:86

## I_cluster_reassign

```c
int I_cluster_reassign(struct Cluster *, int *)
```

$GISBASE/include/grass/defs/cluster.h:39  def: ~/dev/cluster/c_reassign.c:23

## I_cluster_reclass

```c
int I_cluster_reclass(struct Cluster *, int)
```

$GISBASE/include/grass/defs/cluster.h:42  def: ~/dev/cluster/c_reclass.c:23

## I_cluster_separation

```c
double I_cluster_separation(struct Cluster *, int, int)
```

$GISBASE/include/grass/defs/cluster.h:45  def: ~/dev/cluster/c_sep.c:24

## I_cluster_signatures

```c
int I_cluster_signatures(struct Cluster *)
```

$GISBASE/include/grass/defs/cluster.h:48  def: ~/dev/cluster/c_sig.c:21

## I_cluster_sum2

```c
int I_cluster_sum2(struct Cluster *)
```

$GISBASE/include/grass/defs/cluster.h:51  def: ~/dev/cluster/c_sum2.c:21

