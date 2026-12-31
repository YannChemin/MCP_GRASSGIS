# r.sun.daily

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.sun.daily`
> **Language**: make, python, shell. Entry point: `r.sun.daily.py`.
> **Status**: local source; not necessarily published online.

Runs r.sun for multiple days in loop (mode 2)

## Interface (from parser directives / C definitions)

Flags:

- `-t` Dataset name is the same as the base name for the output series of maps
- `-p` Do not incorporate the shadowing effect of terrain
- `-m` Use the low-memory version of the program

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| elevation | string | yes |  |  | Name of the input elevation raster map [meters] |
| aspect | string |  |  |  | Name of the input aspect map (terrain aspect or azimuth of the solar panel) [decimal degrees] |
| slope | string |  |  |  | Name of the input slope raster map (terrain slope or solar panel inclination) [decimal degrees] |
| linke | string | no |  |  | Name of the Linke atmospheric turbidity coefficient input raster map [-] |
| float | double | no |  | 3.0 | A single value of the Linke atmospheric turbidity coefficient [-] |
| albedo | string | no |  |  | Name of the ground albedo coefficient input raster map [-] |
| float | double | no |  | 0.2 | A single value of the ground albedo coefficient [-] |
| lat | string | no |  |  | Name of input raster map containing latitudes (if projection undefined) [decimal degrees] |
| long | string | no |  |  | Name of input raster map containing longitudes (if projection undefined) [decimal degrees] |
| basename | string | no |  |  | The horizon information input map basename |
| stepsize | string | no |  |  | Angle step size for multidirectional horizon [degrees] |
| start_day | integer | yes |  |  | Start day (of year) of interval |
| end_day | integer | yes |  |  | End day (of year) of interval |
| day_step | integer |  |  | 1 | Run r.sun for every n-th day [days] |
| step | double |  |  | 0.5 | Time step when computing all-day radiation [decimal hours] |
| civil_time | double |  |  |  | Civil time zone value, if none, the time will be local solar time |
| beam_rad | string | no |  |  | Output beam irradiation raster map aggregated for the whole period of time [Wh.m-2.day-1] |
| diff_rad | string | no |  |  | Output diffuse irradiation raster map aggregated for the whole period of time [Wh.m-2.day-1] |
| refl_rad | string | no |  |  | Output ground reflected irradiation raster map aggregated for the whole period of time [Wh.m-2.day-1] |
| glob_rad | string | no |  |  | Output global (total) irradiance/irradiation raster map aggregated for the whole period of time [Wh.m-2.day-1] |
| insol_time | string | no |  |  | Output insolation time raster map aggregated for the whole period of time [h] |
| beam_rad_basename | string |  |  |  | Underscore and day number are added to the base name for daily maps |
| diff_rad_basename | string |  |  |  | Underscore and day number are added to the base name for daily maps |
| refl_rad_basename | string |  |  |  | Underscore and day number are added to the base name for daily maps |
| glob_rad_basename | string |  |  |  | Underscore and day number are added to the base name for daily maps |
| insol_time_basename | string |  |  |  | Underscore and day number are added to the base name for daily maps |
| solar_constant | double | no | no |  | If not specified, r.sun default will be used. |
| method | string | no | no | sum | Method for daily maps aggregation |
| nprocs | integer |  |  | 1 | Number of r.sun processes to run in parallel |

## Source map

- `r.sun.daily.py`: `cleanup@297`, `module_has_parameter@315`, `create_tmp_map_name@322`, `run_r_sun@329`, `set_color_table@409`, `set_time_stamp@416`, `format_order@423`, `check_daily_map_names@430`, `maps_sum@447`, `maps_avg@455`, `main@467`

## Documentation found in the project

<!-- source: r.sun.daily.html -->

## DESCRIPTION

*r.sun.daily* is a convenient script for running r.sun for multiple days in a loop. It corresponds to mode 2 (aggregation mode, see r.sun [manual page](https://grass.osgeo.org/grass-stable/manuals/r.sun.html)).

### Output parameters explanation

There are two basic options:

- output series of maps (one for each day): options containing basename in their name
- output one map which is an aggregation of the intermediate maps

You can choose any combination of parameters: e.g. total map of diffuse radiance and series of beam radiance maps. Series of maps are (if flag *t* is checked) registered to space time raster dataset with relative time and point time (not interval time). For GRASS 6, only timestamp is assigned.

## EXAMPLE

<div class="code">

    g.region raster=elevation -p
    r.sun.daily elevation=elevation start_day=30 end_day=40 \
                beam_rad_basename=beam beam_rad=beam_sum nprocs=4 -t
    # show information about newly created space time dataset
    t.info beam

    # show information about newly created beam_sum raster map
    r.info beam

</div>

## SEE ALSO

*[r.sun](https://grass.osgeo.org/grass-stable/manuals/r.sun.html)  
[r.sun.hourly](r.sun.hourly.html) in Addons*

## AUTHORS

Vaclav Petras, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/),  
Anna Petrasova, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

<!-- source: r.sun.daily.md -->

## DESCRIPTION

*r.sun.daily* is a convenient script for running r.sun for multiple days
in a loop. It corresponds to mode 2 (aggregation mode, see r.sun [manual
page](https://grass.osgeo.org/grass-stable/manuals/r.sun.html)).

### Output parameters explanation

There are two basic options:

- output series of maps (one for each day): options containing
    basename in their name
- output one map which is an aggregation of the intermediate maps

You can choose any combination of parameters: e.g. total map of diffuse
radiance and series of beam radiance maps. Series of maps are (if flag
*t* is checked) registered to space time raster dataset with relative
time and point time (not interval time). For GRASS 6, only timestamp is
assigned.

## EXAMPLE

```sh
g.region raster=elevation -p
r.sun.daily elevation=elevation start_day=30 end_day=40 \
            beam_rad_basename=beam beam_rad=beam_sum nprocs=4 -t
# show information about newly created space time dataset
t.info beam

# show information about newly created beam_sum raster map
r.info beam
```

## SEE ALSO

*[r.sun](https://grass.osgeo.org/grass-stable/manuals/r.sun.html)  
[r.sun.hourly](r.sun.hourly.md) in Addons*

## AUTHORS

Vaclav Petras, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/),  
Anna Petrasova, [NCSU GeoForAll
Lab](https://geospatial.ncsu.edu/geoforall/)

