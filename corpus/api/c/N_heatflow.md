# N_heatflow - `N_heatflow.h`

6 documented prototypes. Header: `$GISBASE/include/grass/N_heatflow.h`.

## N_alloc_heatflow_data2d

```c
extern N_heatflow_data2d *N_alloc_heatflow_data2d(int rows, int cols)
```

$GISBASE/include/grass/N_heatflow.h:56

## N_alloc_heatflow_data3d

```c
extern N_heatflow_data3d *N_alloc_heatflow_data3d(int depths, int rows, int cols)
```

$GISBASE/include/grass/N_heatflow.h:54

## N_callback_heatflow_2d

```c
extern N_data_star *N_callback_heatflow_2d(void *heatdata, N_geom_data *geom, int row, int col)
```

$GISBASE/include/grass/N_heatflow.h:52

## N_callback_heatflow_3d

```c
extern N_data_star *N_callback_heatflow_3d(void *heatdata, N_geom_data *geom, int depth, int row, int col)
```

$GISBASE/include/grass/N_heatflow.h:50

## N_free_heatflow_data2d

```c
extern void N_free_heatflow_data2d(N_heatflow_data2d *data)
```

$GISBASE/include/grass/N_heatflow.h:60

## N_free_heatflow_data3d

```c
extern void N_free_heatflow_data3d(N_heatflow_data3d *data)
```

$GISBASE/include/grass/N_heatflow.h:58

