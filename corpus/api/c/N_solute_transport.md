# N_solute_transport - `N_solute_transport.h`

5 documented prototypes. Header: `$GISBASE/include/grass/N_solute_transport.h`.

## N_alloc_solute_transport_data2d

```c
extern N_solute_transport_data2d *N_alloc_solute_transport_data2d(int cols, int rows)
```

$GISBASE/include/grass/N_solute_transport.h:84  def: ~/dev/gpde/n_solute_transport.c:439

## N_callback_solute_transport_2d

```c
extern N_data_star *N_callback_solute_transport_2d(void *solutedata, N_geom_data *geom, int col, int row)
```

$GISBASE/include/grass/N_solute_transport.h:79  def: ~/dev/gpde/n_solute_transport.c:177

## N_callback_solute_transport_3d

```c
extern N_data_star *N_callback_solute_transport_3d(void *solutedata, N_geom_data *geom, int col, int row, int depth)
```

$GISBASE/include/grass/N_solute_transport.h:76  def: ~/dev/gpde/n_solute_transport.c:24

## N_free_solute_transport_data2d

```c
extern void N_free_solute_transport_data2d(N_solute_transport_data2d *data)
```

$GISBASE/include/grass/N_solute_transport.h:87  def: ~/dev/gpde/n_solute_transport.c:518

## N_free_solute_transport_data3d

```c
extern void N_free_solute_transport_data3d(N_solute_transport_data3d *data)
```

$GISBASE/include/grass/N_solute_transport.h:86  def: ~/dev/gpde/n_solute_transport.c:480

