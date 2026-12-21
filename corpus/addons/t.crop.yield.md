# t.crop.yield

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/t.crop.yield`
> **Language**: make, python. Entry point: `t.crop.yield.py`.
> **Status**: local source; not necessarily published online.

Estimates crop yield at harvest, using climate-responsive light-use efficiency and Harvest Index derived from a crop trait table, given per-pixel planting/harvest dates from t.crop.season (-m multi-cycle mode).

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| ndvi |  |  |  |  | STRDS of NDVI [-1.0,1.0], used for fPAR (planting/harvest detection is no longer done here - see season_sos=/season_eos=) |
| season_sos |  |  |  |  | Per-pixel start-of-season (planting) day-offset raster from t.crop.season -m (e.g. <prefix>_last_sos), in "days since start=" - must have been computed with the SAME start= given here, and normally the same NDVI STRDS as ndvi= |
| season_eos |  |  |  |  | Per-pixel end-of-season (harvest) day-offset raster from t.crop.season -m (e.g. <prefix>_last_eos), same day-offset reference as season_sos=; NULL where the cycle has not been harvested within the period |
| season_still_growing |  | no |  |  | Optional raster flagging pixels whose detected cycle has no EOS yet (e.g. <prefix>_last_still_growing from t.crop.season -m); if omitted, inferred as season_sos present and season_eos NULL |
| evapfr |  |  |  |  | STRDS of evaporative fraction [0.0-1.0] (e.g. from t.crop.ef), the water-availability term |
| temperature |  |  |  |  | STRDS of air temperature [deg C] (e.g. ERA5 "temperature" from t.in.era5, already Kelvin->Celsius) |
| solar_radiation |  |  |  |  | STRDS of solar radiation [MJ/m2/day] (e.g. ERA5 "solar_radiation" from t.in.era5) |
| crop_table |  |  |  |  | CSV crop trait table (crop_name,lue_max,hi_max,t_min,t_opt,t_max,critical_window_start_frac,critical_window_end_frac,hi_stress_coefficient,dry_matter_fraction_ref,dmf_stress_coefficient) |
| crop_name | string | no |  |  | Crop name (must be a row in crop_table) to assume for the whole region. Required unless crop_type= is given. |
| crop_type |  | no |  |  | Optional categorical raster classifying which crop grows where; its r.category labels must match crop_name values in crop_table. Overrides crop_name where present. |
| start | string | yes |  |  | Start date (YYYY-MM-DD) |
| end | string | yes |  |  | End date (YYYY-MM-DD) |
| output | string | yes |  |  | Prefix for output raster maps |

## Source map

- `t.crop.yield.py`: `strds_maps@93`, `nearest_map@112`, `load_crop_traits@119`, `temperature_scalar@140`, `main@155`

## Documentation found in the project

<!-- source: t.crop.yield.html -->

## DESCRIPTION

*t.crop.yield* detects the most recent planting/harvest cycle per pixel from an NDVI STRDS, and estimates crop yield at harvest using climate-responsive light-use efficiency (LUE) and Harvest Index (HI) derived from a crop trait table - designed to work for any crop, anywhere in the world, given real local climate data.

    t.crop.yield ndvi=uganda_ndvi evapfr=ef_evapfr \
      temperature=uganda_era5_temperature solar_radiation=uganda_era5_solar_radiation \
      crop_table=crop_traits.csv crop_name=sugarcane \
      start=2023-01-01 end=2025-07-01 output=yield

### Two-tier design

1.  **Crop trait table** (`crop_table=`, CSV, one row per crop): the fixed, genetically/physiologically characteristic properties of a crop variety - `lue_max`, `hi_max`, and a temperature-response envelope (`t_min`, `t_opt`, `t_max`). These don’t vary by location; they characterize the crop itself, the same way DSSAT/APSIM crop parameter files work.
2.  **Realized LUE and HI**, computed internally per pixel from those traits combined with real local climate:
    - `LUE(pixel, date) = lue_max * T_scalar(T_actual; t_min,t_opt,t_max) * EF(pixel, date)`, where `T_scalar` is the standard MOD17/CASA parabolic temperature scalar for photosynthesis (peaks at 1.0 at `t_opt`, zero outside `[t_min, t_max]`).
    - `HI(pixel) = hi_max * (1 - hi_stress_coefficient * (1 - mean EF during the crop's critical window))`, since water stress during flowering/cane-elongation/grain-fill reduces Harvest Index more than stress during early vegetative growth. The critical window is `[critical_window_start_frac, critical_window_end_frac]` of that pixel’s own planting-to-harvest duration.

### Crop trait table columns

`crop_name,lue_max,hi_max,t_min,t_opt,t_max,critical_window_start_frac,critical_window_end_frac,hi_stress_coefficient,dry_matter_fraction_ref,dmf_stress_coefficient`

See `crop_traits_example.csv` for sugarcane and maize starting points - **these are illustrative defaults, not validated values**; calibrate against local trial data where possible, especially `lue_max` and `hi_max`, which dominate the final yield magnitude.

### Planting/harvest detection (v1 scope: single most recent cycle)

Per pixel: baseline (5th percentile) and peak (95th percentile) of the NDVI series define a seasonal amplitude; the last rising crossing of `baseline + sos_fraction*amplitude` is the planting date, and the next falling crossing after it (if any, within the period) is the harvest date. Multi-cycle detection (ratoons, rotation) is a documented future extension, not attempted here - a pixel with no observed rise, or an amplitude below `min_amplitude`, gets no yield estimate at all.

### Yield

    dry_yield  = cumulative_dry_biomass * HI / 1000            [t/ha, dry]
    fresh_yield = dry_yield / dry_matter_fraction(EF-adjusted)  [t/ha, fresh]

Daily biomass accumulates from planting to harvest (or to `end=` if still growing, in which case no yield is output yet):

    biomass [kg/ha/day] = fPAR(NDVI) * 0.48 * Rs[MJ/m2/day] * LUE * 10

`dry_matter_fraction` uses the same EF-based pre-harvest water-stress adjustment as the sugarcane pipeline this module generalizes (`dry_matter_fraction_ref + dmf_stress_coefficient*(1-mean EF in the final 30 days before harvest)`, clipped to `[dry_matter_fraction_ref, 0.9]`) - growers deliberately withhold water before harvest to concentrate sucrose/dry matter, measurably raising this fraction above the well-watered reference.

## OUTPUTS

- `<output>_planting_day`, `<output>_harvest_day` - day-of-window (days since the first NDVI date in the period); null where no cycle detected
- `<output>_still_growing` - 1 where a planting was detected but no harvest yet (categorical, no yield computed for these pixels)
- `<output>_yield_dry`, `<output>_yield_fresh` - t/ha; null where not yet harvested or no cycle detected
- `<output>_crop_id` - categorical, the crop assumed/detected per pixel (labels from `crop_type=`’s categories, or a single label if `crop_name=` was used for the whole region)

## NOTES

`crop_type=` (optional) is a categorical raster whose `r.category` labels must match `crop_name` values in `crop_table` - if given, it overrides `crop_name=` per pixel, letting different pixels be assigned different crops in the same run. If omitted, `crop_name=` is required and applies to the whole region.

## SEE ALSO

*[t.crop.ef](https://github.com/YannChemin/t.crop.ef), [t.crop.season](https://github.com/YannChemin/t.crop.season), [r.in.landsat](https://github.com/YannChemin/r.in.landsat), [t.in.era5](https://github.com/YannChemin/t.in.era5)*

## REFERENCES

- Running, S.W. et al. (2004). *A Continuous Satellite-Derived Measure of Global Terrestrial Primary Production.* BioScience, 54(6), 547-560. (MOD17 temperature scalar)
- Bastiaanssen, W.G.M., Ali, S. (2002). *A new crop yield forecasting model based on satellite measurements applied across the Indus Basin, Pakistan.* Agriculture, Ecosystems and Environment, 94(3), 321-340. (fPAR/LUE biomass formula, via i.biomass)

## AUTHOR

Yann Chemin

<!-- source: t.crop.yield.md -->

## DESCRIPTION

*t.crop.yield* detects the most recent planting/harvest cycle per
pixel from an NDVI STRDS, and estimates crop yield at harvest using
climate-responsive light-use efficiency (LUE) and Harvest Index (HI)
derived from a crop trait table - designed to work for any crop,
anywhere in the world, given real local climate data.

```
t.crop.yield ndvi=uganda_ndvi evapfr=ef_evapfr \
  temperature=uganda_era5_temperature solar_radiation=uganda_era5_solar_radiation \
  crop_table=crop_traits.csv crop_name=sugarcane \
  start=2023-01-01 end=2025-07-01 output=yield
```

### Two-tier design

1. **Crop trait table** (`crop_table=`, CSV, one row per crop): the
   fixed, genetically/physiologically characteristic properties of a
   crop variety - `lue_max`, `hi_max`, and a temperature-response
   envelope (`t_min`, `t_opt`, `t_max`). These don't vary by location;
   they characterize the crop itself, the same way DSSAT/APSIM crop
   parameter files work.
2. **Realized LUE and HI**, computed internally per pixel from those
   traits combined with real local climate:
   - `LUE(pixel, date) = lue_max * T_scalar(T_actual; t_min,t_opt,t_max) * EF(pixel, date)`,
     where `T_scalar` is the standard MOD17/CASA parabolic temperature
     scalar for photosynthesis (peaks at 1.0 at `t_opt`, zero outside
     `[t_min, t_max]`).
   - `HI(pixel) = hi_max * (1 - hi_stress_coefficient * (1 - mean EF during the crop's critical window))`,
     since water stress during flowering/cane-elongation/grain-fill
     reduces Harvest Index more than stress during early vegetative
     growth. The critical window is `[critical_window_start_frac,
     critical_window_end_frac]` of that pixel's own planting-to-harvest
     duration.

### Crop trait table columns

`crop_name,lue_max,hi_max,t_min,t_opt,t_max,critical_window_start_frac,critical_window_end_frac,hi_stress_coefficient,dry_matter_fraction_ref,dmf_stress_coefficient`

See `crop_traits_example.csv` for sugarcane and maize starting points -
**these are illustrative defaults, not validated values**; calibrate
against local trial data where possible, especially `lue_max` and
`hi_max`, which dominate the final yield magnitude.

### Planting/harvest detection (v1 scope: single most recent cycle)

Per pixel: baseline (5th percentile) and peak (95th percentile) of the
NDVI series define a seasonal amplitude; the last rising crossing of
`baseline + sos_fraction*amplitude` is the planting date, and the next
falling crossing after it (if any, within the period) is the harvest
date. Multi-cycle detection (ratoons, rotation) is a documented future
extension, not attempted here - a pixel with no observed rise, or an
amplitude below `min_amplitude`, gets no yield estimate at all.

### Yield

```
dry_yield  = cumulative_dry_biomass * HI / 1000            [t/ha, dry]
fresh_yield = dry_yield / dry_matter_fraction(EF-adjusted)  [t/ha, fresh]
```

Daily biomass accumulates from planting to harvest (or to `end=` if
still growing, in which case no yield is output yet):

```
biomass [kg/ha/day] = fPAR(NDVI) * 0.48 * Rs[MJ/m2/day] * LUE * 10
```

`dry_matter_fraction` uses the same EF-based pre-harvest water-stress
adjustment as the sugarcane pipeline this module generalizes
(`dry_matter_fraction_ref + dmf_stress_coefficient*(1-mean EF in the
final 30 days before harvest)`, clipped to `[dry_matter_fraction_ref,
0.9]`) - growers deliberately withhold water before harvest to
concentrate sucrose/dry matter, measurably raising this fraction above
the well-watered reference.

## OUTPUTS

- `<output>_planting_day`, `<output>_harvest_day` - day-of-window
  (days since the first NDVI date in the period); null where no cycle
  detected
- `<output>_still_growing` - 1 where a planting was detected but no
  harvest yet (categorical, no yield computed for these pixels)
- `<output>_yield_dry`, `<output>_yield_fresh` - t/ha; null where not
  yet harvested or no cycle detected
- `<output>_crop_id` - categorical, the crop assumed/detected per pixel
  (labels from `crop_type=`'s categories, or a single label if
  `crop_name=` was used for the whole region)

## NOTES

`crop_type=` (optional) is a categorical raster whose `r.category`
labels must match `crop_name` values in `crop_table` - if given, it
overrides `crop_name=` per pixel, letting different pixels be assigned
different crops in the same run. If omitted, `crop_name=` is required
and applies to the whole region.

## SEE ALSO

*[t.crop.ef](https://github.com/YannChemin/t.crop.ef),
[t.crop.season](https://github.com/YannChemin/t.crop.season),
[r.in.landsat](https://github.com/YannChemin/r.in.landsat),
[t.in.era5](https://github.com/YannChemin/t.in.era5)*

## REFERENCES

- Running, S.W. et al. (2004). *A Continuous Satellite-Derived Measure
  of Global Terrestrial Primary Production.* BioScience, 54(6), 547-560.
  (MOD17 temperature scalar)
- Bastiaanssen, W.G.M., Ali, S. (2002). *A new crop yield forecasting
  model based on satellite measurements applied across the Indus Basin,
  Pakistan.* Agriculture, Ecosystems and Environment, 94(3), 321-340.
  (fPAR/LUE biomass formula, via i.biomass)

## AUTHOR

Yann Chemin

