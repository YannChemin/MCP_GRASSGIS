# devlib - `defs/devlib.h`

48 documented prototypes. Header: `$GISBASE/include/grass/defs/devlib.h`.

## Box_abs

```c
int Box_abs(int, int, int, int)
```

$GISBASE/include/grass/defs/devlib.h:1

## Box_rel

```c
int Box_rel(int, int)
```

$GISBASE/include/grass/defs/devlib.h:2

## Color

```c
int Color(int)
```

$GISBASE/include/grass/defs/devlib.h:7

## Color_offset

```c
int Color_offset(int)
```

$GISBASE/include/grass/defs/devlib.h:12

## Color_table_fixed

```c
int Color_table_fixed(void)
```

$GISBASE/include/grass/defs/devlib.h:4

## Color_table_float

```c
int Color_table_float(void)
```

$GISBASE/include/grass/defs/devlib.h:3

## Cont_abs

```c
int Cont_abs(int, int)
```

$GISBASE/include/grass/defs/devlib.h:14

## Cont_rel

```c
int Cont_rel(int, int)
```

$GISBASE/include/grass/defs/devlib.h:15

## Erase

```c
int Erase(void)
```

$GISBASE/include/grass/defs/devlib.h:16

## Font

```c
int Font(char *)
```

$GISBASE/include/grass/defs/devlib.h:17

## Get_current_xy

```c
int Get_current_xy(int *, int *)
```

$GISBASE/include/grass/defs/devlib.h:21

## Get_text_box

```c
int Get_text_box(char *, int *, int *, int *, int *)
```

$GISBASE/include/grass/defs/devlib.h:18

## Linemod

```c
int Linemod(char *)
```

$GISBASE/include/grass/defs/devlib.h:19

## Move_abs

```c
int Move_abs(int, int)
```

$GISBASE/include/grass/defs/devlib.h:20

## Move_rel

```c
int Move_rel(int, int)
```

$GISBASE/include/grass/defs/devlib.h:22

## Number_of_colors

```c
int Number_of_colors(int *)
```

$GISBASE/include/grass/defs/devlib.h:23

## Polydots_abs

```c
int Polydots_abs(int *, int *, int)
```

$GISBASE/include/grass/defs/devlib.h:24

## Polydots_rel

```c
int Polydots_rel(int *, int *, int)
```

$GISBASE/include/grass/defs/devlib.h:25

## Polygon_rel

```c
int Polygon_rel(int *, int *, int)
```

$GISBASE/include/grass/defs/devlib.h:28

## Polyline_abs

```c
int Polyline_abs(int *, int *, int)
```

$GISBASE/include/grass/defs/devlib.h:26

## Polyline_rel

```c
int Polyline_rel(int *, int *, int)
```

$GISBASE/include/grass/defs/devlib.h:27

## RGB_color

```c
int RGB_color(unsigned char, unsigned char, unsigned char)
```

$GISBASE/include/grass/defs/devlib.h:8

## RGB_raster

```c
int RGB_raster(int, int, register unsigned char *, register unsigned char *, register unsigned char *, int)
```

$GISBASE/include/grass/defs/devlib.h:30

## Raster_char

```c
int Raster_char(int, int, unsigned char *, int, int)
```

$GISBASE/include/grass/defs/devlib.h:32

## Raster_int

```c
int Raster_int(int, int, int *, int, int)
```

$GISBASE/include/grass/defs/devlib.h:34

## Raster_int_def

```c
int Raster_int_def(int, int, int *, int, int)
```

$GISBASE/include/grass/defs/devlib.h:33

## Reset_color

```c
int Reset_color(unsigned char, unsigned char, unsigned char, int)
```

$GISBASE/include/grass/defs/devlib.h:36

## Reset_colors

```c
int Reset_colors(int, int, unsigned char *, unsigned char *, unsigned char *)
```

$GISBASE/include/grass/defs/devlib.h:35

## Set_RGB_color

```c
int Set_RGB_color(unsigned char, unsigned char, unsigned char)
```

$GISBASE/include/grass/defs/devlib.h:29

## Set_window

```c
int Set_window(int, int, int, int)
```

$GISBASE/include/grass/defs/devlib.h:38

## Standard_color

```c
int Standard_color(int)
```

$GISBASE/include/grass/defs/devlib.h:11

## Text

```c
int Text(char *)
```

$GISBASE/include/grass/defs/devlib.h:41

## Text_rotation

```c
int Text_rotation(float)
```

$GISBASE/include/grass/defs/devlib.h:43

## Text_size

```c
int Text_size(int, int)
```

$GISBASE/include/grass/defs/devlib.h:42

## assign_fixed_color

```c
int assign_fixed_color(int, int)
```

$GISBASE/include/grass/defs/devlib.h:47

## assign_standard_color

```c
int assign_standard_color(int, int)
```

$GISBASE/include/grass/defs/devlib.h:50

## clip

```c
int clip(register double, register double, register double, register double, register double *, register double *, register double *, register double *)
```

$GISBASE/include/grass/defs/devlib.h:44

## close_mon

```c
void close_mon(void)
```

$GISBASE/include/grass/defs/devlib.h:37

## get_color_offset

```c
int get_color_offset(void)
```

$GISBASE/include/grass/defs/devlib.h:13

## get_connection

```c
int get_connection(char *, int *, int *)
```

$GISBASE/include/grass/defs/devlib.h:53

## get_fixed_color

```c
int get_fixed_color(int)
```

$GISBASE/include/grass/defs/devlib.h:48

## get_fixed_color_array

```c
int get_fixed_color_array(register int *, register int)
```

$GISBASE/include/grass/defs/devlib.h:49

## get_max_std_colors

```c
int get_max_std_colors(void)
```

$GISBASE/include/grass/defs/devlib.h:52

## get_standard_color

```c
int get_standard_color(int)
```

$GISBASE/include/grass/defs/devlib.h:51

## get_table_type

```c
int get_table_type(void)
```

$GISBASE/include/grass/defs/devlib.h:6

## prepare_connection

```c
int prepare_connection(void)
```

$GISBASE/include/grass/defs/devlib.h:54

## window_box_clip

```c
int window_box_clip(double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/devlib.h:40

## window_clip

```c
int window_clip(double *, double *, double *, double *)
```

$GISBASE/include/grass/defs/devlib.h:39

