# lib/stats - `defs/stats.h`

4 documented prototypes. Header: `$GISBASE/include/grass/defs/stats.h`.

## sort_cell

```c
extern int sort_cell(DCELL *, int)
```

$GISBASE/include/grass/defs/stats.h:53  def: ~/dev/stats/sort_cell.c:27

## sort_cell_w

```c
extern int sort_cell_w(DCELL (*)[2], int)
```

$GISBASE/include/grass/defs/stats.h:54  def: ~/dev/stats/sort_cell.c:46

## stat_func

```c
typedef void stat_func(DCELL *, DCELL *, int, const void *)
```

$GISBASE/include/grass/defs/stats.h:4

## stat_func_w

```c
typedef void stat_func_w(DCELL *, DCELL (*)[2], int, const void *)
```

$GISBASE/include/grass/defs/stats.h:5

