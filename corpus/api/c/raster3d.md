# lib/raster3d - `raster3d.h`

3 documented prototypes. Header: `$GISBASE/include/grass/raster3d.h`.

## read_fn

```c
typedef int read_fn(int, void *, void *)
```

$GISBASE/include/grass/raster3d.h:255

## resample_fn

```c
typedef void resample_fn(struct RASTER3D_Map *, int, int, int, void *, int)
```

$GISBASE/include/grass/raster3d.h:67

## write_fn

```c
typedef int write_fn(int, const void *, void *)
```

$GISBASE/include/grass/raster3d.h:254

