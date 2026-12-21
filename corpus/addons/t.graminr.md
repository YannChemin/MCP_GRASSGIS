# t.graminr

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/t.graminr_orig`
> **Language**: make, python, shell. Entry point: `t.graminr.py`.
> **Status**: local source; not necessarily published online.

Runs the GraMinR grassland growth models over every grassland pixel of a region and writes one space-time raster dataset per output variable.

## Interface (from parser directives / C definitions)

Flags:

- `-l` List the output variables of the chosen model and exit
- `-r` Download the remotely sensed leaf area index (MODIS MOD15A2H, 8-day, 500 m) through r.in.modis
- `-g` Use Google Earth Engine instead of Microsoft Planetary Computer for the land-cover download
- `-k` Keep the downloaded and intermediate maps instead of leaving only the model outputs

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| model | string | yes | no | modvege | Grassland model to run |
| start | string | yes |  |  | First simulated day, YYYY-MM-DD |
| end | string | yes |  |  | Last simulated day, YYYY-MM-DD (inclusive) |
| output |  | yes |  |  | Prefix of the outputs; each variable becomes the STRDS <output>_<variable> |
| variables | string | no | yes |  | Output variables to write (default: a small, model-specific selection; use -l to list every variable a model offers, or variables=all for all of them) |
| parameters |  | no |  |  | Two-column name,value parameter CSV, in GraMinR's read_config() format (default: the set shipped for the chosen model) |
| name=raster | string | no | yes |  | Parameters that vary per pixel, as name=raster pairs (for example WHC=soil_whc,NI=nutrition_index) |
| name=value | string | no | yes |  | Parameters overridden on the command line, as name=value pairs (for example ST1=550,NI=0.8) |
| grassland |  | no |  |  | Raster restricting the simulation to grassland. Either a land-cover map, with its classes given by grassland_classes=, or a ready-made mask whose non-null, non-zero cells are grassland. Downloaded through r.in.landcover when left empty |
| grassland_classes | string | no | yes |  | Class codes of grassland in grassland=, when it is a land-cover map (default: the grassland classes of the chosen landcover_collection) |
| landcover_collection | string | no | no | esa-worldcover | Land-cover collection r.in.landcover downloads when grassland= is empty |
| landcover_year | string | no |  |  | Year of the downloaded land cover (default: the year the simulation starts, or the nearest year the collection covers) |
| climate | string | no | no | era5 | Where the climate forcings come from |
| climate_prefix | string | no |  | graminr_climate | STRDS name prefix of the downloaded climate data |
| cache_dir |  | no |  |  | Directory to cache downloaded climate files in, reused by later runs |
| par_fraction | double | no |  | 0.48 | Photosynthetically active radiation as a fraction of global radiation, used to derive rad_par |
| et_pot_method | string | no | no | dataset | How potential evapotranspiration is obtained |
| ecmwf_dataset | string | no |  | ifs_oper | ECMWF open-data forecast dataset used with climate=ecmwf |
| tavg |  | no |  |  | STRDS of mean air temperature [degree C] |
| tmin |  | no |  |  | STRDS of minimum air temperature [degree C] |
| tmax |  | no |  |  | STRDS of maximum air temperature [degree C] |
| rain |  | no |  |  | STRDS of precipitation [mm/day] |
| rad_glob |  | no |  |  | STRDS of global radiation [MJ/m2/day] |
| rad_par |  | no |  |  | STRDS of photosynthetically active radiation [MJ/m2/day]; derived from rad_glob through par_fraction= when absent |
| et_pot |  | no |  |  | STRDS of potential evapotranspiration [mm/day] |
| vp |  | no |  |  | STRDS of actual vapour pressure [kPa] |
| wind |  | no |  |  | STRDS of wind speed at 2 m [m/s] |
| lai_rs |  | no |  |  | STRDS of remotely sensed leaf area index [m2/m2], overriding the modelled LAI where it has a value |
| et_act_rs |  | no |  |  | STRDS of remotely sensed actual evapotranspiration [mm/day], overriding the modelled soil evaporation |
| t_act_rs |  | no |  |  | STRDS of remotely sensed actual transpiration [mm/day], overriding the modelled transpiration |
| modis_prefix | string | no |  | graminr_modis | Raster name prefix of the MODIS products downloaded with -r |
| gap_fill | integer | no |  | 0 | Days a map may be carried forward when no map covers a simulated day; 8 or 16 lets a MODIS composite force every day of its period |
| cut_strds |  | no |  |  | STRDS of cut/harvest days, one value per pixel per day: a flag for LINGRA, BASGRA and GrasProg, a residual cut height [m] for ModVege and GrasSim |
| cut_dates | string | no | yes |  | Cut/harvest calendar shared by every pixel: a day of year (1-366, repeated every year) and/or a date (YYYY-MM-DD). Mutually exclusive with cut_strds= |
| cut_height | double | no |  |  | Residual sward height [m] assigned to the days of cut_dates= for ModVege and GrasSim (default: the parameter set's DEFAULT_CUT_HEIGHT) |
| date/amount | string | no | yes |  | Mineral nitrogen fertilisation of BASGRA and GrasSim, as date/amount pairs in kg N/ha (for example 2024-04-05/60,2024-06-20/40) |
| date/amount | string | no | yes |  | Organic nitrogen fertilisation of GrasSim, as date/amount pairs in kg N/ha |
| date/rate | string | no | yes |  | Background nitrogen deposition of BASGRA, as date/rate pairs in kg N/ha/day, interpolated linearly between the points |
| elevation |  | no |  |  | Elevation raster [m] used by the LINGRA reference evapotranspiration (default: the ELEV parameter, the same everywhere) |
| chunk | integer | no |  | 200000 | Number of grassland pixels held in memory at once; lower it on a memory-tight machine, raise it for speed |

## Source map

- `graminr_lib/basgra.py`: `day_length@144`, `penman@158`, `lue_co2_tm@179`, `run@198`
- `graminr_lib/core.py`: `afgen@17`, `clamp@41`, `limit01@50`, `safe_div@55`, `as_array@73`, `year_cumsum@89`, `trailing_mean@110`, `day_of_year_length@128`
- `graminr_lib/cutdates.py`: `_read_raster@22`, `parse_cut_dates@29`
- `graminr_lib/fetch.py`: `kelvin_to_celsius@104`, `dewpoint_to_vapour_pressure@108`, `wind_10m_to_2m@113`, `wind_speed@118`, `era5_variables_for@122`, `ecmwf_parameters_for@132`, `download_era5@142`, `download_ecmwf@165`, `download_landcover@232`, `grassland_mask@268`, `download_modis@298`, `build_forcings@344`, `_constant@436`, `_era5_forcing@451`, `_ecmwf_forcing@490`, `extraterrestrial_radiation@550`
- `graminr_lib/gio.py`: `region_shape@27`, `latitude_longitude_arrays@33`, `read_raster@99`, `write_raster@105`, `strds_maps@114`, `_parse_time@144`, `simulated_days@256`, `set_raster_metadata@264`, `register_strds@289`
- `graminr_lib/grasprog.py`: `_estimate_rs@65`, `_estimate_w0@70`, `_compartment@76`, `_calculate_ri@90`, `_calculate_ti@110`, `run@126`
- `graminr_lib/grassim.py`: `soil_hydro@118`, `daily_kc@128`, `thermal_sum@137`, `f_w@161`, `f_t@180`, `f_par@199`, `f_sea@204`, `f_n@226`, `run@231`
- `graminr_lib/lingra.py`: `check_angstrom@166`, `sat_vapour_pressure@187`, `sweaf@192`, `astro@200`, `penman@259`, `penman_monteith@295`, `reference_et@326`, `run@339`
- `graminr_lib/modvege.py`: `f_water_stress@106`, `f_temperature@134`, `f_sea@150`, `f_par_i@168`, `f_clai@173`, `potential_growth@178`, `actual_et@184`, `_age_class_three@200`, `_age_class_ramp@205`, `_exe_cut@210`, `_available_above@217`, `run@221`
- `graminr_lib/msg.py`: `fatal@28`, `warning@35`, `message@42`, `verbose@49`, `percent@54`, `translate@59`
- `graminr_lib/params.py`: `default_parameter_file@38`, `read_parameter_csv@58`, `_to_number@88`, `_to_table@95`, `cast_parameters@103`, `_collect_compartments@175`, `_grassim_extras@189`, `_check_required@216`, `apply_parameter_rasters@231`, `load@280`
- `t.graminr.py`: `unit_of@592`, `cleanup@615`, `parse_date@636`, `preflight@670`, `resolve_variables@752`, `build_mask@776`, `collect_sources@856`, `_modis_date@1003`, `main@1011`, `_slice_parameters@1316`
- `tests/test_basgra_fortran.py`: `_reference@128`, `_inputs@135`, `test_weather_window_matches_the_reference@183`, `test_fortran_reports_the_previous_days_daylength@193`, `test_matches_the_fortran_reference@209`, `test_near_zero_rates_match_on_an_absolute_scale@225`, `test_the_default_offset_is_graminrs_current_day@237`
- `tests/test_calendars.py`: `test_parse_cut_dates_separates_days_of_year_from_dates@28`, `test_parse_cut_dates_refuses_nonsense@35`, `test_cut_calendar_repeats_a_day_of_year_every_year@40`, `test_cut_calendar_carries_the_cut_value_not_just_a_flag@48`, `test_cut_calendar_refuses_two_sources@54`, `test_cut_calendar_without_a_source_schedules_nothing@59`, `test_event_calendar_places_amounts_on_their_days@65`, `test_event_calendar_interpolates_when_asked@74`, `test_event_calendar_without_interpolation_leaves_zeros_between@86`, `test_event_calendar_refuses_malformed_pairs@94`, `test_event_calendar_empty_text_is_all_zeros@99`
- `tests/test_grassim_excel.py`: `_inputs@90`, `_reference@125`, `test_the_reference_schedule_is_the_one_used@129`, `test_matches_the_grassim_workbook@147`, `test_total_harvest_matches_the_scenario_summary@164`, `test_cut_height_is_a_length_not_a_flag@179`
- `tests/test_lingra_pcse.py`: `_inputs@75`, `_reference@111`, `_worst_relative@118`, `test_matches_pcse_to_single_precision@130`, `test_reference_et0_is_exact_with_the_files_own_angstrom_pair@139`, `test_mowflag_gating_reproduces_the_graminr_deviation@166`
- `tests/test_modvege_grasprog.py`: `_params@38`, `_forcing@47`, `test_modvege_runs_on_its_example_series@77`, `test_modvege_cutting_removes_biomass_and_is_cumulative@91`, `test_modvege_temperature_sum_resets_each_calendar_year@130`, `test_grasprog_runs_and_waits_for_the_temperature_sum@144`, `test_grasprog_waterstress_off_tops_the_soil_up@159`, `test_grasprog_cut_lowers_the_standing_weight@172`, `test_gcut_means_a_height_in_modvege_and_a_flag_in_grasprog@194`
- `tests/test_params.py`: `_raw@23`, `test_every_model_ships_a_loadable_default_set@43`, `test_the_default_set_runs_the_model_for_a_few_days@52`, `test_a_scalar_is_cast_to_a_float@84`, `test_a_comma_separated_value_is_cast_to_a_tuple@92`, `test_a_one_element_list_collapses_to_a_scalar@99`, `test_a_non_numeric_value_is_kept_as_text_not_coerced@104`, `test_a_missing_required_parameter_is_refused@110`, `test_an_unknown_model_has_no_default_file@116`, `test_every_required_forcing_can_actually_be_supplied@121`
- `tests/xlsx_reader.py`: `_column@22`, `_column_index@27`, `read_sheet@34`

## Documentation found in the project

<!-- source: t.graminr.html -->

## DESCRIPTION

*t.graminr* runs the grassland growth models of the [GraMinR](https://github.com/YannChemin/graminr) package over every grassland pixel of the current computational region and writes one space-time raster dataset (STRDS) per output variable.

Five models are available through **model**:

| **model**  | Description                                                     |
|------------|-----------------------------------------------------------------|
| `lingra`   | LINGRA: light interception and use, with the PCSE water balance |
| `modvege`  | ModVege: four biomass compartments (Jouven et al., 2006)        |
| `basgra`   | BASGRA: carbon and nitrogen, snow, soil frost, winter hardening |
| `grasprog` | GrasProg/FOPROQ: growth indices per regrowth compartment        |
| `grassim`  | GrasSim: four compartments with a full nitrogen balance         |

Each model is a daily time step applied to every pixel independently. The simulation runs from **start** to **end** inclusive, and the results are written as `<output>_<variable>`, one STRDS per variable, registered at one-day intervals.

Use the **-l** flag to list the variables a model offers. By default a small, model-specific selection is written; **variables** selects others, and `variables=all` writes every one.

### Self-provisioning

The module can acquire everything it needs by itself, so that a run needs no prepared data:

- the climate forcings through *t.in.era5* (ERA5-Land reanalysis) or *t.in.ecmwf* (IFS/AIFS open-data forecasts), selected with **climate**;
- the grassland mask through *r.in.landcover*, when **grassland** is left empty;
- the optional remotely sensed leaf area index through *r.in.modis*, with the **-r** flag.

ERA5-Land is a reanalysis and so suits a past or current period; the ECMWF open data are forecasts and suit the coming days. Both are reduced to the same daily forcings: temperature from kelvin to degrees Celsius, dewpoint to actual vapour pressure, wind from 10 m to 2 m, and radiation to MJ/m²/day. The conversions are applied to the pixel values as they are read, so no derived maps are left in the mapset.

The ECMWF open data publish no potential evaporation, so a model that needs **et_pot** must be run with `et_pot_method=hargreaves`, which estimates reference evapotranspiration after Hargreaves and Samani (1985) from temperature and latitude. Asking for `climate=ecmwf` with `et_pot_method=dataset` fails rather than substituting anything silently.

With `climate=strds` the forcings are taken from existing datasets named through **tavg**, **tmin**, **tmax**, **rain**, **rad_glob**, **rad_par**, **et_pot**, **vp** and **wind**. Any of them may also be given alongside `climate=era5` or `climate=ecmwf`, in which case the named dataset is used and that variable is not downloaded.

### Restricting the run to grassland

**grassland** takes either a land-cover map, whose grassland classes are named by **grassland_classes**, or a ready-made mask whose non-null and non-zero cells are grassland. Left empty, the map is downloaded with *r.in.landcover* from the collection given by **landcover_collection**, and the grassland classes of that collection are used.

Only the masked pixels are simulated, and the outputs are NULL elsewhere.

**-r** downloads MODIS leaf area index (`modis-15A2H-061`, `Lai_500m`, 8-day, 500 m). It does not download evapotranspiration: the only MOD16 collection published on Planetary Computer is `modis-16A3GF-061`, which is gap-filled per *year*, and one value a year cannot force a daily model. **et_act_rs** and **t_act_rs** therefore have to be supplied as datasets if they are wanted at all; left empty, the model computes them itself.

### Composite forcings and gap filling

An 8-day or 16-day MODIS composite does not cover every simulated day. **gap_fill** is the number of days a map may be carried forward when no map covers a day, so `gap_fill=8` lets an 8-day composite force each day of its period without resampling it into thousands of maps.

### Cuts, grazing and fertilisation

A cutting calendar is given either per pixel through **cut_strds** or, shared by every pixel, through **cut_dates**; the two are mutually exclusive. **cut_dates** takes days of year (1-366, repeated every year) and dates (`YYYY-MM-DD`). With neither, the model falls back on its own cutting rule where it has one, as LINGRA does with `imopt=1`.

GraMinR's `gcut` does not mean the same thing in every model, and *t.graminr* feeds each model the right quantity:

| Model                    | What `gcut` carries                    |
|--------------------------|----------------------------------------|
| LINGRA, BASGRA, GrasProg | a flag: the day is a cutting day       |
| ModVege, GrasSim         | the residual cutting height, in metres |

For ModVege and GrasSim the height comes from **cut_height**, defaulting to the parameter set's `DEFAULT_CUT_HEIGHT` (0.05 m). Passing a flag where a height is expected is silently wrong rather than an error -- a height of 1 m is above the sward, so almost nothing is removed -- which is why the height is a separate option.

Nitrogen is supplied as date/amount pairs: **fert_dates** (mineral nitrogen, BASGRA and GrasSim), **fert_org_dates** (organic nitrogen, GrasSim) and **ndep_dates** (background deposition, BASGRA, interpolated linearly between the given points).

### Parameters

**parameters** takes a two-column `name,value` CSV in the format of GraMinR's `read_config()`. Without it, the set shipped for the chosen model is used. Individual values are overridden on the command line with **parameter_values**, and any parameter can be made to vary across the region by naming a raster for it in **parameter_maps**, for instance `parameter_maps=WHC=soil_whc,NI=nutrition_index`.

### Memory

The forcings are read once into memory-mapped per-day, per-pixel stores and the run is then chunked over pixels, **chunk** at a time, so a multi-year run over a million pixels stays within the memory of an ordinary machine. Lower **chunk** on a memory-tight machine and raise it for speed.

Progress is reported through `G_percent()`, which [MetaMonitor](https://github.com/YannChemin/MetaMonitor) picks up.

### Units

The models do not share units, and the same name can mean different things in different ones. BASGRA keeps the Fortran's g C/m², g N/m² and g DM/m², while ModVege, GrasProg and GrasSim work in kg DM/ha and kg N/ha -- so `nmin` is g N/m² under `model=basgra` and kg N/ha under `model=grassim`.

The **-l** flag prints each variable with its unit, every output raster carries it (`r.info`), and it is named in the STRDS description (`t.info`). A variable with no unit printed is dimensionless: an index, a fraction or a status.

The *inputs* are not asymmetric in the same way. **fert_dates**, **fert_org_dates** and **ndep_dates** are in kg N/ha and kg N/ha/day for every model, because that is how a dressing is quoted; for BASGRA they are converted to g N/m² on the way in. So a 60 kg N/ha dressing is written `2024-04-10/60` whichever model is run, while BASGRA then reports the resulting `nmin` as 6 g N/m² and GrasSim as 60 kg N/ha.

## NOTES

### PaSim is not included

GraMinR's sixth model, PaSim, is deliberately absent.

### Deviations from GraMinR's R code

Two places where this port does not reproduce GraMinR's R exactly. Both are deliberate and both are covered by the tests.

**LINGRA, photosynthesis on a cutting day.** GraMinR suspends assimilation on every scheduled cutting day; PCSE's LINGRA, which GraMinR was validated against, suspends it only when biomass is actually removed. The two agree until a scheduled cut lands on a day when green leaf weight is already at or below `cwlvg`: nothing is harvested, yet GraMinR still loses that day's assimilation. On the Zegveld 1986 reference run this happens on day of year 240 and costs about 11% of green leaf weight for the rest of the season. The LINGRA parameter `HarvestGate` selects between the two rules and defaults to `harvest`, PCSE's. Set `HarvestGate=mowflag` to reproduce GraMinR's R output.

**ModVege, grazing.** The grazing branch of GraMinR's `modvege` cannot be reached, so grazing is reimplemented here from the published model, as `graze_count` animals of `graze_weight` each, ingesting at most `maxAmountToIngest` and taking from each compartment in proportion to what it offers above the cutting height.

One place where a quirk is preserved rather than corrected: BASGRA's `surfacepool()` computes `poolinfil` but does not return it, so GraMinR's water balance always adds zero there. That branch *is* reachable, so the omission is kept, with a comment, so that results match.

### Installing over an older copy

GRASS resolves an addon from `GRASS_ADDON_BASE` (`~/.grass8/addons` by default) before the source tree's own `dist` directory, so an older copy installed there shadows a newer build and the module appears not to have changed. `install_local.sh` in the source directory builds and then copies the script, the `graminr_lib` package, the parameter sets and the documentation into every GRASS installation on the machine, comparing each installed file with the build afterwards.

### Validation

The ported models are compared against the reference outputs that GraMinR ships, in `tests/`:

| Model    | Reference                               | Agreement                                                           |
|----------|-----------------------------------------|---------------------------------------------------------------------|
| LINGRA   | PCSE, Zegveld 1986, 366 days            | all 14 published variables to 6e-8                                  |
| BASGRA   | BASGRA Fortran, Saerheim 2000, 254 days | 42 of 48 quantities to 1e-5, the rest at the single-precision floor |
| GrasSim  | the original GrasSim workbook, 2019     | all 23 daily quantities within 0.42%, most within 0.01%             |
| ModVege  | none shipped                            | behavioural tests only                                              |
| GrasProg | none shipped                            | behavioural tests only                                              |

The comparison is against the reference output of each original implementation -- PCSE, the BASGRA Fortran, the GrasSim workbook -- not against GraMinR's R, which could not be run here.

Two discrepancies in GraMinR's own reference material were found while doing this and are documented in the tests:

- the LINGRA reference parameter file carries `ANGSTA`/`ANGSTB` = 0.22/0.47, while the PCSE run that produced its reference output used the PCSE and WOFOST defaults 0.18/0.55. The pair enters only the Penman net long-wave term, so it moves `E0`, `ES0` and through them `EVS`, and leaves the Penman-Monteith `ET0` untouched;
- the BASGRA Fortran computes the day length from the *previous* day of year. Its reference output's `DAYL` column equals the same formula at `doy - 1` on all 253 days after the first. This port follows GraMinR in using the current day; the BASGRA parameter `dayl_doy_offset` can be set to `-1` to reproduce the Fortran.

## EXAMPLES

### ModVege over a season, provisioning everything itself

``` sh
t.graminr model=modvege start=2024-03-01 end=2024-10-31 \
    output=modvege_2024 cut_dates=135,175,215,255 cut_height=0.05
```

The grassland mask comes from ESA WorldCover and the climate from ERA5-Land. The outputs are `modvege_2024_gvb`, `modvege_2024_hb` and so on.

### LINGRA on prepared datasets, with a per-pixel soil property

``` sh
t.graminr model=lingra start=2023-01-01 end=2023-12-31 \
    output=lingra_2023 climate=strds \
    tmin=era5_tmin tmax=era5_tmax rad_glob=era5_rad rain=era5_rain \
    vp=era5_vp wind=era5_wind \
    grassland=landcover grassland_classes=30 \
    parameter_maps=RDMSOL=soil_rooting_depth \
    cut_dates=135,165,200,240,280
```

### BASGRA with a nitrogen calendar and MODIS leaf area index

``` sh
t.graminr -r model=basgra start=2024-01-01 end=2024-12-31 \
    output=basgra_2024 gap_fill=8 \
    cut_dates=2024-05-30,2024-08-04 \
    fert_dates=2024-04-24/14,2024-05-30/8 \
    ndep_dates=2024-01-01/0.0055,2024-12-31/0.0055 \
    variables=lai,dry_matter,yield_last,nmin
```

### Listing what a model can write

``` sh
t.graminr -l model=grassim
```

### Aggregating a result to monthly means

``` sh
t.rast.aggregate input=modvege_2024_gvb output=modvege_2024_gvb_monthly \
    basename=gvb_month granularity="1 months" method=average
```

## REFERENCES

- Jouven, M., Carrère, P., Baumont, R. (2006). *Model predicting dynamics of biomass, structure and digestibility of herbage in managed permanent pastures. 1. Model description.* Grass and Forage Science 61(2), 112-124.
- Schapendonk, A.H.C.M., Stol, W., van Kraalingen, D.W.G., Bouman, B.A.M. (1998). *LINGRA, a sink/source model to simulate grassland productivity in Europe.* European Journal of Agronomy 9(2-3), 87-100.
- Höglind, M., Van Oijen, M., Cameron, D., Persson, T. (2016). *Process-based simulation of growth and overwintering of grassland using the BASGRA model.* Ecological Modelling 335, 1-15.
- Hargreaves, G.H., Samani, Z.A. (1985). *Reference crop evapotranspiration from temperature.* Applied Engineering in Agriculture 1(2), 96-99.
- Allen, R.G., Pereira, L.S., Raes, D., Smith, M. (1998). *Crop evapotranspiration: guidelines for computing crop water requirements.* FAO Irrigation and Drainage Paper 56.

## SEE ALSO

*[g.region](g.region.html), [r.in.landcover](r.in.landcover.html), [r.in.modis](r.in.modis.html), [t.create](t.create.html), [t.in.ecmwf](t.in.ecmwf.html), [t.in.era5](t.in.era5.html), [t.rast.aggregate](t.rast.aggregate.html), [t.rast.list](t.rast.list.html), [t.register](t.register.html), [t.support](t.support.html)*

## AUTHORS

Yann Chemin

Ported from the [GraMinR](https://github.com/YannChemin/graminr) R package.

<!-- source: t.graminr.md -->

## DESCRIPTION

*t.graminr* runs the grassland growth models of the
[GraMinR](https://github.com/YannChemin/graminr) package over every
grassland pixel of the current computational region and writes one
space-time raster dataset (STRDS) per output variable.

Five models are available through **model**:

| **model** | Description |
|---|---|
| `lingra` | LINGRA: light interception and use, with the PCSE water balance |
| `modvege` | ModVege: four biomass compartments (Jouven et al., 2006) |
| `basgra` | BASGRA: carbon and nitrogen, snow, soil frost, winter hardening |
| `grasprog` | GrasProg/FOPROQ: growth indices per regrowth compartment |
| `grassim` | GrasSim: four compartments with a full nitrogen balance |

Each model is a daily time step applied to every pixel independently.
The simulation runs from **start** to **end** inclusive, and the results
are written as `<output>_<variable>`, one STRDS per variable, registered
at one-day intervals.

Use the **-l** flag to list the variables a model offers. By default a
small, model-specific selection is written; **variables** selects others,
and `variables=all` writes every one.

### Self-provisioning

The module can acquire everything it needs by itself, so that a run needs
no prepared data:

- the climate forcings through *t.in.era5* (ERA5-Land reanalysis) or
  *t.in.ecmwf* (IFS/AIFS open-data forecasts), selected with **climate**;
- the grassland mask through *r.in.landcover*, when **grassland** is left
  empty;
- the optional remotely sensed leaf area index through *r.in.modis*, with
  the **-r** flag.

ERA5-Land is a reanalysis and so suits a past or current period; the
ECMWF open data are forecasts and suit the coming days. Both are reduced
to the same daily forcings: temperature from kelvin to degrees Celsius,
dewpoint to actual vapour pressure, wind from 10 m to 2 m, and radiation
to MJ/m²/day. The conversions are applied to the pixel values as they are
read, so no derived maps are left in the mapset.

The ECMWF open data publish no potential evaporation, so a model that
needs **et_pot** must be run with `et_pot_method=hargreaves`, which
estimates reference evapotranspiration after Hargreaves and Samani
(1985) from temperature and latitude. Asking for `climate=ecmwf` with
`et_pot_method=dataset` fails rather than substituting anything silently.

With `climate=strds` the forcings are taken from existing datasets named
through **tavg**, **tmin**, **tmax**, **rain**, **rad_glob**,
**rad_par**, **et_pot**, **vp** and **wind**. Any of them may also be
given alongside `climate=era5` or `climate=ecmwf`, in which case the
named dataset is used and that variable is not downloaded.

### Restricting the run to grassland

**grassland** takes either a land-cover map, whose grassland classes are
named by **grassland_classes**, or a ready-made mask whose non-null and
non-zero cells are grassland. Left empty, the map is downloaded with
*r.in.landcover* from the collection given by **landcover_collection**,
and the grassland classes of that collection are used.

Only the masked pixels are simulated, and the outputs are NULL elsewhere.

**-r** downloads MODIS leaf area index (`modis-15A2H-061`, `Lai_500m`,
8-day, 500 m). It does not download evapotranspiration: the only MOD16
collection published on Planetary Computer is `modis-16A3GF-061`, which is
gap-filled per *year*, and one value a year cannot force a daily model.
**et_act_rs** and **t_act_rs** therefore have to be supplied as datasets if
they are wanted at all; left empty, the model computes them itself.

### Composite forcings and gap filling

An 8-day or 16-day MODIS composite does not cover every simulated day.
**gap_fill** is the number of days a map may be carried forward when no
map covers a day, so `gap_fill=8` lets an 8-day composite force each day
of its period without resampling it into thousands of maps.

### Cuts, grazing and fertilisation

A cutting calendar is given either per pixel through **cut_strds** or,
shared by every pixel, through **cut_dates**; the two are mutually
exclusive. **cut_dates** takes days of year (1-366, repeated every year)
and dates (`YYYY-MM-DD`). With neither, the model falls back on its own
cutting rule where it has one, as LINGRA does with `imopt=1`.

GraMinR's `gcut` does not mean the same thing in every model, and
*t.graminr* feeds each model the right quantity:

| Model | What `gcut` carries |
|---|---|
| LINGRA, BASGRA, GrasProg | a flag: the day is a cutting day |
| ModVege, GrasSim | the residual cutting height, in metres |

For ModVege and GrasSim the height comes from **cut_height**, defaulting
to the parameter set's `DEFAULT_CUT_HEIGHT` (0.05 m). Passing a flag
where a height is expected is silently wrong rather than an error -- a
height of 1 m is above the sward, so almost nothing is removed -- which
is why the height is a separate option.

Nitrogen is supplied as date/amount pairs: **fert_dates** (mineral
nitrogen, BASGRA and GrasSim), **fert_org_dates** (organic nitrogen,
GrasSim) and **ndep_dates** (background deposition, BASGRA, interpolated
linearly between the given points).

### Parameters

**parameters** takes a two-column `name,value` CSV in the format of
GraMinR's `read_config()`. Without it, the set shipped for the chosen
model is used. Individual values are overridden on the command line with
**parameter_values**, and any parameter can be made to vary across the
region by naming a raster for it in **parameter_maps**, for instance
`parameter_maps=WHC=soil_whc,NI=nutrition_index`.

### Memory

The forcings are read once into memory-mapped per-day, per-pixel stores
and the run is then chunked over pixels, **chunk** at a time, so a
multi-year run over a million pixels stays within the memory of an
ordinary machine. Lower **chunk** on a memory-tight machine and raise it
for speed.

Progress is reported through `G_percent()`, which
[MetaMonitor](https://github.com/YannChemin/MetaMonitor) picks up.

### Units

The models do not share units, and the same name can mean different things
in different ones. BASGRA keeps the Fortran's g C/m², g N/m² and g DM/m²,
while ModVege, GrasProg and GrasSim work in kg DM/ha and kg N/ha -- so
`nmin` is g N/m² under `model=basgra` and kg N/ha under `model=grassim`.

The **-l** flag prints each variable with its unit, every output raster
carries it (`r.info`), and it is named in the STRDS description (`t.info`).
A variable with no unit printed is dimensionless: an index, a fraction or a
status.

The *inputs* are not asymmetric in the same way. **fert_dates**,
**fert_org_dates** and **ndep_dates** are in kg N/ha and kg N/ha/day for
every model, because that is how a dressing is quoted; for BASGRA they are
converted to g N/m² on the way in. So a 60 kg N/ha dressing is written
`2024-04-10/60` whichever model is run, while BASGRA then reports the
resulting `nmin` as 6 g N/m² and GrasSim as 60 kg N/ha.

## NOTES

### PaSim is not included

GraMinR's sixth model, PaSim, is deliberately absent.

### Deviations from GraMinR's R code

Two places where this port does not reproduce GraMinR's R exactly. Both
are deliberate and both are covered by the tests.

**LINGRA, photosynthesis on a cutting day.** GraMinR suspends
assimilation on every scheduled cutting day; PCSE's LINGRA, which GraMinR
was validated against, suspends it only when biomass is actually removed.
The two agree until a scheduled cut lands on a day when green leaf weight
is already at or below `cwlvg`: nothing is harvested, yet GraMinR still
loses that day's assimilation. On the Zegveld 1986 reference run this
happens on day of year 240 and costs about 11% of green leaf weight for
the rest of the season. The LINGRA parameter `HarvestGate` selects
between the two rules and defaults to `harvest`, PCSE's. Set
`HarvestGate=mowflag` to reproduce GraMinR's R output.

**ModVege, grazing.** The grazing branch of GraMinR's `modvege` cannot be
reached, so grazing is reimplemented here from the published model, as
`graze_count` animals of `graze_weight` each, ingesting at most
`maxAmountToIngest` and taking from each compartment in proportion to
what it offers above the cutting height.

One place where a quirk is preserved rather than corrected: BASGRA's
`surfacepool()` computes `poolinfil` but does not return it, so GraMinR's
water balance always adds zero there. That branch *is* reachable, so the
omission is kept, with a comment, so that results match.

### Installing over an older copy

GRASS resolves an addon from `GRASS_ADDON_BASE` (`~/.grass8/addons` by
default) before the source tree's own `dist` directory, so an older copy
installed there shadows a newer build and the module appears not to have
changed. `install_local.sh` in the source directory builds and then copies
the script, the `graminr_lib` package, the parameter sets and the
documentation into every GRASS installation on the machine, comparing each
installed file with the build afterwards.

### Validation

The ported models are compared against the reference outputs that
GraMinR ships, in `tests/`:

| Model | Reference | Agreement |
|---|---|---|
| LINGRA | PCSE, Zegveld 1986, 366 days | all 14 published variables to 6e-8 |
| BASGRA | BASGRA Fortran, Saerheim 2000, 254 days | 42 of 48 quantities to 1e-5, the rest at the single-precision floor |
| GrasSim | the original GrasSim workbook, 2019 | all 23 daily quantities within 0.42%, most within 0.01% |
| ModVege | none shipped | behavioural tests only |
| GrasProg | none shipped | behavioural tests only |

The comparison is against the reference output of each original
implementation -- PCSE, the BASGRA Fortran, the GrasSim workbook -- not
against GraMinR's R, which could not be run here.

Two discrepancies in GraMinR's own reference material were found while
doing this and are documented in the tests:

- the LINGRA reference parameter file carries `ANGSTA`/`ANGSTB` =
  0.22/0.47, while the PCSE run that produced its reference output used
  the PCSE and WOFOST defaults 0.18/0.55. The pair enters only the Penman
  net long-wave term, so it moves `E0`, `ES0` and through them `EVS`, and
  leaves the Penman-Monteith `ET0` untouched;
- the BASGRA Fortran computes the day length from the *previous* day of
  year. Its reference output's `DAYL` column equals the same formula at
  `doy - 1` on all 253 days after the first. This port follows GraMinR in
  using the current day; the BASGRA parameter `dayl_doy_offset` can be
  set to `-1` to reproduce the Fortran.

## EXAMPLES

### ModVege over a season, provisioning everything itself

```sh
t.graminr model=modvege start=2024-03-01 end=2024-10-31 \
    output=modvege_2024 cut_dates=135,175,215,255 cut_height=0.05
```

The grassland mask comes from ESA WorldCover and the climate from
ERA5-Land. The outputs are `modvege_2024_gvb`, `modvege_2024_hb` and so
on.

### LINGRA on prepared datasets, with a per-pixel soil property

```sh
t.graminr model=lingra start=2023-01-01 end=2023-12-31 \
    output=lingra_2023 climate=strds \
    tmin=era5_tmin tmax=era5_tmax rad_glob=era5_rad rain=era5_rain \
    vp=era5_vp wind=era5_wind \
    grassland=landcover grassland_classes=30 \
    parameter_maps=RDMSOL=soil_rooting_depth \
    cut_dates=135,165,200,240,280
```

### BASGRA with a nitrogen calendar and MODIS leaf area index

```sh
t.graminr -r model=basgra start=2024-01-01 end=2024-12-31 \
    output=basgra_2024 gap_fill=8 \
    cut_dates=2024-05-30,2024-08-04 \
    fert_dates=2024-04-24/14,2024-05-30/8 \
    ndep_dates=2024-01-01/0.0055,2024-12-31/0.0055 \
    variables=lai,dry_matter,yield_last,nmin
```

### Listing what a model can write

```sh
t.graminr -l model=grassim
```

### Aggregating a result to monthly means

```sh
t.rast.aggregate input=modvege_2024_gvb output=modvege_2024_gvb_monthly \
    basename=gvb_month granularity="1 months" method=average
```

## REFERENCES

- Jouven, M., Carrère, P., Baumont, R. (2006). *Model predicting dynamics
  of biomass, structure and digestibility of herbage in managed permanent
  pastures. 1. Model description.* Grass and Forage Science 61(2),
  112-124.
- Schapendonk, A.H.C.M., Stol, W., van Kraalingen, D.W.G., Bouman, B.A.M.
  (1998). *LINGRA, a sink/source model to simulate grassland
  productivity in Europe.* European Journal of Agronomy 9(2-3), 87-100.
- Höglind, M., Van Oijen, M., Cameron, D., Persson, T. (2016).
  *Process-based simulation of growth and overwintering of grassland
  using the BASGRA model.* Ecological Modelling 335, 1-15.
- Hargreaves, G.H., Samani, Z.A. (1985). *Reference crop
  evapotranspiration from temperature.* Applied Engineering in
  Agriculture 1(2), 96-99.
- Allen, R.G., Pereira, L.S., Raes, D., Smith, M. (1998). *Crop
  evapotranspiration: guidelines for computing crop water requirements.*
  FAO Irrigation and Drainage Paper 56.

## SEE ALSO

*[g.region](g.region.md),
[r.in.landcover](r.in.landcover.md),
[r.in.modis](r.in.modis.md),
[t.create](t.create.md),
[t.in.ecmwf](t.in.ecmwf.md),
[t.in.era5](t.in.era5.md),
[t.rast.aggregate](t.rast.aggregate.md),
[t.rast.list](t.rast.list.md),
[t.register](t.register.md),
[t.support](t.support.md)*

## AUTHORS

Yann Chemin

Ported from the [GraMinR](https://github.com/YannChemin/graminr) R
package.

