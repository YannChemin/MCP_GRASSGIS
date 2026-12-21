# colors - `defs/colors.h`

8 documented prototypes. Header: `$GISBASE/include/grass/defs/colors.h`.

## G_color_to_str

```c
void G_color_to_str(int, int, int, ColorFormat, char *)
```

$GISBASE/include/grass/defs/colors.h:12  def: ~/dev/gis/color_str.c:210

## G_num_standard_color_names

```c
int G_num_standard_color_names(void)
```

$GISBASE/include/grass/defs/colors.h:8  def: ~/dev/gis/color_str.c:72

## G_num_standard_colors

```c
int G_num_standard_colors(void)
```

$GISBASE/include/grass/defs/colors.h:6  def: ~/dev/gis/color_str.c:52

## G_option_to_color_format

```c
ColorFormat G_option_to_color_format(const struct Option *)
```

$GISBASE/include/grass/defs/colors.h:13  def: ~/dev/gis/color_str.c:256

## G_rgb_to_hsv

```c
void G_rgb_to_hsv(int, int, int, float *, float *, float *)
```

$GISBASE/include/grass/defs/colors.h:11  def: ~/dev/gis/color_str.c:166

## G_standard_color_name

```c
const struct color_name *G_standard_color_name(int)
```

$GISBASE/include/grass/defs/colors.h:9  def: ~/dev/gis/color_str.c:82

## G_standard_color_rgb

```c
struct color_rgb G_standard_color_rgb(int)
```

$GISBASE/include/grass/defs/colors.h:7  def: ~/dev/gis/color_str.c:62

## G_str_to_color

```c
int G_str_to_color(const char *, int *, int *, int *)
```

$GISBASE/include/grass/defs/colors.h:10  def: ~/dev/gis/color_str.c:99

