# r.hydro.hbv.basins

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.hydro.hbv.basins`
> **Language**: make, python. Entry point: `r.hydro.hbv.basins.py`.
> **Status**: local source; not necessarily published online.

Delineates lumped sub-basins from a DEM and outlet points, and writes area/forest-field-fraction/station-elevation-difference physiography (plus, optionally, HBV parameter bounds) directly into the basins vector's attribute table for r.hydro.hbv.

## Interface (from parser directives / C definitions)

Flags:

- `-a` Auto-delineate a basin for every stream link (segment between confluences) instead of at given outlet points -- no outlet coordinates needed at all. Real motivation (2026-08-23): literature/physical-gauge outlet coordinates for named stations are often imprecisely co-registered with a DEM's own derived stream network (see PLAN.md-style investigation in the calling project), and getting a complete basin decomposition for a full hydrological simulation shouldn't have to wait on that. Uses r.stream.basins' own automatic (no-points) mode: every unique stream-network link above threshold= becomes its own basin, each with basin_id "basin_N". outlets/id_column/snap_radius are ignored when this flag is set.

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| elevation |  |  |  |  | Input DEM; the current region (g.region) must already match it |
| outlets |  | no |  |  | Vector points map, one point per basin outlet/station. Not required with the -a/auto flag, which delineates a basin for every stream link automatically instead of at given points. |
| id_column |  | no |  | id | Attribute column in outlets holding the basin identifier (copied into basins_vector's basin_id column). Ignored with -a/auto (each auto-delineated basin's id is "basin_N (N its raster category)" instead). |
| threshold | integer | yes |  | 1000 | Minimum flow accumulation (cells) for r.watershed basin delineation |
| snap_radius | integer | yes |  | 3 | Maximum distance (cells) to snap outlet points onto the derived stream network |
| basins |  |  |  |  | Name for output delineated basins raster map |
| basins_vector |  |  |  |  | Name for output delineated basins vector map; its attribute table is r.hydro.hbv's parameters input |
| landcover |  | no |  |  | Land-cover raster used to derive forest/field fraction per basin; omit to use uniform ffo/ffi instead |
| forest_cats | integer | no | yes |  | Land-cover category values considered "forest" (required if landcover is given) |
| ffo | double |  |  | 0.0 | Uniform forest fraction applied to every basin when landcover is not given |
| ffi | double |  |  | 1.0 | Uniform field fraction applied to every basin when landcover is not given |
| precip_station_elevation | double | no |  |  | Elevation of the precipitation station/grid reference point (elevation map units); omit to skip the correction term (dep=0) |
| temp_station_elevation | double | no |  |  | Elevation of the temperature station/grid reference point; omit to skip the correction term (det=0) |
| et_station_elevation | double | no |  |  | Elevation of the evapotranspiration station/grid reference point; omit to skip the correction term (dee=0) |
| parameters_template |  | no |  |  | CSV of HBV parameter sampling bounds (16 rows: fc,beta,lp,alpha,kf,ks,perc,cflux low/high), either 1 column (broadcast to every basin) or one column per delineated basin; written into basins_vector's fc_lo/fc_hi/... columns |
| hru_bands | integer | yes |  | 1 | Number of elevation-band HRUs per basin (1 = today's lumped, one-unit-per-basin behavior) |
| watershed_module | string | yes |  | r.watershed | Module used internally to derive drainage direction/accumulation/streams from elevation; r.watershed.opencl is a GPU/OpenCL alternative for basin-scale DEMs where r.watershed's single-threaded flow accumulation is impractically slow |
| device | string | no |  | auto | Compute backend passed through to r.watershed.opencl (ignored when watershed_module=r.watershed) |
| drainage_input |  | no |  |  | Pre-computed drainage-direction raster (e.g. saved from a prior run); if given together with accumulation_input, skips the internal watershed_module call entirely instead of recomputing it. Real motivation (2026-08-23): watershed_module's depression-filling/accumulation stages are threshold-independent but expensive at whole-basin scale (~76 minutes on real GPU hardware for a 270M-cell DEM) -- re-running the full module just to try a different threshold=/snap_radius= for outlet snapping wastes that entire computation every time. |
| accumulation_input |  | no |  |  | Pre-computed flow-accumulation raster, paired with drainage_input (see its description). The stream network used for snapping is re-derived from this at the threshold= given now, cheaply (one r.mapcalc pass), so re-running with a different threshold to fix a bad outlet snap no longer requires re-running watershed_module. |

## Source map

- `r.hydro.hbv.basins.py`: `tmpname@184`, `cleanup@190`, `get_outlet_ids@202`, `delineate_basins@221`, `_univar_zonal_rows@312`, `zonal_area_km2@332`, `zonal_mean_elevation@345`, `zonal_minmax_elevation@352`, `build_hru_raster@359`, `zonal_forest_fraction@384`, `elevation_diff@405`, `read_bound_template@411`, `write_basins_attributes@440`, `_table_name@485`, `main@494`

## Documentation found in the project

<!-- source: r.hydro.hbv.basins.html -->

## DESCRIPTION

*r.hydro.hbv.basins* replaces the pysheds-based external Python preprocessing used to prepare lumped-basin inputs for [r.hydro.hbv](r.hydro.hbv.html) (originally written for the Plumergat DICRIM flood-risk study) with GRASS-native raster analysis:

1.  With the **-a** flag, **outlets**/**id_column**/**snap_radius** are not needed at all: every unique stream link above **threshold** becomes its own basin automatically (*r.stream.basins*' own no-points mode), each with basin id `basin_<raster category>`. Sidesteps outlet-coordinate/DEM-registration mismatches entirely -- useful to get a full hydrological simulation running independently of whether precise official station coordinates are available yet.
2.  Otherwise, sub-basins are delineated from a DEM and a set of outlet points using **watershed_module** (drainage direction and stream network -- [r.watershed](r.watershed.html) by default, or the GPU/OpenCL *r.watershed.opencl* addon, selectable via **device**, for basin-scale DEMs where *r.watershed*'s single-threaded flow accumulation is impractically slow), [r.stream.snap](r.stream.snap.html) (snapping outlets onto the modelled stream network) and [r.stream.basins](r.stream.basins.html) (tracing each outlet's contributing area). All outlets are delineated in one pass; the resulting raster's categories are the outlet points' own vector categories. **drainage_input**/**accumulation_input** let a prior run's drainage-direction/flow-accumulation rasters be reused instead of recomputing them via **watershed_module** -- both stages are independent of **threshold** (only the derived stream network used for snapping depends on it, re-derived cheaply from **accumulation_input** each time), so re-tuning **threshold**/ **snap_radius** to fix a bad outlet snap, or adding more outlets, does not need to repeat an expensive basin-scale watershed computation (confirmed real-world case: reduced a ~76-minute real-GPU whole-basin recomputation to ~2 seconds). Give both or neither; if given, **watershed_module**/**device** are ignored.
3.  With **hru_bands** \> 1 (default 1 = no splitting), each basin is further split into that many equal-interval elevation bands (from its own min/max elevation), each band becoming its own HRU with category `basin_category * 100 + band_index`.
4.  The basins (or HRU) raster is vectorized with [r.to.vect](r.to.vect.html) `-v` (vector category = raster category, not discovery order -- important, since the zonal stats below are keyed by raster category).
5.  Per-basin (or per-HRU) physiography is derived by zonal statistics: **area** via [r.stats](r.stats.html) `-a`, mean elevation via [r.univar](r.univar.html) `zones=`, forest/field fraction via a basins x land-cover cross-tabulation (*r.stats* with two inputs), and elevation-difference correction terms (`dep`/`det`/`dee`, in units of 100 m) as `(station_elevation - mean_elevation) / 100` for each of the precipitation/temperature/evapotranspiration reference stations, when their elevations are supplied. These, plus (optionally) HBV parameter sampling bounds from **parameters_template**, are written directly into **basins_vector**'s attribute table via *v.db.addcolumn*/*db.execute* -- no CSV files are produced.

The current region (set beforehand with *g.region*) must already match the **elevation** raster's extent and resolution -- this module does not change the region itself.

## OUTPUTS

**basins_vector**'s attribute table gains, per row (one row per basin, or per HRU when **hru_bands** \> 1):

- **basin_id**: from the **outlets** attribute column **id_column** -- the *parent* basin's identifier, repeated across an HRU group.
- **band_index** (only when **hru_bands** \> 1): 1-based elevation band number within its parent basin.
- **area_km2**, **ffo**, **ffi**, **dep**, **det**, **dee**: the physiography *r.hydro.hbv* expects (rows 16-21 of its `parameters` input), computed within that basin/HRU only.
- **fc_lo**/**fc_hi**/.../**cflux_lo**/**cflux_hi** (only when **parameters_template** is given): the 8 HBV parameters' sampling bounds (rows 0-15) -- these aren't derivable from a DEM, so **parameters_template** must be supplied externally, either as 1 column (broadcast to every basin, and to every HRU within a basin) or one column per delineated basin.

**basins** is the delineated basins (or HRU) raster, for inspection or as input to [r.hydro.hbv.forcing](r.hydro.hbv.forcing.html)'s zonal climate reduction.

Any outlet that fails to produce a delineated basin (too close to another outlet, off the DEM, or below the accumulation **threshold**) is dropped with a warning, rather than aborting the whole run.

## EXAMPLE

Lumped (one row per basin):

<div class="code">

    g.region raster=dem_1m
    r.hydro.hbv.basins elevation=dem_1m outlets=shyreg_outlets id_column=ID \
      threshold=1000 landcover=landcover forest_cats=1,2,3 \
      precip_station_elevation=45 temp_station_elevation=45 \
      et_station_elevation=45 \
      parameters_template=hbv_param_bounds_16row.csv \
      basins=plumergat_basins basins_vector=plumergat_basins_v

    r.hydro.hbv dataset=custom basins_vector=plumergat_basins_v \
      precipitation=precip.csv temperature=temp.csv \
      evapotranspiration=evap.csv eta_observed=etobs.csv \
      discharge_observed=dischargeobs.csv ... output=out/

</div>

Semi-distributed (3 elevation-band HRUs per basin):

<div class="code">

    r.hydro.hbv.basins elevation=dem_1m outlets=shyreg_outlets id_column=ID \
      threshold=1000 hru_bands=3 \
      parameters_template=hbv_param_bounds_16row.csv \
      basins=plumergat_basins basins_vector=plumergat_basins_v

</div>

Basin-scale DEM (hundreds of millions of cells), using the GPU/OpenCL *r.watershed.opencl* backend instead of the default single-threaded *r.watershed*:

<div class="code">

    r.hydro.hbv.basins elevation=dem_basin outlets=gauge_outlets id_column=station_id \
      threshold=200000 watershed_module=r.watershed.opencl device=auto \
      basins=basin_scale_basins basins_vector=basin_scale_basins_v

</div>

Re-tuning **threshold**/**snap_radius** on a basin-scale DEM without repeating the expensive watershed computation -- first save the drainage/accumulation rasters with persistent names:

<div class="code">

    r.watershed.opencl elevation=dem_basin threshold=5000 \
      drainage=dem_basin_drainage accumulation=dem_basin_accumulation \
      device=gpu

</div>

then delineate (and re-delineate, as many times as needed, in seconds rather than the original run's wall-clock time) by reference to those saved rasters instead of **elevation**/**watershed_module**/**device**:

<div class="code">

    r.hydro.hbv.basins elevation=dem_basin outlets=gauge_outlets id_column=station_id \
      threshold=200000 snap_radius=200 \
      drainage_input=dem_basin_drainage accumulation_input=dem_basin_accumulation \
      basins=basin_scale_basins basins_vector=basin_scale_basins_v

</div>

## SEE ALSO

*[r.hydro.hbv](r.hydro.hbv.html), [r.hydro.hbv.forcing](r.hydro.hbv.forcing.html), [r.watershed](r.watershed.html), *r.watershed.opencl*, [r.stream.snap](r.stream.snap.html), [r.stream.basins](r.stream.basins.html), [r.univar](r.univar.html), [r.stats](r.stats.html), [r.to.vect](r.to.vect.html)*

## AUTHOR

Yann Chemin

<!-- source: r.hydro.hbv.basins.md -->

# r.hydro.hbv.basins

## NAME

**r.hydro.hbv.basins** - Delineates lumped sub-basins (or, optionally,
elevation-band HRUs within each basin) from a DEM and outlet points,
and writes the area/forest-field-fraction/station-elevation-difference
physiography (plus, optionally, HBV parameter bounds) that
*[r.hydro.hbv](r.hydro.hbv.md)* expects, directly into the delineated
basins vector's attribute table.

## SYNOPSIS

**r.hydro.hbv.basins**\
**r.hydro.hbv.basins --help**\
**r.hydro.hbv.basins** **elevation**=*name* **outlets**=*name*
[**id_column**=*name*] **threshold**=*integer* [**snap_radius**=*integer*]
**basins**=*name* **basins_vector**=*name* [**landcover**=*name*]
[**forest_cats**=*integer*[,*integer*,...]] [**ffo**=*float*]
[**ffi**=*float*] [**precip_station_elevation**=*float*]
[**temp_station_elevation**=*float*] [**et_station_elevation**=*float*]
[**parameters_template**=*name*] [**hru_bands**=*integer*]
[**watershed_module**=*string*] [**device**=*string*]
[**drainage_input**=*name*] [**accumulation_input**=*name*] [**-a**]

## DESCRIPTION

*r.hydro.hbv.basins* replaces the pysheds-based external Python
preprocessing used to prepare lumped-basin inputs for
*r.hydro.hbv* (originally written for the Plumergat DICRIM flood-risk
study) with GRASS-native raster analysis:

0. With the **-a** flag, **outlets**/**id_column**/**snap_radius** are
   not needed at all: every unique stream link (segment between
   confluences) above **threshold** becomes its own basin automatically
   (`r.stream.basins`' own no-points mode), each with basin id
   `basin_<raster category>`. Real motivation (2026-08-23):
   literature/gauge outlet coordinates for named stations are often
   imprecisely co-registered with a DEM's own derived stream network
   (confirmed directly: a real gauge coordinate can sit on a cell
   carrying almost no accumulated flow while the true channel is only a
   few km away but not the *nearest* qualifying cell -- `r.stream.snap`
   matches nearest, not highest-flow), which can make single-outlet
   point-snapping give physically inconsistent results (a downstream
   station snapping to a smaller catchment than the station upstream of
   it). Auto mode sidesteps outlet coordinates entirely, giving a
   complete, internally consistent basin decomposition of the whole
   modelled domain -- useful to get a full hydrological simulation
   running (e.g. via `r.hydro.hbv`) independently of whether precise
   official station coordinates are available yet; per-station
   calibration against real gauge records can be layered on afterward
   as a separate step.
1. Otherwise, sub-basins are delineated from a DEM and a set of outlet
   points using **watershed_module** (drainage direction and stream
   network --
   *[r.watershed](r.watershed.md)* by default, or the GPU/OpenCL
   *r.watershed.opencl* addon, selectable via **device**, for basin-scale
   DEMs where *r.watershed*'s single-threaded flow accumulation is
   impractically slow), *[r.stream.snap](r.stream.snap.md)* (snapping
   outlets onto the modelled stream network) and
   *[r.stream.basins](r.stream.basins.md)* (tracing each outlet's
   contributing area). All outlets are delineated in one pass; the
   resulting raster's categories are the outlet points' own vector
   categories. **drainage_input**/**accumulation_input** let a prior
   run's drainage-direction/flow-accumulation rasters be reused instead
   of recomputing them via **watershed_module** -- both stages are
   independent of **threshold** (only the derived stream network used
   for snapping depends on it, re-derived cheaply from
   **accumulation_input** each time), so re-tuning **threshold**/
   **snap_radius** to fix a bad outlet snap, or adding more outlets,
   does not need to repeat an expensive basin-scale watershed
   computation (confirmed real-world case: reduced a ~76-minute
   real-GPU whole-basin recomputation to ~2 seconds). Give both or
   neither; if given, **watershed_module**/**device** are ignored.
2. With **hru_bands** > 1 (default 1 = no splitting), each basin is
   further split into that many equal-interval elevation bands (from
   its own min/max elevation), each band becoming its own HRU with
   category `basin_category * 100 + band_index`.
3. The basins (or HRU) raster is vectorized with *[r.to.vect](r.to.vect.md)*
   `-v` (vector category = raster category, not discovery order --
   important, since the zonal stats below are keyed by raster
   category).
4. Per-basin (or per-HRU) physiography is derived by zonal statistics:
   **area** via *[r.stats](r.stats.md)* `-a`, mean elevation via
   *[r.univar](r.univar.md)* `zones=`, forest/field fraction via a
   basins x land-cover cross-tabulation (*r.stats* with two inputs), and
   elevation-difference correction terms (`dep`/`det`/`dee`, in units of
   100 m) as `(station_elevation - mean_elevation) / 100` for each of
   the precipitation/temperature/evapotranspiration reference stations,
   when their elevations are supplied. These, plus (optionally) HBV
   parameter sampling bounds from **parameters_template**, are written
   directly into **basins_vector**'s attribute table via
   *v.db.addcolumn*/*db.execute* -- no CSV files are produced.

The current region (set beforehand with *g.region*) must already match
the **elevation** raster's extent and resolution -- this module does
not change the region itself.

## OUTPUTS

**basins_vector**'s attribute table gains, per row (one row per basin,
or per HRU when **hru_bands** > 1):

- **basin_id**: from the **outlets** attribute column **id_column** --
  the *parent* basin's identifier, repeated across an HRU group.
- **band_index** (only when **hru_bands** > 1): 1-based elevation band
  number within its parent basin.
- **area_km2**, **ffo**, **ffi**, **dep**, **det**, **dee**: the
  physiography *r.hydro.hbv* expects (rows 16-21 of its `parameters`
  input), computed within that basin/HRU only.
- **fc_lo**/**fc_hi**/.../**cflux_lo**/**cflux_hi** (only when
  **parameters_template** is given): the 8 HBV parameters' sampling
  bounds (rows 0-15) -- these aren't derivable from a DEM, so
  **parameters_template** must be supplied externally, either as 1
  column (broadcast to every basin, and to every HRU within a basin) or
  one column per delineated basin.

**basins** is the delineated basins (or HRU) raster, for inspection or
as input to *[r.hydro.hbv.forcing](r.hydro.hbv.forcing.md)*'s zonal
climate reduction.

Any outlet that fails to produce a delineated basin (too close to
another outlet, off the DEM, or below the accumulation **threshold**) is
dropped with a warning, rather than aborting the whole run.

## EXAMPLE

Auto-delineate every basin in the domain, no outlet coordinates needed:

```sh
g.region raster=dem_basin
r.hydro.hbv.basins -a elevation=dem_basin threshold=200000 \
  basins=all_basins basins_vector=all_basins_v \
  ffo=0.0 ffi=1.0 watershed_module=r.watershed.opencl device=gpu
```

Lumped (one row per basin):

```sh
g.region raster=dem_1m
r.hydro.hbv.basins elevation=dem_1m outlets=shyreg_outlets id_column=ID \
  threshold=1000 landcover=landcover forest_cats=1,2,3 \
  precip_station_elevation=45 temp_station_elevation=45 \
  et_station_elevation=45 \
  parameters_template=hbv_param_bounds_16row.csv \
  basins=plumergat_basins basins_vector=plumergat_basins_v

r.hydro.hbv dataset=custom basins_vector=plumergat_basins_v \
  precipitation=precip.csv temperature=temp.csv \
  evapotranspiration=evap.csv eta_observed=etobs.csv \
  discharge_observed=dischargeobs.csv ... output=out/
```

Semi-distributed (3 elevation-band HRUs per basin):

```sh
r.hydro.hbv.basins elevation=dem_1m outlets=shyreg_outlets id_column=ID \
  threshold=1000 hru_bands=3 \
  parameters_template=hbv_param_bounds_16row.csv \
  basins=plumergat_basins basins_vector=plumergat_basins_v
```

Basin-scale DEM (hundreds of millions of cells), using the GPU/OpenCL
*r.watershed.opencl* backend instead of the default single-threaded
*r.watershed*:

```sh
r.hydro.hbv.basins elevation=dem_basin outlets=gauge_outlets id_column=station_id \
  threshold=200000 watershed_module=r.watershed.opencl device=auto \
  basins=basin_scale_basins basins_vector=basin_scale_basins_v
```

Re-tuning **threshold**/**snap_radius** on a basin-scale DEM without
repeating the expensive watershed computation -- first save the
drainage/accumulation rasters with persistent names:

```sh
r.watershed.opencl elevation=dem_basin threshold=5000 \
  drainage=dem_basin_drainage accumulation=dem_basin_accumulation \
  device=gpu
```

then delineate (and re-delineate, as many times as needed, in seconds
rather than the original run's wall-clock time) by reference to those
saved rasters instead of **elevation**/**watershed_module**/**device**:

```sh
r.hydro.hbv.basins elevation=dem_basin outlets=gauge_outlets id_column=station_id \
  threshold=200000 snap_radius=200 \
  drainage_input=dem_basin_drainage accumulation_input=dem_basin_accumulation \
  basins=basin_scale_basins basins_vector=basin_scale_basins_v
```

## SEE ALSO

*[r.hydro.hbv](r.hydro.hbv.md)*,
*[r.hydro.hbv.forcing](r.hydro.hbv.forcing.md)*,
*[r.watershed](r.watershed.md)*, *r.watershed.opencl*,
*[r.stream.snap](r.stream.snap.md)*,
*[r.stream.basins](r.stream.basins.md)*, *[r.univar](r.univar.md)*,
*[r.stats](r.stats.md)*, *[r.to.vect](r.to.vect.md)*

## AUTHOR

Yann Chemin

