# N_gwflow - `N_gwflow.h`

8 documented prototypes. Header: `$GISBASE/include/grass/N_gwflow.h`.

## N_alloc_gwflow_data2d

```c
extern N_gwflow_data2d *N_alloc_gwflow_data2d(int cols, int rows, int river, int drain)
```

$GISBASE/include/grass/N_gwflow.h:104  def: ~/dev/gpde/n_gwflow.c:148

## N_alloc_gwflow_data3d

```c
extern N_gwflow_data3d *N_alloc_gwflow_data3d(int cols, int rows, int depths, int river, int drain)
```

$GISBASE/include/grass/N_gwflow.h:102  def: ~/dev/gpde/n_gwflow.c:36

## N_callback_gwflow_2d

```c
extern N_data_star *N_callback_gwflow_2d(void *gwdata, N_geom_data *geom, int col, int row)
```

$GISBASE/include/grass/N_gwflow.h:94  def: ~/dev/gpde/n_gwflow.c:473

## N_callback_gwflow_3d

```c
extern N_data_star *N_callback_gwflow_3d(void *gwdata, N_geom_data *geom, int col, int row, int depth)
```

$GISBASE/include/grass/N_gwflow.h:92  def: ~/dev/gpde/n_gwflow.c:264

## N_free_gwflow_data2d

```c
extern void N_free_gwflow_data2d(N_gwflow_data2d *data)
```

$GISBASE/include/grass/N_gwflow.h:107  def: ~/dev/gpde/n_gwflow.c:199

## N_free_gwflow_data3d

```c
extern void N_free_gwflow_data3d(N_gwflow_data3d *data)
```

$GISBASE/include/grass/N_gwflow.h:106  def: ~/dev/gpde/n_gwflow.c:88

## N_gwflow_2d_calc_water_budget

```c
extern void N_gwflow_2d_calc_water_budget(N_gwflow_data2d *data, N_geom_data *geom, N_array_2d *balance)
```

$GISBASE/include/grass/N_gwflow.h:99  def: ~/dev/gpde/n_gwflow.c:656

## N_gwflow_3d_calc_water_budget

```c
extern void N_gwflow_3d_calc_water_budget(N_gwflow_data3d *data, N_geom_data *geom, N_array_3d *budget)
```

$GISBASE/include/grass/N_gwflow.h:96  def: ~/dev/gpde/n_gwflow.c:370

