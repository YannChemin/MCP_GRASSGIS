# t.crop.ef

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/t.crop.ef`
> **Language**: make, python. Entry point: `t.crop.ef.py`.
> **Status**: local source; not necessarily published online.

Computes evaporative fraction (and optionally actual ET) per date from a land surface temperature STRDS, using an automatic hot/cold reference-pixel linear stretch (Senay 2007 / SSEBop-style).

## Interface (from parser directives / C definitions)

Flags:

- `-g` Fill null pixels spatio-temporally: per-pixel linear interpolation/edge-hold extrapolation across the time series first, then spatial spline interpolation (r.fillnulls) for any pixel with no valid value in the whole period

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| temperature |  |  |  |  | STRDS of land surface temperature [K] (e.g. Landsat lwir11) |
| albedo |  |  |  |  | STRDS of broadband albedo [0.0-1.0] |
| ndvi |  |  |  |  | STRDS of NDVI [-1.0,1.0], used only to null out non-vegetated/water pixels from the hot/cold search |
| elevation |  | no |  |  | DEM raster [m a.s.l.], used to elevation-normalize hot/cold pixel ranking only (not the EF formula itself, which uses the pixel's raw temperature) |
| etpot |  | no |  |  | Optional STRDS of potential evapotranspiration [mm/day] (e.g. ERA5 potential_evaporation); if given, actual ET = EF * ETpot is also produced |
| start | string | yes |  |  | Start date (YYYY-MM-DD) |
| end | string | yes |  |  | End date (YYYY-MM-DD) |
| output | string | yes |  |  | Prefix for output STRDS (<output>_evapfr, and <output>_eta if etpot given) |
| cold_albedo_max | double | no |  | 0.1 | Cold/wet reference pixel candidate threshold (albedo below this) |
| hot_albedo_min | double | no |  | 0.3 | Hot/dry reference pixel candidate threshold (albedo above this) |
| lapse_rate | double | no |  | 0.00649 | Environmental lapse rate [K/m], used only to elevation-normalize hot/cold pixel ranking when elevation= is given |
| reference_region |  | no |  |  | Saved region (g.region save=) to search for hot/cold reference pixels in, if wider/more heterogeneous than the output extent (e.g. a small homogeneous field may lack a genuine bare/dry pixel within its own boundary - standard SEBAL practice is to calibrate over a larger surrounding extent). EF is still computed and output only over the region active when this module is run. |

## Source map

- `t.crop.ef.py`: `strds_maps@99`, `nearest_map@120`, `find_hot_cold@129`, `apply_evapfr@188`, `temporal_fill@200`, `spatial_fill@232`, `register_strds@240`, `main@253`

## Documentation found in the project

<!-- source: t.crop.ef.html -->

## DESCRIPTION

*t.crop.ef* computes evaporative fraction (and, optionally, actual evapotranspiration) per date from a land surface temperature STRDS, using an automatic hot/cold reference-pixel linear stretch - the Senay (2007) / SSEBop-style method.

    t.crop.ef temperature=l8_lwir11 albedo=sc_albedo ndvi=sc_ndvi \
      elevation=dem etpot=uganda_era5_potential_evaporation \
      reference_region=wider_region -g \
      start=2025-01-01 end=2025-07-01 output=ef

### Method

For each date, a cold/wet reference pixel (lowest temperature among candidates with albedo below **cold_albedo_max**) and a hot/dry reference pixel (highest temperature among candidates with albedo above **hot_albedo_min**) are found automatically - no manual pixel selection, and no iteration:

    EF = (T_hot - T) / (T_hot - T_cold)      [clipped to 0.0-1.0]

If **elevation** is given, hot/cold candidates are *ranked* by elevation-normalized temperature (`T + lapse_rate * elevation`) so the search isn’t confounded by terrain-driven temperature differences - but the EF formula itself always uses each pixel’s raw (non-normalized) temperature.

If **etpot** is given, actual evapotranspiration is also produced:

    ETa = EF * ETpot

### Why this exists instead of using i.evapo.senay

*i.evapo.senay* implements the same underlying method, but has a confirmed structural bug: its per-pixel computation loop is nested *inside* its hot/cold search loop instead of running sequentially after it, which both corrupts the hot/cold reference values (they’re incomplete when first used) and causes the search loop’s own `row` variable to be clobbered, terminating it after a single iteration. This module is a clean-room reimplementation of just the well-established formula, not a port of that code.

### Small or homogeneous output extents: reference_region

A small, predominantly-vegetated field can genuinely lack a bare/dry “hot” reference pixel within its own boundary, so the hot/cold search fails more often than it would over a larger, more heterogeneous scene - this is a known practical limitation of single-scene thermal methods, not specific to this implementation. If this happens, save a wider, more heterogeneous region first (`g.region ... save=wider_region`) and pass it as **reference_region**: the hot/cold search then reads temperature/albedo/ndvi (and elevation, if given) over that wider extent, while EF is still computed and written only over the region active when *t.crop.ef* itself is run. This matches standard SEBAL/ SSEBop practice of calibrating over a larger processing extent than the final area of interest.

## NOTES

Only dates with matching acquisitions across **temperature**, **albedo**, and **ndvi** are processed. Water/very-low-NDVI pixels are excluded from the hot/cold reference *search* (not from the output - they can still receive an EF value if their temperature falls between the hot/cold bounds).

## SEE ALSO

*[t.crop.season](https://github.com/YannChemin/t.crop.season), [r.in.landsat](https://github.com/YannChemin/r.in.landsat), [t.in.era5](https://github.com/YannChemin/t.in.era5)*

## REFERENCES

- Senay, G.B. et al. (2007). *A coupled remote sensing and simplified surface energy balance approach to estimate actual evapotranspiration from irrigated fields.* Sensors, 7(6), 979-1000.

## AUTHOR

Yann Chemin

<!-- source: t.crop.ef.md -->

## DESCRIPTION

*t.crop.ef* computes evaporative fraction (and, optionally, actual
evapotranspiration) per date from a land surface temperature STRDS,
using an automatic hot/cold reference-pixel linear stretch - the
Senay (2007) / SSEBop-style method.

```
t.crop.ef temperature=l8_lwir11 albedo=sc_albedo ndvi=sc_ndvi \
  elevation=dem etpot=uganda_era5_potential_evaporation \
  reference_region=wider_region -g \
  start=2025-01-01 end=2025-07-01 output=ef
```

### Method

For each date, a cold/wet reference pixel (lowest temperature among
candidates with albedo below **cold_albedo_max**) and a hot/dry
reference pixel (highest temperature among candidates with albedo
above **hot_albedo_min**) are found automatically - no manual pixel
selection, and no iteration:

```
EF = (T_hot - T) / (T_hot - T_cold)      [clipped to 0.0-1.0]
```

If **elevation** is given, hot/cold candidates are *ranked* by
elevation-normalized temperature (`T + lapse_rate * elevation`) so the
search isn't confounded by terrain-driven temperature differences -
but the EF formula itself always uses each pixel's raw (non-normalized)
temperature.

If **etpot** is given, actual evapotranspiration is also produced:

```
ETa = EF * ETpot
```

### Why this exists instead of using i.evapo.senay

*i.evapo.senay* implements the same underlying method, but has a
confirmed structural bug: its per-pixel computation loop is nested
*inside* its hot/cold search loop instead of running sequentially
after it, which both corrupts the hot/cold reference values (they're
incomplete when first used) and causes the search loop's own `row`
variable to be clobbered, terminating it after a single iteration.
This module is a clean-room reimplementation of just the well-established
formula, not a port of that code.

### Small or homogeneous output extents: reference_region

A small, predominantly-vegetated field can genuinely lack a bare/dry
"hot" reference pixel within its own boundary, so the hot/cold search
fails more often than it would over a larger, more heterogeneous scene -
this is a known practical limitation of single-scene thermal methods,
not specific to this implementation. If this happens, save a wider,
more heterogeneous region first (`g.region ... save=wider_region`) and
pass it as **reference_region**: the hot/cold search then reads
temperature/albedo/ndvi (and elevation, if given) over that wider
extent, while EF is still computed and written only over the region
active when *t.crop.ef* itself is run. This matches standard SEBAL/
SSEBop practice of calibrating over a larger processing extent than the
final area of interest.

## NOTES

Only dates with matching acquisitions across **temperature**, **albedo**,
and **ndvi** are processed. Water/very-low-NDVI pixels are excluded from
the hot/cold reference *search* (not from the output - they can still
receive an EF value if their temperature falls between the hot/cold
bounds).

## SEE ALSO

*[t.crop.season](https://github.com/YannChemin/t.crop.season),
[r.in.landsat](https://github.com/YannChemin/r.in.landsat),
[t.in.era5](https://github.com/YannChemin/t.in.era5)*

## REFERENCES

- Senay, G.B. et al. (2007). *A coupled remote sensing and simplified
  surface energy balance approach to estimate actual evapotranspiration
  from irrigated fields.* Sensors, 7(6), 979-1000.

## AUTHOR

Yann Chemin

