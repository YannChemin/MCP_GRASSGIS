# lib/lidar - `lidar.h`

22 documented prototypes. Header: `$GISBASE/include/grass/lidar.h`.

## P_Aux_to_Raster

```c
void P_Aux_to_Raster(double **, /**/ int /**/)
```

$GISBASE/include/grass/lidar.h:154  def: ~/dev/lidar/zones.c:540

## P_Aux_to_Vector

```c
void P_Aux_to_Vector(struct Map_info *, /**/ struct Map_info *, /**/ dbDriver *, /**/ char * /**/)
```

$GISBASE/include/grass/lidar.h:156  def: ~/dev/lidar/zones.c:565

## P_Create_Aux2_Table

```c
int P_Create_Aux2_Table(dbDriver *, /**/ char * /**/)
```

$GISBASE/include/grass/lidar.h:147  def: ~/dev/lidar/zones.c:465

## P_Create_Aux4_Table

```c
int P_Create_Aux4_Table(dbDriver *, /**/ char * /**/)
```

$GISBASE/include/grass/lidar.h:149  def: ~/dev/lidar/zones.c:493

## P_Drop_Aux_Table

```c
int P_Drop_Aux_Table(dbDriver *, /**/ char * /**/)
```

$GISBASE/include/grass/lidar.h:151  def: ~/dev/lidar/zones.c:529

## P_Mean_Calc

```c
double P_Mean_Calc(struct Cell_head *, /**/ struct Point *, /**/ int /**/)
```

$GISBASE/include/grass/lidar.h:114  def: ~/dev/lidar/zones.c:231

## P_Null_Matrix

```c
double **P_Null_Matrix(double ** /**/)
```

$GISBASE/include/grass/lidar.h:159

## P_Read_Raster_Region_Map

```c
struct Point *P_Read_Raster_Region_Map(SEGMENT *, /**/ struct Cell_head *, /**/ struct Cell_head *, /**/ int *, /**/ int /**/)
```

$GISBASE/include/grass/lidar.h:109  def: ~/dev/lidar/zones.c:387

## P_Read_Vector_Region_Map

```c
struct Point *P_Read_Vector_Region_Map(struct Map_info *, /**/ struct Cell_head *, /**/ int *, /**/ int, /**/ int /**/)
```

$GISBASE/include/grass/lidar.h:105  def: ~/dev/lidar/zones.c:322

## P_Regular_Points

```c
int P_Regular_Points(struct Cell_head *, /**/ struct Cell_head *, /**/ struct bound_box, /**/ struct bound_box, /**/ SEGMENT *, /**/ double *, /**/ double, /**/ double, /**/ double, /**/ double, /**/ int, /**/ int, /**/ int, /**/ int, /**/ int /**/)
```

$GISBASE/include/grass/lidar.h:134  def: ~/dev/lidar/raster.c:199

## P_Sparse_Points

```c
void P_Sparse_Points(struct Map_info *, /**/ struct Cell_head *, /**/ struct bound_box, /**/ struct bound_box, /**/ double **, /**/ double *, /**/ int *, /**/ double, /**/ double, /**/ double, /**/ int, /**/ int, /**/ int, /**/ int, /**/ struct line_cats *, /**/ dbDriver *, /**/ double, /**/ char * /**/)
```

$GISBASE/include/grass/lidar.h:117  def: ~/dev/lidar/raster.c:9

## P_estimate_splinestep

```c
double P_estimate_splinestep(struct Map_info *, double *, double *)
```

$GISBASE/include/grass/lidar.h:103  def: ~/dev/lidar/zones.c:259

## P_get_BandWidth

```c
int P_get_BandWidth(int, /**/ int /**/)
```

$GISBASE/include/grass/lidar.h:101  def: ~/dev/lidar/zones.c:218

## P_get_edge

```c
int P_get_edge(int, /**/ struct Reg_dimens *, /**/ double, /**/ double /**/)
```

$GISBASE/include/grass/lidar.h:99  def: ~/dev/lidar/zones.c:196

## P_set_dim

```c
int P_set_dim(struct Reg_dimens *, double, double, int *, int *)
```

$GISBASE/include/grass/lidar.h:93  def: ~/dev/lidar/zones.c:117

## P_set_regions

```c
int P_set_regions(struct Cell_head *, /**/ struct bound_box *, /**/ struct bound_box *, /**/ struct Reg_dimens, /**/ int /**/)
```

$GISBASE/include/grass/lidar.h:95  def: ~/dev/lidar/zones.c:53

## P_zero_dim

```c
void P_zero_dim(struct Reg_dimens * /**/)
```

$GISBASE/include/grass/lidar.h:92  def: ~/dev/lidar/zones.c:9

## dataInterpolateBilin

```c
double dataInterpolateBilin(double x, double y, double deltaX, double deltaY, int xNum, int yNum, double xMin, double yMin, double *parVect)
```

$GISBASE/include/grass/lidar.h:206  def: ~/dev/lidar/InterpSpline.c:600

## nCorrectGrad

```c
void nCorrectGrad(double **N, double lambda, int xNum, int yNum, double deltaX, double deltaY)
```

$GISBASE/include/grass/lidar.h:178  def: ~/dev/lidar/InterpSpline.c:363, ~/dev/lidar/InterpSpline.c:395

## normalDefBicubic

```c
void normalDefBicubic(double **N, double *TN, double *Q, double **obsVect, double deltaX, double deltaY, int xNum, int yNum, double xMin, double yMin, int obsNum, int parNum, int BW)
```

$GISBASE/include/grass/lidar.h:163  def: ~/dev/lidar/InterpSpline.c:103

## normalDefBilin

```c
void normalDefBilin(double **N, double *TN, double *Q, double **obsVect, double deltaX, double deltaY, int xNum, int yNum, double xMin, double yMin, int obsNum, int parNum, int BW)
```

$GISBASE/include/grass/lidar.h:167  def: ~/dev/lidar/InterpSpline.c:287

## obsEstimateBilin

```c
void obsEstimateBilin(double **obsV, double *obsE, double *parV, double deltX, double deltY, int xNm, int yNm, double xMi, double yMi, int obsN)
```

$GISBASE/include/grass/lidar.h:202  def: ~/dev/lidar/InterpSpline.c:552

