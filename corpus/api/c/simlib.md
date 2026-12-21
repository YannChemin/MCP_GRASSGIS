# simlib - `simlib.h`

21 documented prototypes. Header: `$GISBASE/include/grass/simlib.h`.

## add_output_step

```c
void add_output_step(Summary *summary, const OutputStep *step)
```

$GISBASE/include/grass/simlib.h:197

## alloc_grids_sediment

```c
void alloc_grids_sediment(const Geometry *geometry, const Outputs *outputs, Grids *grids)
```

$GISBASE/include/grass/simlib.h:177

## alloc_grids_water

```c
void alloc_grids_water(const Geometry *geometry, const Outputs *outputs, Grids *grids)
```

$GISBASE/include/grass/simlib.h:175

## create_observation_points

```c
void create_observation_points(ObservationPoints *points)
```

$GISBASE/include/grass/simlib.h:207

## derivatives

```c
void derivatives(const Geometry *geometry, float **elevation, double **dx, double **dy)
```

$GISBASE/include/grass/simlib.h:208

## erod

```c
void erod(double **, const Setup *setup, const Geometry *geometry, Grids *grids)
```

$GISBASE/include/grass/simlib.h:205

## free_summary

```c
void free_summary(Summary *summary)
```

$GISBASE/include/grass/simlib.h:204

## free_walkers

```c
void free_walkers(Simulation *sim, const char *outwalk)
```

$GISBASE/include/grass/simlib.h:196

## gasdev

```c
void gasdev(struct G_random_state *state, double *x, double *y)
```

$GISBASE/include/grass/simlib.h:212

## grad_check

```c
int grad_check(Setup *setup, const Geometry *geometry, const Settings *settings, const Inputs *inputs, const Outputs *outputs, Grids *grids)
```

$GISBASE/include/grass/simlib.h:184

## init_grids_sediment

```c
void init_grids_sediment(const Setup *setup, const Geometry *geometry, const Outputs *outputs, Grids *grids)
```

$GISBASE/include/grass/simlib.h:179

## input_data

```c
int input_data(const Geometry *geometry, Simulation *sim, const Inputs *inputs, const Outputs *outputs, Grids *grids)
```

$GISBASE/include/grass/simlib.h:182  def: ~/dev/rst/interp_float/ressegm2d.c:468

## main_loop

```c
void main_loop(const Setup *setup, const Geometry *geometry, const Settings *settings, Simulation *sim, ObservationPoints *points, const Inputs *inputs, const Outputs *outputs, Grids *grids, Summary *summary)
```

$GISBASE/include/grass/simlib.h:186

## max

```c
int max(int, int)
```

$GISBASE/include/grass/simlib.h:216

## min

```c
int min(int, int)
```

$GISBASE/include/grass/simlib.h:215

## output_data

```c
int output_data(double tt, double name_time, double conn, const Setup *setup, const Geometry *geometry, const Settings *settings, const Simulation *sim, const Inputs *inputs, const Outputs *outputs, const Grids *grids, Summary *summary)
```

$GISBASE/include/grass/simlib.h:190

## output_et

```c
int output_et(const Geometry *geometry, const Outputs *outputs, const Grids *grids)
```

$GISBASE/include/grass/simlib.h:194

## print_summary

```c
void print_summary(SummaryFormat format, const Setup *setup, const Settings *settings, const Simulation *sim, const Inputs *inputs, const Outputs *outputs, const Summary *summary)
```

$GISBASE/include/grass/simlib.h:200

## simulated_seconds

```c
double simulated_seconds(const Setup *setup, int iterations)
```

$GISBASE/include/grass/simlib.h:199

## simwe_seed

```c
int64_t simwe_seed(const struct Option *seed, const struct Flag *generate)
```

$GISBASE/include/grass/simlib.h:211

## time_step_seconds

```c
double time_step_seconds(const Setup *setup)
```

$GISBASE/include/grass/simlib.h:198

