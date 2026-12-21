# t.basgra

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/t.basgra`
> **Language**: make, python. Entry point: `t.basgra.py`.
> **Status**: local source; not necessarily published online.

Runs the BASGRA_N grassland model (growth, nitrogen, snow, soil frost, winter survival, forage quality) on every pixel from daily weather STRDS.

## Interface (from parser directives / C definitions)

Flags:

- `-l` List the output variables and exit
- `-s` List the calibrated parameter sets and exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| start | string | no |  |  | First simulated day, YYYY-MM-DD |
| end | string | no |  |  | Last simulated day, YYYY-MM-DD (inclusive) |
| output |  | no |  |  | Prefix of the outputs; each variable becomes the STRDS <output>_<variable> |
| variables | string | no | yes |  | Output variables to write (default: a selection; -l lists them all; variables=all writes every one) |
| mask |  | no |  |  | Raster whose non-null, non-zero cells are simulated (default: every cell where the temperature is not null) |
| tmin |  | no |  |  | Daily minimum air temperature [degree C] |
| tmax |  | no |  |  | Daily maximum air temperature [degree C] |
| tavg |  | no |  |  | Daily mean air temperature [degree C], used for both tmin= and tmax= when they are not given (as BASGRA_N does with daily means) |
| rain |  | no |  |  | Daily precipitation [mm/day] |
| rad_glob |  | no |  |  | Daily global radiation [MJ/m2/day] |
| vp |  | no |  |  | Daily actual vapour pressure [kPa] |
| wind |  | no |  |  | Daily mean wind speed [m/s] |
| co2 |  | no |  |  | Daily atmospheric CO2 concentration [ppm] (default: co2_ppm=) |
| co2_ppm | double | no |  | 350 | Constant atmospheric CO2 concentration [ppm] when co2= is not given (BASGRA_N's hardwired value is 350) |
| gap_fill | integer | no |  | 0 | Days a weather map may be carried forward when no map covers a simulated day |
| parameter_set | string | no |  | searheim_timcom | Calibrated BASGRA_N parameter set to start from (-s lists them) |
| parameters |  | no |  |  | File of name,value rows overriding the parameter set |
| name=value | string | no | yes |  | Parameters overridden on the command line (for example nmin0=2,sdepthi=0.2) |
| name=raster | string | no | yes |  | Parameters that vary per pixel, read from rasters (for example wcst=soil_porosity) |
| cut_strds |  | no |  |  | Cut days as an STRDS: a non-zero value cuts that pixel on that day |
| cut_dates | string | no | yes |  | Cut days shared by every pixel: a day of year (every year) or a date YYYY-MM-DD |
| date/amount | string | no | yes |  | Mineral nitrogen fertilisation, date/amount pairs in kg N/ha (for example 2024-04-25/140,2024-05-30/80) |
| ndep | double | no |  |  | Constant atmospheric nitrogen deposition [kg N/ha/yr] |
| date/rate | string | no | yes |  | Atmospheric nitrogen deposition calendar, date/rate pairs in kg N/ha/yr interpolated linearly; must cover the simulated period |
| chunk | integer | no |  | 50000 | Pixels simulated at once; lower it on a memory-tight machine |

## Source map

- `basgra_lib/basgra_n.py`: `day_length@59`, `snow_melt_rate@85`, `vegetative_fraction@90`, `rehardening_end@95`, `leaf_area_sink@100`, `shoot_sinks@105`, `hardening_rate@112`, `vernalisation_reset@117`, `water_filled_pore_space@123`, `initial_states@131`, `nitrogen_limitation@156`, `n_limited_leaf_appearance@181`, `cn_soil@186`, `n_plant@230`, `forage_quality@303`, `update_states@339`, `fortran_time@384`, `deposition_rates@389`, `fertiliser@422`
- `basgra_lib/calendars.py`: `_parse_date@36`, `parse_events@47`, `event_amounts@88`, `fertilisation@107`, `deposition@113`, `parse_cut_dates@134`, `cut_flags@156`
- `basgra_lib/core.py`: `safe_div@15`, `as_array@37`, `ratio@80`
- `basgra_lib/gio.py`: `region_shape@27`, `latitude_longitude_arrays@33`, `_pygrass_raster@99`, `read_raster@108`, `write_raster@129`, `strds_maps@156`, `_parse_time@186`, `simulated_days@298`, `set_raster_metadata@306`, `register_strds@346`
- `basgra_lib/model.py`: `penman@132`, `lue_co2_tm@153`, `run@172`
- `basgra_lib/msg.py`: `fatal@28`, `warning@35`, `message@42`, `verbose@49`, `percent@54`, `translate@59`
- `basgra_lib/params.py`: `slug@40`, `table_paths@45`, `_read_one@63`, `read_table@77`, `set_names@98`, `read_name_value_csv@103`, `_check_known@135`, `load@145`, `apply_rasters@184`, `as_fortran_vector@222`
- `t.basgra.py`: `add_library_path@270`, `parse_date@284`, `resolve_variables@293`, `weather_sources@309`, `build_mask@325`, `main@352`
- `tests/calendars_test.py`: `test_fertilisation_is_converted_to_g_per_m2@22`, `test_a_repeated_date_is_refused@29`, `test_constant_deposition_per_day@34`, `test_deposition_calendar_must_cover_the_run@39`, `test_deposition_interpolates_on_the_fortran_time_axis@44`, `test_ndep_and_ndep_dates_are_exclusive@52`, `test_cut_flags_mix_days_of_year_and_dates@57`
- `tests/conftest.py`: `fortran@38`, `saerheim@47`, `colder@59`, `days_of@67`, `run_both@74`, `management@111`
- `tests/daylength_test.py`: `basgra_2014_daylength@17`, `test_hemispheres_mirror_each_other@26`, `test_equator_is_half_a_day@34`, `test_polar_day_and_night@38`, `test_the_2014_formula_has_no_southern_daylight@44`
- `tests/fortran_harness.py`: `gfortran@61`, `build@66`, `read_bioforsk@165`
- `tests/fortran_match_test.py`: `mismatches@35`, `test_basgra_n_example_run@57`, `test_four_winters@81`, `test_pool_infiltration_reaches_the_pool@96`, `test_dead_sward_stays_finite@106`, `test_other_calibrations@129`, `test_constant_co2_input_is_the_fortran_default@137`, `test_daily_co2_matches_the_fortran_at_550_ppm@148`
- `tests/grass_module_test.py`: `grass_script@37`, `test_module_matches_the_model@48`
- `tests/params_test.py`: `test_every_set_is_complete@24`, `test_parameter_order_is_set_params_order@32`, `test_file_and_overrides@43`, `test_initial_states_are_accepted@52`, `test_unknown_names_are_refused@57`, `test_fortran_vector@64`
- `tests/reference_output_test.py`: `_rows@55`, `test_basgra_dll_reference_run@60`, `test_the_dll_lags_the_day_length_by_one_day@98`

## Documentation found in the project

<!-- source: t.basgra.html -->

## DESCRIPTION

*t.basgra* runs BASGRA_N, the BASic GRAssland model with nitrogen cycle and forage quality (Höglind et al., 2020), on every cell of the current computational region, and writes one space-time raster dataset (STRDS) per output variable.

BASGRA simulates a cut, fertilised grass sward on a daily time step:

- growth driven by light interception and a CO2- and temperature-dependent light-use efficiency, with a reserve pool used for regrowth after cuts and in spring;
- vegetative and generative tillers, leaf appearance and elongation, phenology and vernalisation;
- the soil water balance, and the reduction of transpiration and growth by drought;
- **overwintering**: frost hardening and dehardening (LT50), frost kill, snow accumulation and melt, soil freezing and thawing, an iced surface pool, and damage from anaerobic conditions under ice;
- the soil carbon and nitrogen cycle (litter, fast and slow organic matter, mineral nitrogen), plant nitrogen and the nitrogen limitation of growth, nitrogen leaching and N2O/NO emission;
- the cell-wall content and digestibility of leaves and stems, and the crude protein of the shoot.

The simulation runs from **start** to **end** inclusive. Each output variable becomes `<output>_<variable>`, one map per day registered at one-day intervals. Use **-l** to list every variable with its unit; by default a selection is written (`lai`, `dm`, `yield_tot`, `tiltot`, `nmin`, `fngrowth`, `f_protein`, `f_digest_dm`, `lt50`, `sdepth`, `fdepth`), and `variables=all` writes all 108. Outputs report the state at the start of each day, as BASGRA_N does.

### Weather

Six daily STRDS are needed: **tmin** and **tmax** \[°C\] (or **tavg** for both, which is how BASGRA_N's own Bioforsk weather files are used), **rain** \[mm/day\], **rad_glob** \[MJ/m2/day\], **vp** \[kPa\] and **wind** \[m/s\]. A map must cover every simulated day; **gap_fill** lets a map be carried forward over a few missing days. A weather map that is NULL on a simulated cell is an error: restrict the simulation with **mask**.

The atmospheric CO2 concentration is either a daily STRDS (**co2**) or a constant (**co2_ppm**, default 350 ppm, BASGRA_N's fixed value).

The latitude of each cell is computed from the region, so that the day length is right across a region spanning several degrees; the `lat` of the parameter set is not used.

### Parameters

BASGRA_N's 22 calibrated parameter sets are shipped; **-s** lists them and **parameter_set** chooses one. The default, `searheim_timcom`, is the timothy (*Phleum pratense*) set of BASGRA_N's own example run at Særheim, Norway. The other sets cover Norwegian sites (Apelsvoll, Fureneset, Holt, Kvithamar, Særheim, cultivar Grindstad), Finland (Maaninka, Rovaniemi), Sweden (Umeå, Kungsängen, Lanna, Karlslund, Klevarp, Tönnersa) and Canada (Québec, Lacombe, Fredericton).

On top of the set, **parameters** reads a file of `name,value` rows, **parameter_values** sets single values, and **parameter_maps** reads a parameter from a raster so that it varies across the region (soil water contents, for instance). Names are those of BASGRA_N, case-insensitive. Besides its 113 parameters, the initial states that BASGRA_N fixes may be set: `clvdi`, `cstubi`, `drystori`, `fdepthi`, `sdepthi`, `tanaeri`, `wapli`, `wapsi`, `wasi`, `wetstori`, `nrti`, `nshi`, `tilg1i`, `tilg2i`, `tilvi`, `wali`, `o2i`, `csomf0`, `csoms0`, `nlitt0`, `nsomf0`, `nsoms0`. A start in winter, with snow or frozen soil, needs them.

### Management

Cuts come either from **cut_dates**, the same for every cell (a day of year repeats every year, a date applies once), or from **cut_strds**, where a non-zero value cuts that cell on that day (a mowing detection, for instance). Without either the sward is never cut.

Mineral fertilisation is given by **fert_dates** as `date/amount` pairs in kg N/ha; the amounts are multiplied by the parameter `nfertmult`. Atmospheric nitrogen deposition is either a constant (**ndep**) or a calendar (**ndep_dates**), both in kg N/ha/yr; a calendar is interpolated linearly between its points as BASGRA_N does, and must cover the whole simulated period. Two events on the same date are refused.

## NOTES

### Relation to the BASGRA Fortran

The model code follows BASGRA_N's Fortran (github.com/MarcelVanOijen/BASGRA_N, 2018). Its test suite compiles that Fortran, in double precision, and compares all 96 outputs both report, day by day: BASGRA_N's Særheim 2000 example run, four years with snow, soil frost and an iced pool, an 8 °C colder climate, the southern hemisphere, the equator, CO2 at 550 ppm and other calibrated sets. They agree to the float32 precision of the output maps. A stored output of BASGRA_N's own single-precision BASGRA.DLL is reproduced to 1e-5.

Where *t.basgra* departs from BASGRA_N:

- **Day length** is that of the current day. BASGRA_N computes it before updating the day of year, so it lags by one day, and its first day uses an uninitialised value.
- **CO2** can vary from day to day (from BASGRAN, D. Cameron, 2022).
- **Initial states** can be set (prepared, but commented out, in BASGRAN).
- **Transpiration at saturation**: with `fwcwet = 1`, as in every shipped set, BASGRA_N divides by zero; the limit (full transpiration below saturation, none at or above it) is used instead.
- **An empty snow pack is cleared**: BASGRA_N reaches the same result through a 0/0 that gfortran happens to resolve that way.
- **A dead sward stays finite**: when a sward dies completely (an extreme winter), BASGRA_N's shoot nitrogen turns NaN and so does every state after it; *t.basgra* keeps a finite, dead sward.
- BASGRAN's ordering, which removes the cut before the day's growth, is not used: it subtracts the harvested shoot nitrogen a day late.

### Relation to GraMinR and t.graminr

The `basgra` model of GraMinR (R) and of *t.graminr* descends from the same Fortran, but carries errors that *t.basgra* does not:

- the day length is zero on every day south of the equator (BASGRA 2014's formula, corrected in BASGRA_N);
- water infiltrating the surface pool is lost (`surfacepool()` does not return it), which only shows with soil frost deeper than 0.2 m;
- a snow depth with no snow left never melts, and goes on insulating the soil: over 1999-2002 at Særheim it lowers the harvested yield from 3174 to 1184 g DM/m2;
- `HardRate` divides by the leaf carbon, NaN once it is zero;
- with remote-sensing evaporation and transpiration given, N2O and NO emission are zero.

### Performance

Each cell is simulated independently, vectorised over the cells with NumPy, so a run costs about the same per day whatever the number of cells, up to **chunk** cells at a time. The weather is read once into a memory-mapped store. Progress is reported through *g.message* percentages, which MetaMonitor picks up.

## EXAMPLES

Daily weather STRDS for 2020-2022, two cuts and two dressings a year, 2 kg N/ha/yr deposition, every variable written:

``` sh
g.region raster=elevation res=1000 -p
t.basgra start=2020-01-01 end=2022-12-31 output=bg \
    tmin=era5_tmin tmax=era5_tmax rain=era5_rain rad_glob=era5_rad \
    vp=era5_vp wind=era5_wind \
    cut_dates=160,220 \
    fert_dates=2020-04-25/140,2020-06-10/80,2021-04-25/140,2021-06-10/80,2022-04-25/140,2022-06-10/80 \
    ndep=2 variables=all
t.rast.list bg_yield_tot
```

The same with the Finnish Maaninka calibration, a soil porosity map, and CO2 rising from 410 to 420 ppm (here as a daily STRDS):

``` sh
t.basgra -s
t.basgra start=2020-01-01 end=2022-12-31 output=mk \
    tavg=tmean rain=rain rad_glob=rad vp=vp wind=wind co2=co2_daily \
    parameter_set=maaninka parameter_maps=wcst=soil_porosity \
    cut_dates=170,230 fert_dates=2020-05-10/100,2021-05-10/100,2022-05-10/100
```

## REFERENCES

- Höglind, M., Van Oijen, M., Cameron, D., Persson, T. (2016). *Process-based simulation of growth and overwintering of grassland using the BASGRA model.* Ecological Modelling 335, 1-15. [doi:10.1016/j.ecolmodel.2016.04.024](https://doi.org/10.1016/j.ecolmodel.2016.04.024)
- Höglind, M., Cameron, D., Persson, T., Huang, X., Van Oijen, M. (2020). *BASGRA_N: A model for grassland productivity, quality and greenhouse gas balance.* Ecological Modelling 417, 108925. [doi:10.1016/j.ecolmodel.2019.108925](https://doi.org/10.1016/j.ecolmodel.2019.108925)
- Van Oijen, M., Höglind, M., Hanslin, H.M., Caldwell, N. (2005). *Process-based modeling of timothy regrowth.* Agronomy Journal 97, 1295-1303.
- Thorsen, S.M., Höglind, M. (2010). *Modelling cold hardening and dehardening in timothy. Sensitivity analysis and Bayesian model comparison.* Agricultural and Forest Meteorology 150, 1529-1542.
- Thorsen, S.M., Roer, A.-G., Van Oijen, M. (2010). *Modelling the dynamics of snow cover, soil frost and surface ice in Norwegian grasslands.* Polar Research 29, 110-126.
- Korhonen, P., Palosuo, T., Persson, T., et al. (2018). *Modelling grass yields in northern climates - a comparison of three growth models for timothy.* Field Crops Research 224, 37-47.
- Woodward, S.J.R., Van Oijen, M., Griffiths, W.M., Beukes, P.C., Chapman, D.F. (2020). *Identifying causes of low persistence of perennial ryegrass (Lolium perenne) dairy pasture using the Basic Grassland model (BASGRA).* Grass and Forage Science 75, 45-63.

## SEE ALSO

*[g.region](g.region.html), [t.create](t.create.html), [t.graminr](t.graminr.html), [t.rast.aggregate](t.rast.aggregate.html), [t.rast.list](t.rast.list.html), [t.rast.univar](t.rast.univar.html), [t.register](t.register.html)*

## AUTHORS

Yann Chemin

BASGRA 2014: Marcel van Oijen, Mats Höglind, David Cameron and Stig Morten Thorsen. BASGRA_N: Marcel van Oijen, Mats Höglind, David Cameron and Tomas Persson.

The parts of *t.basgra* translated from BASGRA_N (nitrogen, soil carbon, forage quality, and BASGRA_N's changes to BASGRA 2014) are under GPL-3.0-or-later, as BASGRA_N is. The BASGRA 2014 processes and the module's own code are under the Unlicense. The installed module as a whole is therefore GPL-3.0-or-later. The `LICENSE` file of the source lists each part.

<!-- source: t.basgra.md -->

## DESCRIPTION

*t.basgra* runs BASGRA_N, the BASic GRAssland model with nitrogen cycle
and forage quality (Höglind et al., 2020), on every cell of the current
computational region, and writes one space-time raster dataset (STRDS)
per output variable.

BASGRA simulates a cut, fertilised grass sward on a daily time step:

- growth driven by light interception and a CO2- and
  temperature-dependent light-use efficiency, with a reserve pool used for
  regrowth after cuts and in spring;
- vegetative and generative tillers, leaf appearance and elongation,
  phenology and vernalisation;
- the soil water balance, and the reduction of transpiration and growth by
  drought;
- **overwintering**: frost hardening and dehardening (LT50), frost kill,
  snow accumulation and melt, soil freezing and thawing, an iced surface
  pool, and damage from anaerobic conditions under ice;
- the soil carbon and nitrogen cycle (litter, fast and slow organic
  matter, mineral nitrogen), plant nitrogen and the nitrogen limitation of
  growth, nitrogen leaching and N2O/NO emission;
- the cell-wall content and digestibility of leaves and stems, and the
  crude protein of the shoot.

The simulation runs from **start** to **end** inclusive. Each output
variable becomes `<output>_<variable>`, one map per day registered at
one-day intervals. Use **-l** to list every variable with its unit;
by default a selection is written (`lai`, `dm`, `yield_tot`, `tiltot`,
`nmin`, `fngrowth`, `f_protein`, `f_digest_dm`, `lt50`, `sdepth`,
`fdepth`), and `variables=all` writes all 108. Outputs report the state at
the start of each day, as BASGRA_N does.

### Weather

Six daily STRDS are needed: **tmin** and **tmax** [°C] (or **tavg** for
both, which is how BASGRA_N's own Bioforsk weather files are used),
**rain** [mm/day], **rad_glob** [MJ/m2/day], **vp** [kPa] and **wind**
[m/s]. A map must cover every simulated day; **gap_fill** lets a map be
carried forward over a few missing days. A weather map that is NULL on a
simulated cell is an error: restrict the simulation with **mask**.

The atmospheric CO2 concentration is either a daily STRDS (**co2**) or a
constant (**co2_ppm**, default 350 ppm, BASGRA_N's fixed value).

The latitude of each cell is computed from the region, so that the day
length is right across a region spanning several degrees; the `lat` of
the parameter set is not used.

### Parameters

BASGRA_N's 22 calibrated parameter sets are shipped; **-s** lists them
and **parameter_set** chooses one. The default, `searheim_timcom`, is the
timothy (*Phleum pratense*) set of BASGRA_N's own example run at
Særheim, Norway. The other sets cover Norwegian sites (Apelsvoll,
Fureneset, Holt, Kvithamar, Særheim, cultivar Grindstad), Finland
(Maaninka, Rovaniemi), Sweden (Umeå, Kungsängen, Lanna, Karlslund,
Klevarp, Tönnersa) and Canada (Québec, Lacombe, Fredericton).

On top of the set, **parameters** reads a file of `name,value` rows,
**parameter_values** sets single values, and **parameter_maps** reads a
parameter from a raster so that it varies across the region (soil water
contents, for instance). Names are those of BASGRA_N, case-insensitive.
Besides its 113 parameters, the initial states that BASGRA_N fixes may be
set: `clvdi`, `cstubi`, `drystori`, `fdepthi`, `sdepthi`, `tanaeri`,
`wapli`, `wapsi`, `wasi`, `wetstori`, `nrti`, `nshi`, `tilg1i`, `tilg2i`,
`tilvi`, `wali`, `o2i`, `csomf0`, `csoms0`, `nlitt0`, `nsomf0`,
`nsoms0`. A start in winter, with snow or frozen soil, needs them.

### Management

Cuts come either from **cut_dates**, the same for every cell (a day of
year repeats every year, a date applies once), or from **cut_strds**,
where a non-zero value cuts that cell on that day (a mowing detection,
for instance). Without either the sward is never cut.

Mineral fertilisation is given by **fert_dates** as `date/amount` pairs
in kg N/ha; the amounts are multiplied by the parameter `nfertmult`.
Atmospheric nitrogen deposition is either a constant (**ndep**) or a
calendar (**ndep_dates**), both in kg N/ha/yr; a calendar is interpolated
linearly between its points as BASGRA_N does, and must cover the whole
simulated period. Two events on the same date are refused.

## NOTES

### Relation to the BASGRA Fortran

The model code follows BASGRA_N's Fortran (github.com/MarcelVanOijen/BASGRA_N,
2018). Its test suite compiles that Fortran, in double precision, and
compares all 96 outputs both report, day by day: BASGRA_N's Særheim 2000
example run, four years with snow, soil frost and an iced pool, an 8 °C
colder climate, the southern hemisphere, the equator, CO2 at 550 ppm and
other calibrated sets. They agree to the float32 precision of the output
maps. A stored output of BASGRA_N's own single-precision BASGRA.DLL is
reproduced to 1e-5.

Where *t.basgra* departs from BASGRA_N:

- **Day length** is that of the current day. BASGRA_N computes it before
  updating the day of year, so it lags by one day, and its first day uses
  an uninitialised value.
- **CO2** can vary from day to day (from BASGRAN, D. Cameron, 2022).
- **Initial states** can be set (prepared, but commented out, in
  BASGRAN).
- **Transpiration at saturation**: with `fwcwet = 1`, as in every shipped
  set, BASGRA_N divides by zero; the limit (full transpiration below
  saturation, none at or above it) is used instead.
- **An empty snow pack is cleared**: BASGRA_N reaches the same result
  through a 0/0 that gfortran happens to resolve that way.
- **A dead sward stays finite**: when a sward dies completely (an extreme
  winter), BASGRA_N's shoot nitrogen turns NaN and so does every state
  after it; *t.basgra* keeps a finite, dead sward.
- BASGRAN's ordering, which removes the cut before the day's growth, is
  not used: it subtracts the harvested shoot nitrogen a day late.

### Relation to GraMinR and t.graminr

The `basgra` model of GraMinR (R) and of *t.graminr* descends from the same
Fortran, but carries errors that *t.basgra* does not:

- the day length is zero on every day south of the equator (BASGRA 2014's
  formula, corrected in BASGRA_N);
- water infiltrating the surface pool is lost (`surfacepool()` does not
  return it), which only shows with soil frost deeper than 0.2 m;
- a snow depth with no snow left never melts, and goes on insulating the
  soil: over 1999-2002 at Særheim it lowers the harvested yield from 3174
  to 1184 g DM/m2;
- `HardRate` divides by the leaf carbon, NaN once it is zero;
- with remote-sensing evaporation and transpiration given, N2O and NO
  emission are zero.

### Performance

Each cell is simulated independently, vectorised over the cells with
NumPy, so a run costs about the same per day whatever the number of
cells, up to **chunk** cells at a time. The weather is read once into a
memory-mapped store. Progress is reported through *g.message*
percentages, which MetaMonitor picks up.

## EXAMPLES

Daily weather STRDS for 2020-2022, two cuts and two dressings a year,
2 kg N/ha/yr deposition, every variable written:

```sh
g.region raster=elevation res=1000 -p
t.basgra start=2020-01-01 end=2022-12-31 output=bg \
    tmin=era5_tmin tmax=era5_tmax rain=era5_rain rad_glob=era5_rad \
    vp=era5_vp wind=era5_wind \
    cut_dates=160,220 \
    fert_dates=2020-04-25/140,2020-06-10/80,2021-04-25/140,2021-06-10/80,2022-04-25/140,2022-06-10/80 \
    ndep=2 variables=all
t.rast.list bg_yield_tot
```

The same with the Finnish Maaninka calibration, a soil porosity map, and
CO2 rising from 410 to 420 ppm (here as a daily STRDS):

```sh
t.basgra -s
t.basgra start=2020-01-01 end=2022-12-31 output=mk \
    tavg=tmean rain=rain rad_glob=rad vp=vp wind=wind co2=co2_daily \
    parameter_set=maaninka parameter_maps=wcst=soil_porosity \
    cut_dates=170,230 fert_dates=2020-05-10/100,2021-05-10/100,2022-05-10/100
```

## REFERENCES

- Höglind, M., Van Oijen, M., Cameron, D., Persson, T. (2016).
  *Process-based simulation of growth and overwintering of grassland
  using the BASGRA model.* Ecological Modelling 335, 1-15.
  [doi:10.1016/j.ecolmodel.2016.04.024](https://doi.org/10.1016/j.ecolmodel.2016.04.024)
- Höglind, M., Cameron, D., Persson, T., Huang, X., Van Oijen, M.
  (2020). *BASGRA_N: A model for grassland productivity, quality and
  greenhouse gas balance.* Ecological Modelling 417, 108925.
  [doi:10.1016/j.ecolmodel.2019.108925](https://doi.org/10.1016/j.ecolmodel.2019.108925)
- Van Oijen, M., Höglind, M., Hanslin, H.M., Caldwell, N. (2005).
  *Process-based modeling of timothy regrowth.* Agronomy Journal 97,
  1295-1303.
- Thorsen, S.M., Höglind, M. (2010). *Modelling cold hardening and
  dehardening in timothy. Sensitivity analysis and Bayesian model
  comparison.* Agricultural and Forest Meteorology 150, 1529-1542.
- Thorsen, S.M., Roer, A.-G., Van Oijen, M. (2010). *Modelling the
  dynamics of snow cover, soil frost and surface ice in Norwegian
  grasslands.* Polar Research 29, 110-126.
- Korhonen, P., Palosuo, T., Persson, T., et al. (2018). *Modelling
  grass yields in northern climates - a comparison of three growth models
  for timothy.* Field Crops Research 224, 37-47.
- Woodward, S.J.R., Van Oijen, M., Griffiths, W.M., Beukes, P.C.,
  Chapman, D.F. (2020). *Identifying causes of low persistence of
  perennial ryegrass (Lolium perenne) dairy pasture using the Basic
  Grassland model (BASGRA).* Grass and Forage Science 75, 45-63.

## SEE ALSO

*[g.region](g.region.md),
[t.create](t.create.md),
[t.graminr](t.graminr.md),
[t.rast.aggregate](t.rast.aggregate.md),
[t.rast.list](t.rast.list.md),
[t.rast.univar](t.rast.univar.md),
[t.register](t.register.md)*

## AUTHORS

Yann Chemin

BASGRA 2014: Marcel van Oijen, Mats Höglind, David Cameron and Stig
Morten Thorsen. BASGRA_N: Marcel van Oijen, Mats Höglind, David Cameron and
Tomas Persson.

The parts of *t.basgra* translated from BASGRA_N (nitrogen, soil carbon,
forage quality, and BASGRA_N's changes to BASGRA 2014) are under
GPL-3.0-or-later, as BASGRA_N is. The BASGRA 2014 processes and the module's
own code are under the Unlicense. The installed module as a whole is
therefore GPL-3.0-or-later. The `LICENSE` file of the source lists each part.

