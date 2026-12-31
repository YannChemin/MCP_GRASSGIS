# r.sun.hourly

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.sun.hourly`
> **Language**: make, python, shell. Entry point: `r.sun.hourly.py`.
> **Status**: local source; not necessarily published online.

Runs r.sun in loop for given time range within one day (mode 1 or 2)

## Interface (from parser directives / C definitions)

Flags:

- `-c` Compute cumulative raster maps of irradiation (only with mode 2)
- `-t` Dataset name is the same as the base name for the output series of maps
- `-b` Create binary rasters instead of irradiance rasters
- `-p` Do not incorporate the shadowing effect of terrain
- `-m` Use the low-memory version of the program

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| elevation | string | yes |  |  | Name of the input elevation raster map [meters] |
| aspect | string |  |  |  | Name of the input aspect map (terrain aspect or azimuth of the solar panel) [decimal degrees] |
| slope | string |  |  |  | Name of the input slope raster map (terrain slope or solar panel inclination) [decimal degrees] |
| linke |  | no |  |  | Name of the Linke atmospheric turbidity coefficient input raster map [-] |
| linke_value | double | no |  | 3.0 | A single value of the Linke atmospheric turbidity coefficient [-] |
| albedo |  | no |  |  | Name of the ground albedo coefficient input raster map [-] |
| albedo_value | double | no |  | 0.2 | A single value of the ground albedo coefficient [-] |
| coeff_bh |  | no |  |  | Name of real-sky beam radiation coefficient (thick cloud) input raster map [0-1] |
| coeff_bh_strds |  | no |  |  | Name of real-sky beam radiation coefficient (thick cloud) input space-time raster dataset |
| coeff_dh |  | no |  |  | Name of real-sky diffuse radiation coefficient (haze) input raster map [0-1] |
| coeff_dh_strds |  | no |  |  | Name of real-sky diffuse radiation coefficient (haze) input space-time raster dataset |
| lat |  | no |  |  | Name of input raster map containing latitudes [decimal degrees] |
| horizon_basename |  | no |  |  | The horizon information input map basename |
| horizon_step | double | no |  |  | Angle step size for multidirectional horizon [degrees] |
| long |  | no |  |  | Name of input raster map containing longitudes [decimal degrees] |
| mode |  | yes |  | mode1 | Select r.sun mode to choose between irradiance (mode 1) and irradiation (mode 2) |
| start_time | double | yes |  |  | Use up to 2 decimal places |
| end_time | double | yes |  |  | Use up to 2 decimal places |
| time_step | double |  |  | 1 | Use up to 2 decimal places |
| day | integer | yes |  |  | No. of day of the year |
| year | integer | yes |  | 1900 | This value is not used in r.sun calculations |
| civil_time | double |  |  |  | Civil time zone value, if none, the time will be local solar time |
| distance_step | double | no |  | 1.0 | Sampling distance step coefficient (0.5-1.5) |
| beam_rad_basename | string |  |  |  | Underscore and time are added to the base name for each map |
| diff_rad_basename | string |  |  |  | Underscore and time are added to the base name for each map |
| refl_rad_basename | string |  |  |  | Underscore and time are added to the base name for each map |
| glob_rad_basename | string |  |  |  | Underscore and time are added to the base name for each map |
| incidout_basename | string |  |  |  | Underscore and time are added to the base name for each map |
| beam_rad | string |  |  |  | Output beam irradiation raster map [Wh.m-2] (mode 2) integrated over specified time period |
| diff_rad | string |  |  |  | Output diffuse irradiation raster map [Wh.m-2] (mode 2) integrated over specified time period |
| refl_rad | string |  |  |  | Output ground reflected irradiation raster map [Wh.m-2] (mode 2) integrated over specified time period |
| glob_rad | string |  |  |  | Output global (total) irradiation raster map [Wh.m-2] (mode 2) integrated over specified time period |
| solar_constant | double | no | no |  | If not specified, r.sun default will be used. |
| npartitions | integer | no |  | 1 | Read the input files in this number of chunks |
| nprocs | integer |  |  | 1 | Number of r.sun processes to run in parallel |

## Source map

- `r.sun.hourly.py`: `cleanup@295`, `create_tmp_map_name@310`, `run_r_sun@315`, `set_color_table@429`, `set_time_stamp@436`, `format_time@440`, `check_time_map_names@444`, `frange1@477`, `frange2@484`, `format_grass_time@492`, `sum_maps@522`, `get_raster_from_strds@530`, `main@557`

## Documentation found in the project

<!-- source: r.sun.hourly.html -->

## DESCRIPTION

*r.sun.hourly* is a convenient script for running r.sun for multiple times in a loop. It allows to run r.sun in mode 1 to create maps of instantaneous solar irradiance. Alternatively, it allows to integrate solar irradiance maps over specified time period to compute solar irradiation (mode 2). See r.sun [manual page](https://grass.osgeo.org/grass-stable/manuals/r.sun.html) for more information.

### Output parameters explanation

There are three basic types of output:

In mode 1, if one of options **beam_rad_basename**, **diff_rad_basename** **refl_rad_basename**, **glob_rad_basename**, and **incidout_basename** is selected, it will compute a time series of irradiance maps. Optionally, **b** flag will convert them to binary rasters representing shaded areas. Using this flag in combination with **beam_rad_basename** is a convenient way to determine if there is direct sunlight or not at a certain place and time. Series of maps are (if flag **t** is checked) registered to space time raster dataset with absolute time and point time (not interval time). Option **year** has to be specified so that the raster maps can be registered to space time dataset or assigned a timestamp. The reason is that it is not possible to assign time without date.

In mode 2, a series of solar irradiation maps will be computed with units Wh/m2. This is done by multiplying an instantaneous irradiance raster computed in the middle of the specified intervals by time step. For example, if **start_time** is 8, **end_time** is 10 and **time_step** is 0.5, the irradiation rasters will be computed for times 8:15, 8:45, 9:15 and 9:45.

If flag **c** is selected it will accumulate the irradiation values, meaning the last raster represents all solar irradiation during the period.

When any of output options **beam_rad**, **diff_rad** **refl_rad** and **glob_rad** are specified, irradiation rasters are summed over the specified period (mode 2 only).

### Real-sky radiation parameters

Real-sky radiation parameters (see [r.sun](https://grass.osgeo.org/grass-stable/manuals/r.sun.html)) can be input as raster map (**coeff_bh** and **coeff_dh**), or space-time raster dataset (**coeff_bh_strds** and **coeff_dh_strds**) to account for time-varying conditions. The space-time raster dataset (strds) needs to be interval-based (i.e. have start and end time, see [t.register](https://grass.osgeo.org/grass-stable/manuals/t.register.html), for more details).

## EXAMPLES

Calculate for current region the beam irradiance (direct radiation) for DOY 355 in 2014 from 8am to 3pm:

<div class="code">

    g.region -p
    r.sun.hourly elevation=elevation start_time=8 end_time=15 \
                  day=355 year=2014 beam_rad_basename=beam nprocs=4 -t
    # show information about newly created space time dataset
    t.info beam

    # show raster maps registered in beam temporal dataset
    t.rast.list beam

</div>

Calculate beam irradiation during day and also cumulative irradiation, use different steps:

<div class="code">

    g.region raster=elevation res=100 -pa
    r.sun.hourly elevation=elevation year=2019 day=100  start=8 end=16 time_step=0.333 beam_rad_basename=beam_m2_step_short mode=mode2 nprocs=4 -t
    r.sun.hourly elevation=elevation year=2019 day=100  start=8 end=16 time_step=0.333 beam_rad_basename=beam_m2_step_short_cum mode=mode2 nprocs=4 -tc
    r.sun.hourly elevation=elevation year=2019 day=100  start=8 end=16 time_step=1 beam_rad_basename=beam_m2_step_long mode=mode2 nprocs=4 -t
    r.sun.hourly elevation=elevation year=2019 day=100  start=8 end=16 time_step=1 beam_rad_basename=beam_m2_step_long_cum mode=mode2 nprocs=4 -tc
    g.gui.tplot strds=beam_m2_step_short,beam_m2_step_long,beam_m2_step_short_cum,beam_m2_step_long_cum coordinates=636919,220431

</div>

[<img src="r_sun_hourly.png" width="600" alt="Plot" />](r_sun_hourly.png)

## NOTE

Beam irradiance binary raster maps can be displayed as semitransparent over other map layers or module [*r.null*](https://grass.osgeo.org/grass-stable/manuals/r.null.html) can be used to set one of the values (either shade or sunlight) as NULL.

## SEE ALSO

*[r.sun](https://grass.osgeo.org/grass-stable/manuals/r.sun.html), [r.sun.daily](r.sun.daily.html) in Addons*

## AUTHORS

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/),  
Anna Petrasova, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

<!-- source: r.sun.hourly.md -->

## DESCRIPTION

*r.sun.hourly* is a convenient script for running r.sun for multiple
times in a loop. It allows to run r.sun in mode 1 to create maps of
instantaneous solar irradiance. Alternatively, it allows to integrate
solar irradiance maps over specified time period to compute solar
irradiation (mode 2). See r.sun [manual
page](https://grass.osgeo.org/grass-stable/manuals/r.sun.html) for more
information.

### Output parameters explanation

There are three basic types of output:

In mode 1, if one of options **beam\_rad\_basename**,
**diff\_rad\_basename** **refl\_rad\_basename**,
**glob\_rad\_basename**, and **incidout\_basename** is selected, it will
compute a time series of irradiance maps. Optionally, **b** flag will
convert them to binary rasters representing shaded areas. Using this
flag in combination with **beam\_rad\_basename** is a convenient way to
determine if there is direct sunlight or not at a certain place and
time. Series of maps are (if flag **t** is checked) registered to space
time raster dataset with absolute time and point time (not interval
time). Option **year** has to be specified so that the raster maps can
be registered to space time dataset or assigned a timestamp. The reason
is that it is not possible to assign time without date.

In mode 2, a series of solar irradiation maps will be computed with
units Wh/m2. This is done by multiplying an instantaneous irradiance
raster computed in the middle of the specified intervals by time step.
For example, if **start\_time** is 8, **end\_time** is 10 and
**time\_step** is 0.5, the irradiation rasters will be computed for
times 8:15, 8:45, 9:15 and 9:45.

If flag **c** is selected it will accumulate the irradiation values,
meaning the last raster represents all solar irradiation during the
period.

When any of output options **beam\_rad**, **diff\_rad** **refl\_rad**
and **glob\_rad** are specified, irradiation rasters are summed over the
specified period (mode 2 only).

### Real-sky radiation parameters

Real-sky radiation parameters (see
[r.sun](https://grass.osgeo.org/grass-stable/manuals/r.sun.html)) can be
input as raster map (**coeff\_bh** and **coeff\_dh**), or space-time
raster dataset (**coeff\_bh\_strds** and **coeff\_dh\_strds**) to
account for time-varying conditions. The space-time raster dataset
(strds) needs to be interval-based (i.e. have start and end time, see
[t.register](https://grass.osgeo.org/grass-stable/manuals/t.register.html),
for more details).

## EXAMPLES

Calculate for current region the beam irradiance (direct radiation) for
DOY 355 in 2014 from 8am to 3pm:

```sh
g.region -p
r.sun.hourly elevation=elevation start_time=8 end_time=15 \
              day=355 year=2014 beam_rad_basename=beam nprocs=4 -t
# show information about newly created space time dataset
t.info beam

# show raster maps registered in beam temporal dataset
t.rast.list beam
```

Calculate beam irradiation during day and also cumulative irradiation,
use different steps:

```sh
g.region raster=elevation res=100 -pa
r.sun.hourly elevation=elevation year=2019 day=100  start=8 end=16 time_step=0.333 beam_rad_basename=beam_m2_step_short mode=mode2 nprocs=4 -t
r.sun.hourly elevation=elevation year=2019 day=100  start=8 end=16 time_step=0.333 beam_rad_basename=beam_m2_step_short_cum mode=mode2 nprocs=4 -tc
r.sun.hourly elevation=elevation year=2019 day=100  start=8 end=16 time_step=1 beam_rad_basename=beam_m2_step_long mode=mode2 nprocs=4 -t
r.sun.hourly elevation=elevation year=2019 day=100  start=8 end=16 time_step=1 beam_rad_basename=beam_m2_step_long_cum mode=mode2 nprocs=4 -tc
g.gui.tplot strds=beam_m2_step_short,beam_m2_step_long,beam_m2_step_short_cum,beam_m2_step_long_cum coordinates=636919,220431
```

[![image-alt](r_sun_hourly.png)](r_sun_hourly.png)

## NOTE

Beam irradiance binary raster maps can be displayed as semitransparent
over other map layers or module
[*r.null*](https://grass.osgeo.org/grass-stable/manuals/r.null.html) can
be used to set one of the values (either shade or sunlight) as NULL.

## SEE ALSO

*[r.sun](https://grass.osgeo.org/grass-stable/manuals/r.sun.html),
[r.sun.daily](r.sun.daily.md) in Addons*

## AUTHORS

Vaclav Petras, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/),  
Anna Petrasova, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/)

