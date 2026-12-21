# t.spei

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/t.spei`
> **Language**: make, python. Entry point: `t.spei.py`.
> **Status**: local source; not necessarily published online.

Computes an EDO/EFFIS-style monthly SPEI drought-monitoring STRDS from precipitation and min/max temperature (via t.in.era5 if not already present), using Hargreaves PET and a log-logistic fit.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Also produce a classified STRDS per scale (<output_prefix>_speiclass<scale>) using the 7-class McKee (1993) drought severity scheme

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| start | string | yes |  |  | Start date of the output monitoring period, YYYY-MM-DD |
| end | string | yes |  |  | End date of the output monitoring period, YYYY-MM-DD (inclusive) |
| fit_start | string | no |  | 1991-01-01 | Start of the climatological calibration period used to fit the log-logistic distribution (default: 1991-01-01, the current WMO 30-year normal start) |
| fit_end | string | no |  | 2020-12-31 | End of the climatological calibration period (default: 2020-12-31, the current WMO 30-year normal end) |
| scales | integer | no | yes | 1,3,6,12 | Accumulation scales in months (SPEI-1/3/6/12); SPEI-3 is the scale most commonly used as an EFFIS fire-risk/fuel-dryness input -- other EDO scales (2,9,24,48) can be added here |
| region |  | no |  |  | Named region to process into (g.region region=); default is the current computational region |
| precipitation |  | no |  |  | Existing precipitation STRDS (mm per day); if not given, imported via t.in.era5 |
| temperature_min |  | no |  |  | Existing daily minimum 2m temperature STRDS (deg C); if not given, imported via t.in.era5 |
| temperature_max |  | no |  |  | Existing daily maximum 2m temperature STRDS (deg C); if not given, imported via t.in.era5 |
| pet |  | no |  |  | Existing potential evapotranspiration STRDS (mm per day), e.g. ERA5-Land's own potential_evaporation. If given, used directly for the water balance instead of computing Hargreaves PET, and temperature_min=/temperature_max= are not needed. Not fetched automatically -- EDO's own methodology uses Hargreaves, not a reanalysis model's internal PET (see NOTES in t.spei.md); this is an override for callers who already have a PET series and want to skip Hargreaves. |
| output_prefix | string | yes |  | spei | STRDS name prefix; continuous output is <output_prefix>_spei<scale>, classified output (if -c) is <output_prefix>_speiclass<scale> |
| cache_dir |  | no |  |  | Directory to cache t.in.era5 downloads in (only used when precipitation=/temperature_min=/temperature_max= are not given); default a temporary directory |
| north,west,south,east | string | no |  |  | Bounding box in WGS84 degrees for t.in.era5 downloads (only used when the ERA5 inputs are not already given); default derived from the region |

## Source map

- `t.spei.py`: `cleanup@158`, `parse_date@170`, `complete_name@174`, `month_start@180`, `add_months@184`, `generate_monthly_periods@191`, `extend_back_months@206`, `strds_list_in_range@215`, `period_sum@228`, `period_mean@238`, `rolling_sum@248`, `get_latitude_radians@260`, `solar_declination@278`, `inverse_relative_distance@283`, `sunset_hour_angle@288`, `extraterrestrial_radiation_mm@295`, `hargreaves_et0@312`, `compute_water_balance_period@322`, `fit_loglogistic@342`, `spei_from_loglogistic@383`, `compute_spei@396`, `classify_spei@434`, `write_spei_strds@449`, `write_classified_strds@490`, `ensure_era5_inputs@533`, `ensure_precipitation_input@561`, `main@579`
- `tests/classify_test.py`: `test_classify_spei_boundaries@6`, `test_classify_spei_near_normal_and_wet_boundaries@12`, `test_classify_spei_nan_maps_to_sentinel@18`, `test_classify_spei_every_finite_value_gets_a_real_class@25`
- `tests/conftest.py`: `grass_session@30`, `ts@44`, `np@55`, `special@62`
- `tests/hargreaves_test.py`: `test_ra_positive_and_higher_near_equator_at_equinox@14`, `test_ra_symmetric_between_hemispheres_at_equinox@29`, `test_ra_favors_summer_hemisphere_at_solstice@42`, `test_hargreaves_et0_increases_with_temperature_and_range@52`, `test_hargreaves_et0_handles_zero_temperature_range@63`, `test_generate_monthly_periods_covers_full_range@71`
- `tests/rolling_sum_test.py`: `test_rolling_sum_scale_one_is_identity@6`, `test_rolling_sum_scale_three_sums_trailing_window@13`, `test_rolling_sum_propagates_none_through_window@23`
- `tests/spei_distribution_test.py`: `_build_periods@13`, `_synthetic_monsoon_water_balance@22`, `test_spei_distribution_sanity_on_synthetic_monsoon_series@39`, `test_spei_detects_injected_extreme_wet_spell@54`
- `tests/water_balance_test.py`: `test_hargreaves_et0_positive_and_plausible_at_jamuna_latitude@17`, `test_hargreaves_et0_plausible_across_the_year_at_jamuna_latitude@28`, `test_water_balance_via_hargreaves_temperature_fallback@41`, `test_water_balance_via_directly_supplied_pet@52`, `test_water_balance_rejects_when_neither_pet_nor_temperature_given@61`, `test_water_balance_rejects_when_only_tmin_given@66`, `test_water_balance_prefers_pet_over_temperature_when_both_given@74`

## Documentation found in the project

<!-- source: t.spei.html -->

## DESCRIPTION

*t.spei* computes monthly SPEI at one or more accumulation scales and registers each `<output_prefix>_spei<scale>` result as its own space-time raster dataset (STRDS), e.g. `spei_spei3`, `spei_spei12`, following the methodology used by JRC's European Drought Observatory (EDO) for the SPEI layers shown in the Copernicus **EFFIS** (European Forest Fire Information System) drought/fire-risk viewer:

- Precipitation and reference evapotranspiration are aggregated to **monthly** totals.
- Reference evapotranspiration (PET) is computed with the **Hargreaves-Samani** equation (FAO56 eq. 52) from monthly mean min/max 2m temperature and extraterrestrial radiation -- *not* taken from ERA5's own `potential_evaporation` field, so the water balance does not depend on ERA5's internal PET/land-surface parameterization and needs only temperature, the same minimal-input approach EDO uses for its gridded, reanalysis-driven SPEI.
- The water balance (precipitation minus PET) is accumulated over a rolling window of **scales=** months and fit, per calendar month, to a 3-parameter log-logistic distribution using the unbiased probability-weighted-moments (`ub-pwm`) estimator of Vicente-Serrano et al. (2010) -- the standard SPEI reference method (same fit used by the R `SPEI` package's `parglo()`, and by the [t.drought](t.drought.html) addon's generic SPEI implementation).
- The fit is calibrated against a fixed climatological reference period (**fit_start=**/**fit_end=**, default the current WMO 30-year normal, 1991-2020) independent of the output monitoring period (**start=**/**end=**), then applied to every output month to produce a standard-normal z-score.
- With **-c**, each z-score is additionally classified into the 7-class McKee (1993) drought severity scheme used across SPI/SPEI drought monitoring products including EDO/EFFIS (extremely dry ... extremely wet), with category labels and a diverging red-white-blue color table applied.

If **precipitation=**, **temperature_min=** and **temperature_max=** are not given, the required STRDS are imported automatically via [t.in.era5](t.in.era5.html) -- pulling exactly the date range needed (the requested period, extended back far enough to cover the largest accumulation scale, and the calibration/ reference period if it extends further back).

**SPEI-3** (3-month accumulation) is the scale most commonly used as a fuel-dryness/fire-risk input in EFFIS-style monitoring; other EDO scales (e.g. 2, 9, 24, 48 months) can be requested via **scales=**.

## OPTIONS

**temperature_min=**/**temperature_max=** are auto-imported via t.in.era5 if omitted, and are not needed at all if **pet=** is given.

**pet=** is an existing potential evapotranspiration STRDS (mm/day), e.g. an already-imported ERA5-Land `potential_evaporation` STRDS. If given, it is used directly for the water balance instead of computing Hargreaves PET, and **temperature_min=**/**temperature_max=** are ignored. Unlike precipitation/temperature, **pet=** is *never* auto-fetched -- EDO's own SPEI methodology uses Hargreaves, not a reanalysis model's internal PET (see NOTES below); it exists purely as an override for callers who already have a PET series and want to bypass Hargreaves. Not giving **pet=** and not being able to resolve both temperature STRDS is a fatal error -- there is no third fallback.

## CLASSIFICATION SCHEME (-c)

| Class | Label          | SPEI range   |
|-------|----------------|--------------|
| 1     | Extremely dry  | \<= -2.0     |
| 2     | Severely dry   | -2.0 to -1.5 |
| 3     | Moderately dry | -1.5 to -1.0 |
| 4     | Near normal    | -1.0 to 1.0  |
| 5     | Moderately wet | 1.0 to 1.5   |
| 6     | Severely wet   | 1.5 to 2.0   |
| 7     | Extremely wet  | \>= 2.0      |

## EXAMPLE

Monthly SPEI-1/3/6/12 over Portugal for the 2022-2023 fire seasons, calibrated against the 1991-2020 WMO normal, importing ERA5 data automatically, with classified output:

<div class="code">

    g.region n=42 s=37 w=-9.6 e=-6.2 res=0:06

    t.spei -c start=2022-01-01 end=2023-12-31 \
      fit_start=1991-01-01 fit_end=2020-12-31 \
      scales=1,3,6,12 \
      output_prefix=pt_effis cache_dir=$HOME/era5_cache

    t.rast.list input=pt_effis_speiclass3

</div>

Using precipitation/temperature STRDS already in the mapset:

<div class="code">

    t.spei start=2023-06-01 end=2023-09-30 scales=3 \
      precipitation=precip_daily temperature_min=tmin_daily temperature_max=tmax_daily \
      output_prefix=summer2023

</div>

## NOTES

- The Hargreaves PET / log-logistic-fit / monthly-aggregation / 30-year-normal-calibration combination reproduces the standard, widely documented SPEI methodology (Vicente-Serrano et al. 2010) with the minimal-input PET formulation EDO's technical documentation describes using for its gridded, reanalysis-driven SPEI product. The classification color table is the standard ColorBrewer RdBu-7 diverging ramp used broadly for SPI/SPEI mapping; it has not been cross-checked pixel-for-pixel against EDO's own portal styling, so treat exact hues as illustrative rather than a guaranteed visual match to the live EFFIS/EDO viewer.
- Unlike *t.drought*, the aggregation level is fixed to monthly (EDO's SPEI convention) rather than configurable, and only SPEI (not SPI) is computed -- this module trades t.drought's generality for a ready-to-use EDO/EFFIS-shaped default. Use *t.drought* directly if you need SPI, non-monthly aggregation, or ERA5's own PET field instead of Hargreaves.

## REQUIREMENTS

- GRASS GIS with the temporal framework (`t.create`, `t.register`, `t.rast.list`) and `r.latlong`
- `numpy`, `scipy`
- [t.in.era5](t.in.era5.html) installed, if **precipitation=**/**temperature_min=**/**temperature_max=** are not given (plus its own requirements: `cdsapi`, `xarray`, GDAL Python bindings, and a `~/.cdsapirc`)

## REFERENCES

- Vicente-Serrano, S.M., Begueria, S., Lopez-Moreno, J.I. (2010). *A Multiscalar Drought Index Sensitive to Global Warming: The Standardized Precipitation Evapotranspiration Index.* Journal of Climate, 23(7), 1696-1718.
- Allen, R.G., Pereira, L.S., Raes, D., Smith, M. (1998). *Crop evapotranspiration - Guidelines for computing crop water requirements.* FAO Irrigation and Drainage Paper 56.
- McKee, T.B., Doesken, N.J., Kleist, J. (1993). *The relationship of drought frequency and duration to time scales.* 8th Conference on Applied Climatology.

## SEE ALSO

*[r.latlong](r.latlong.html), [t.create](t.create.html), [t.drought](t.drought.html), [t.in.era5](t.in.era5.html), [t.register](t.register.html)*

## AUTHOR

Yann Chemin

<!-- source: t.spei.md -->

# t.spei

## NAME

**t.spei** - Computes an EDO/EFFIS-style monthly SPEI
(Standardized Precipitation-Evapotranspiration Index)
drought-monitoring dataset as a space-time raster dataset (STRDS).

## SYNOPSIS

**t.spei**\
**t.spei --help**\
**t.spei** [**-c**] **start**=*string* **end**=*string*
[**fit_start**=*string*] [**fit_end**=*string*]
[**scales**=*integer*[,*integer*,...]] [**region**=*name*]
[**precipitation**=*name*] [**temperature_min**=*name*]
[**temperature_max**=*name*] **output_prefix**=*string*
[**cache_dir**=*name*] [**area**=*north,west,south,east*]

### Flags

**-c**
&nbsp;&nbsp;&nbsp;&nbsp;Also produce a classified STRDS per scale
(`<output_prefix>_speiclass<scale>`) using the 7-class McKee (1993)
drought severity scheme.

## DESCRIPTION

*t.spei* computes monthly SPEI at one or more accumulation scales and
registers each `<output_prefix>_spei<scale>` result as its own STRDS
(e.g. `spei_spei3`, `spei_spei12`), following the methodology used by
JRC's European Drought Observatory (EDO) for the SPEI layers shown in
the Copernicus **EFFIS** (European Forest Fire Information System)
drought/fire-risk viewer:

- Precipitation and reference evapotranspiration are aggregated to
  **monthly** totals.
- Reference evapotranspiration (PET) is computed with the
  **Hargreaves-Samani** equation (FAO56 eq. 52) from monthly mean
  min/max 2m temperature and extraterrestrial radiation -- *not* taken
  from ERA5's own `potential_evaporation` field, so the water balance
  does not depend on ERA5's internal PET/land-surface parameterization
  and needs only temperature, the same minimal-input approach EDO uses
  for its gridded, reanalysis-driven SPEI.
- The water balance (precipitation minus PET) is accumulated over a
  rolling window of **scales=** months and fit, per calendar month, to
  a 3-parameter log-logistic distribution using the unbiased
  probability-weighted-moments (`ub-pwm`) estimator of Vicente-Serrano
  et al. (2010) -- the standard SPEI reference method (same fit used by
  the R `SPEI` package's `parglo()`, and by the
  *[t.drought](t.drought.md)* addon's generic SPEI implementation).
- The fit is calibrated against a fixed climatological reference period
  (**fit_start=**/**fit_end=**, default the current WMO 30-year normal,
  1991-2020) independent of the output monitoring period
  (**start=**/**end=**), then applied to every output month to produce
  a standard-normal z-score.
- With **-c**, each z-score is additionally classified into the 7-class
  McKee (1993) drought severity scheme used across SPI/SPEI drought
  monitoring products including EDO/EFFIS (extremely dry ... extremely
  wet), with category labels and a diverging red-white-blue color table
  applied.

If **precipitation=**, **temperature_min=** and **temperature_max=**
are not given, the required STRDS are imported automatically via
*[t.in.era5](t.in.era5.md)* -- pulling exactly the date range needed
(the requested period, extended back far enough to cover the largest
accumulation scale, and the calibration/reference period if it extends
further back).

**SPEI-3** (3-month accumulation) is the scale most commonly used as a
fuel-dryness/fire-risk input in EFFIS-style monitoring; other EDO
scales (e.g. 2, 9, 24, 48 months) can be requested via **scales=**.

## OPTIONS

### Parameters

**start**, **end**\
&nbsp;&nbsp;&nbsp;&nbsp;Output monitoring period, `YYYY-MM-DD`, inclusive

**fit_start**, **fit_end**\
&nbsp;&nbsp;&nbsp;&nbsp;Climatological calibration period used to fit the log-logistic
distribution (default `1991-01-01`/`2020-12-31`, the current WMO
30-year normal). Use as long a baseline as you have data for --
WMO/EDO practice wants >=30 years, and the log-logistic fit in
particular needs enough samples per calendar month to be stable (a
warning is printed below 8 samples).

**scales**\
&nbsp;&nbsp;&nbsp;&nbsp;Accumulation scales in months (default `1,3,6,12`)

**region**\
&nbsp;&nbsp;&nbsp;&nbsp;Named saved region to process into; default is the current
computational region

**precipitation**\
&nbsp;&nbsp;&nbsp;&nbsp;Existing precipitation STRDS (mm/day); auto-imported via t.in.era5
if omitted

**temperature_min**, **temperature_max**\
&nbsp;&nbsp;&nbsp;&nbsp;Existing daily min/max 2m temperature STRDS (deg C); auto-imported
via t.in.era5 if omitted, and not needed at all if **pet=** is given

**pet**\
&nbsp;&nbsp;&nbsp;&nbsp;Existing potential evapotranspiration STRDS (mm/day), e.g. an
already-imported ERA5-Land `potential_evaporation` STRDS. If given, used
directly for the water balance instead of computing Hargreaves PET, and
**temperature_min=**/**temperature_max=** are ignored. Unlike
precipitation/temperature, this is *never* auto-fetched -- EDO's own
SPEI methodology uses Hargreaves, not a reanalysis model's internal PET
(see NOTES); **pet=** exists purely as an override for callers who
already have a PET series and want to bypass Hargreaves. Not giving
**pet=** and not being able to resolve both temperature STRDS is a
fatal error -- there is no third fallback.

**output_prefix**\
&nbsp;&nbsp;&nbsp;&nbsp;STRDS name prefix (default: `spei`)

**cache_dir**\
&nbsp;&nbsp;&nbsp;&nbsp;Passed through to t.in.era5 if it needs to fetch data

**area**\
&nbsp;&nbsp;&nbsp;&nbsp;Passed through to t.in.era5 if it needs to fetch data; default
derived from the region

## CLASSIFICATION SCHEME (-c)

| Class | Label | SPEI range |
|---|---|---|
| 1 | Extremely dry | <= -2.0 |
| 2 | Severely dry | -2.0 to -1.5 |
| 3 | Moderately dry | -1.5 to -1.0 |
| 4 | Near normal | -1.0 to 1.0 |
| 5 | Moderately wet | 1.0 to 1.5 |
| 6 | Severely wet | 1.5 to 2.0 |
| 7 | Extremely wet | >= 2.0 |

## EXAMPLE

Monthly SPEI-1/3/6/12 over Portugal for the 2022-2023 fire seasons,
calibrated against the 1991-2020 WMO normal, importing ERA5 data
automatically, with classified output:

```sh
g.region n=42 s=37 w=-9.6 e=-6.2 res=0:06

t.spei -c start=2022-01-01 end=2023-12-31 \
  fit_start=1991-01-01 fit_end=2020-12-31 \
  scales=1,3,6,12 \
  output_prefix=pt_effis cache_dir=$HOME/era5_cache

t.rast.list input=pt_effis_speiclass3
```

Using precipitation/temperature STRDS already in the mapset:

```sh
t.spei start=2023-06-01 end=2023-09-30 scales=3 \
  precipitation=precip_daily temperature_min=tmin_daily temperature_max=tmax_daily \
  output_prefix=summer2023
```

## NOTES

- The Hargreaves PET / log-logistic-fit / monthly-aggregation /
  30-year-normal-calibration combination reproduces the standard,
  widely documented SPEI methodology (Vicente-Serrano et al. 2010) with
  the minimal-input PET formulation EDO's technical documentation
  describes using for its gridded, reanalysis-driven SPEI product. The
  classification color table is the standard ColorBrewer RdBu-7
  diverging ramp used broadly for SPI/SPEI mapping; it has not been
  cross-checked pixel-for-pixel against EDO's own portal styling, so
  treat exact hues as illustrative rather than a guaranteed visual
  match to the live EFFIS/EDO viewer.
- Unlike *t.drought*, the aggregation level is fixed to monthly (EDO's
  SPEI convention) rather than configurable, and only SPEI (not SPI) is
  computed -- this module trades t.drought's generality for a
  ready-to-use EDO/EFFIS-shaped default. Use *t.drought* directly if
  you need SPI, non-monthly aggregation, or ERA5's own PET field
  instead of Hargreaves.

## REQUIREMENTS

- GRASS GIS with the temporal framework (`t.create`, `t.register`,
  `t.rast.list`) and `r.latlong`
- `numpy`, `scipy`
- *[t.in.era5](t.in.era5.md)* installed, if **precipitation=**/
  **temperature_min=**/**temperature_max=** are not given (plus its own
  requirements: `cdsapi`, `xarray`, GDAL Python bindings, and a
  `~/.cdsapirc`)

## SEE ALSO

*[r.latlong](r.latlong.md)*, *[t.create](t.create.md)*,
*[t.drought](t.drought.md)*, *[t.in.era5](t.in.era5.md)*,
*[t.register](t.register.md)*

## REFERENCES

- Vicente-Serrano, S.M., Begueria, S., Lopez-Moreno, J.I. (2010). *A
  Multiscalar Drought Index Sensitive to Global Warming: The
  Standardized Precipitation Evapotranspiration Index.* Journal of
  Climate, 23(7), 1696-1718.
- Allen, R.G., Pereira, L.S., Raes, D., Smith, M. (1998). *Crop
  evapotranspiration - Guidelines for computing crop water
  requirements.* FAO Irrigation and Drainage Paper 56.
- McKee, T.B., Doesken, N.J., Kleist, J. (1993). *The relationship of
  drought frequency and duration to time scales.* 8th Conference on
  Applied Climatology.

## AUTHOR

Yann Chemin

