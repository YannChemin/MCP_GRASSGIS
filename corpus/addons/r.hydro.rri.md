# r.hydro.rri

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.hydro.rri`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

D8 flow direction, r.watershed/r.watershed.opencl 'drainage' 

## Interface (from parser directives / C definitions)

Flags:

- `-hs_output` With -r: name for an output space-time raster dataset (STRDS) 

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| watershed_threshold |  |  |  | 1 | r.watershed.opencl's own threshold= (minimum exterior basin  |
| riv_thresh |  |  |  | 100 | Minimum flow accumulation (cell count) for a cell to be  |
| width_param_c |  |  |  | 5.0 | River width power-law coefficient c: width = c * (drainage area km^2)^s |
| width_param_s |  |  |  | 0.35 | River width power-law exponent s |
| depth_param_c |  |  |  | 0.95 | River depth power-law coefficient c |
| depth_param_s |  |  |  | 0.2 | River depth power-law exponent s |
| height_param |  |  |  | 0.0 | Levee height above bank [m] for river cells above height_limit |
| height_limit_param |  |  |  | 20 | Minimum accumulation for height_param to apply |
| ns_river |  |  |  | 0.03 | River Manning's roughness coefficient |
| ns_slope |  |  |  | 0.4 | Hillslope Manning's roughness coefficient, one per landuse= class (or one value for all) |
| soildepth |  |  |  | 1.0 | Soil depth [m], one per landuse= class (or one value for all) |
| gammaa |  |  |  | 0.475 | Soil porosity [-], one per landuse= class (or one value for all) |
| ksv |  |  |  | 0.0 | Green-Ampt vertical saturated hydraulic conductivity [m/s] (0 disables), one per landuse= class (or one value for all) |
| faif |  |  |  | 0.316 | Green-Ampt wetting front suction head [m], one per landuse= class (or one value for all) |
| ka |  |  |  | 0.0 | Lateral subsurface (Darcy) conductivity [m/s] (0 disables; mutually exclusive with ksv), one per landuse= class (or one value for all) |
| gammam |  |  |  | 0.0 | Matrix-flow porosity [-], one per landuse= class (or one value for all) |
| landuse |  |  |  | 8.0 | Classified land-use/land-cover raster. The raster's CELL  |
| rain_strds |  |  |  | 0 | Precipitation space-time raster dataset, e.g. t.in.era5's  |
| rain_units |  |  |  | mm_per_day | Units of rain=/rain_strds='s raster cell values. Default  |
| lasth |  |  |  |  | Simulation length [hours]. Required together with -r to  |
| dt |  |  |  | 600 | Outer (slope) timestep [s] |
| dt_riv |  |  |  | 60 | Initial river RK45 sub-timestep [s] |
| hs_interval |  |  |  | 1 | Write an hs_output= snapshot every N outer timesteps (1 = every timestep) |
| hydrograph_table |  |  |  |  | With -r: name for an output DB table (time_s, discharge_cms)  |

## Source map

- `engine/include/rri/kernels.h`: `rri_k_hq_riv@104`, `rri_k_h2lev@199`
- `engine/src/main.c`: `joinpath@65`, `load_rain@95`, `main@170`
- `engine/src/rri_gw.c`: `rri_qg_calc@50`, `rri_gw_lose@173`
- `engine/src/rri_io.c`: `reader_open@32`, `reader_close@38`, `reader_getline@45`, `rtrim_ltrim@57`, `rri_hubeny_sub@176`, `next_nonblank_line@212`, `value_line@222`, `read_path@230`, `read_ints@240`, `read_doubles@253`, `rri_config_read@269`, `rri_config_free@444`
- `engine/src/rri_opencl.c`: `read_file@124`, `resolved_kernel_path@152`, `device_has_fp64@161`, `select_device@175`, `rri_cl_backend_init@209`, `release_riv_topology@267`, `release_slo_topology@279`, `rri_cl_backend_free@290`, `buf_ro@309`, `buf_state@319`, `pack_lmax8_double@330`, `pack_lmax8_int@336`, `unpack_lmax8_double@342`, `ensure_riv_topology@357`, `ensure_slo_topology@378`
- `engine/src/rri_riv.c`: `rri_qr_calc@59`
- `engine/src/rri_rivslo.c`: `hr_update_rect@45`, `rri_funcrs@60`
- `engine/src/rri_rk.c`: `rri_rk_coeffs_init@13`
- `engine/src/rri_setup.c`: `rri_riv_idx_setting@30`, `rri_slo_idx_setting@125`, `rri_riv_cellset_free@276`, `rri_slo_cellset_free@284`, `rri_riv_ij2idx@297`, `rri_riv_idx2ij@302`, `rri_slo_ij2idx@308`, `rri_slo_idx2ij@313`
- `engine/src/rri_slope.c`: `rri_qs_calc@47`
- `main.c`: `resolve_strds_steps@86`, `parse_per_landuse_option@194`, `drainage_to_rri_dir@301`, `output_sink_init@384`, `write_state_raster@391`, `output_sink_record_hydro@423`, `register_hs_strds@442`, `write_hydrograph_table@482`, `main@797`
- `rri_geo.c`: `rri_hubeny_sub@12`
- `rri_riv.c`: `rri_qr_calc@59`
- `rri_rivslo.c`: `hr_update_rect@45`, `rri_funcrs@60`
- `rri_rk.c`: `rri_rk_coeffs_init@13`
- `rri_setup.c`: `rri_riv_idx_setting@30`, `rri_slo_idx_setting@125`, `rri_riv_cellset_free@276`, `rri_slo_cellset_free@284`, `rri_riv_ij2idx@297`, `rri_riv_idx2ij@302`, `rri_slo_ij2idx@308`, `rri_slo_idx2ij@313`
- `rri_slope.c`: `rri_qs_calc@47`
- `tests/ascii_reference.py`: `write_grid@19`, `write_reference_project@26`
- `tests/conftest.py`: `session@9`
- `tests/lulc_test.py`: `_grass_config@22`, `native_binary@28`, `_setup_domain@52`, `test_wrong_value_count_fails_loudly@65`, `test_two_classes_change_routing_differently@86`
- `tests/native_io_test.py`: `_grass_config@24`, `native_binary@30`, `test_matches_ascii_path_known_good_numbers@57`, `test_rain_read_and_index_matches_raster_mean@104`, `test_rain_strds_resolves_and_indexes_every_timestep@158`
- `tests/output_test.py`: `_grass_config@29`, `native_binary@35`, `test_hydrograph_table_and_hs_strds_written@59`, `test_hydro_zero_matches_ascii_engine_cross_check@115`
- `tests/rain_units_test.py`: `_grass_config@17`, `native_binary@23`, `_final_rain_sum@47`, `test_mm_per_day_default_matches_equivalent_mm_per_hour_run@54`
- `tests/rk45_loop_test.py`: `_grass_config@32`, `native_binary@38`, `_parse_storage_line@62`, `test_rk45_loop_matches_ascii_engine_on_synthetic_domain@94`
- `tests/watershed_auto_test.py`: `_grass_config@15`, `native_binary@21`, `test_auto_derives_drainage_accumulation_and_cleans_up@45`, `test_explicit_drainage_accumulation_skip_auto_derivation@68`

## Documentation found in the project

<!-- source: r.hydro.rri.html -->

## DESCRIPTION

*r.hydro.rri* prepares model inputs for RRI (Rainfall-Runoff-Inundation), a fully-distributed rainfall-runoff/flood-inundation model, from GRASS rasters and space-time raster datasets (STRDS), and optionally runs the model and imports its outlet hydrograph back into GRASS.

RRI itself is not a GRASS module -- it is a separate C engine (`RRI.opencl`, at `$HOME/dev/RRI.opencl`, built from `RRI_1.4.2.7_Linux`) with its own text-file/ESRI-ASCII-grid input format (`RRI_Input.txt`/`topo/*.txt`/`rain/rain.dat`). *r.hydro.rri* is a GIS data-preparation bridge: it exports **elevation**, derives flow **direction**/**accumulation** (via *r.watershed*) when not supplied, and converts a precipitation (and optionally potential evapotranspiration) **STRDS** -- for example, `t.in.era5`'s `<prefix>_precipitation` -- into RRI's own per-timestep grid format. With the **-r** flag it also invokes the compiled `rri_cpu` binary and imports the resulting outlet hydrograph into a GRASS DB table.

### Satellite/reanalysis forcing

**rain_strds** is expected to come from a reanalysis or satellite-derived precipitation product already imported as a GRASS STRDS -- *t.in.era5*'s `precipitation` variable is the primary target (its daily mm/d output matches `rain_units=mm_per_day`, the default). Any other STRDS with the same interval-registered (start, end) structure works too, including one built from *r.in.sentinel*/*r.in.modis*/*r.in.landsat* derived products or registered manually with *t.register*. **pet_strds** follows the same pattern for potential evapotranspiration, e.g. *t.in.era5*'s `potential_evaporation` output, or a series of *i.evapo.pm*/*i.evapo.pt*/ *i.evapo.mh* outputs registered into a STRDS.

Every map in a forcing STRDS must be registered as an **interval** (an explicit start AND end time), not an instantaneous point -- RRI's rain/PET file format is a step function of elapsed time and needs both. A STRDS built by *t.in.era5* already satisfies this.

### RRI-side simplifications

- Single land-use class only (`num_of_landuse=1`) -- the **landuse** option, if given, is exported for RRI's own internal use, but this module's `ns_slope=`/`soildepth=`/etc. options apply the *same* scalar value to the whole domain rather than one value per class. See "Known gaps" below.
- River channel geometry (width/depth/height) is not exported; RRI's own internal power-law estimate from flow accumulation is used instead (`rivfile_switch=0` in the generated `RRI_Input.txt`).
- The model's own D8 flow-direction convention differs from *r.watershed*'s `drainage` output -- see NOTES.

## NOTES

### Flow direction convention

*r.watershed*'s `drainage` output numbers 8 directions counter-clockwise from 1=north-east (`r.watershed.md`); RRI's own `dir` grid instead uses an 8-bit D8 bitmask (east=1, doubling clockwise: E=1, SE=2, S=4, SW=8, W=16, NW=32, N=64, NE=128 -- documented in prose only in `RRI_Break.f90`'s comment block). *r.hydro.rri* reclasses one into the other. This mapping has been smoke-tested (see `tests/`) but not cross-validated against a real watershed with known flow paths -- treat it as a reasonable, documented judgment call, not a verified-against-ground-truth conversion.

A cell whose flow leaves the computational region gets a *negative* `drainage` value from *r.watershed*; such cells become RRI outlet cells (`dir=0`). *r.watershed*'s `accumulation` output separately uses a negative sign to flag a per-cell reliability caveat (not a direction) -- this module always exports `abs(accumulation)`, since RRI only ever compares accumulation's magnitude against **riv_thresh**.

### Outlet/hydrograph station

*r.hydro.rri* auto-places a single hydrograph station, named `outlet`, at the accumulation raster's maximum-magnitude cell. This is a reasonable default for a single-outlet watershed but is wrong for a domain with more than one drainage outlet (e.g. a delta) -- not handled by this module.

### Rain/PET file format

RRI's `rain.dat`/PET file is a sequence of timestep blocks: a header line `t nx ny` (`t` = elapsed seconds since the forcing series' own first map's start) followed by `ny` rows of `nx` whitespace-separated values in mm/h, preceded by a `t=0` all-zero block (used only as the lower bound of RRI's own internal time-interpolation search, never applied itself). Values are converted from `rain_units=`/`pet_units=` to mm/h before writing. The forcing grid's own georeference is written into `RRI_Input.txt`'s `xllcorner_rain`/etc. fields -- it does not need to align with **elevation**'s grid; RRI does its own nearest-cell lookup at runtime.

## KNOWN GAPS

- Single land-use class only; multi-class per-cell parameterization is not implemented.
- River width/depth/height override rasters, dam operation, flow diversion, and boundary-condition files (all separate RRI features) are not exposed by this module.
- **final_storage** (importing RRI's periodic per-cell output grids back as a GRASS raster) is not yet implemented -- RRI's `out/hs_*`/`out/hr_*` files are per-cell-index dumps in the model's own compressed indexing, not directly re-importable as a full grid; wiring this up needs a small reprojection step not built in this pass.
- Only the first hydrograph station's discharge column is imported into the output DB table, even if `location.txt` ever listed more than one (it currently never does -- see "Outlet/hydrograph station" above).

## EXAMPLES

Prepare RRI inputs from a DEM and an ERA5 precipitation STRDS, without running the model:

<div class="code">

    t.in.era5 variables=precipitation start=2026-01-01 end=2026-01-10 \
      output_prefix=era5
    r.hydro.rri elevation=dem rain_strds=era5_precipitation \
      project_dir=/data/rri_project lasth=240

</div>

Also run the model (OpenMP/CPU backend) and import the outlet hydrograph:

<div class="code">

    r.hydro.rri elevation=dem rain_strds=era5_precipitation \
      project_dir=/data/rri_project lasth=240 -r

</div>

With PET forcing and the GPU/OpenCL backend:

<div class="code">

    t.in.era5 variables=precipitation,potential_evaporation \
      start=2026-01-01 end=2026-01-10 output_prefix=era5
    r.hydro.rri elevation=dem rain_strds=era5_precipitation \
      pet_strds=era5_potential_evaporation \
      project_dir=/data/rri_project lasth=240 -r -g

</div>

## SEE ALSO

*[i.evapo.mh](i.evapo.mh.html), [i.evapo.pm](i.evapo.pm.html), [i.evapo.pt](i.evapo.pt.html), [r.hydro.hbv](r.hydro.hbv.html), [r.hydro.hbv.basins](r.hydro.hbv.basins.html), [r.hydro.hbv.forcing](r.hydro.hbv.forcing.html), [r.in.landsat](r.in.landsat.html), [r.in.modis](r.in.modis.html), [r.in.sentinel](r.in.sentinel.html), [r.watershed](r.watershed.html), [t.in.era5](t.in.era5.html), [t.rast.list](t.rast.list.html)*

RRI model: T. Sayama et al., "Rainfall-Runoff-Inundation (RRI) Model" (<https://github.com/YannChemin/RRI_1.4.2.7_Linux>). The C/OpenMP/OpenCL engine this module drives: `$HOME/dev/RRI.opencl` (this user's own port, see its README for physics/validation details).

## AUTHORS

Yann Chemin

<!-- source: r.hydro.rri.md -->

# r.hydro.rri

## DESCRIPTION

*r.hydro.rri* prepares model inputs for RRI (Rainfall-Runoff-Inundation),
a fully-distributed rainfall-runoff/flood-inundation model, from GRASS
rasters and space-time raster datasets (STRDS), and optionally runs the
model and imports its outlet hydrograph back into GRASS.

RRI itself is not a GRASS module -- it is a separate C engine
(`RRI.opencl`, at `$HOME/dev/RRI.opencl`, built from `RRI_1.4.2.7_Linux`)
with its own text-file/ESRI-ASCII-grid input format
(`RRI_Input.txt`/`topo/*.txt`/`rain/rain.dat`). *r.hydro.rri* is a GIS
data-preparation bridge: it exports **elevation**, derives flow
**direction**/**accumulation** (via *r.watershed*) when not supplied, and
converts a precipitation (and optionally potential evapotranspiration)
**STRDS** -- for example, `t.in.era5`'s `<prefix>_precipitation` -- into
RRI's own per-timestep grid format. With the **-r** flag it also invokes
the compiled `rri_cpu` binary and imports the resulting outlet hydrograph
into a GRASS DB table.

### Satellite/reanalysis forcing

`rain_strds=` is expected to come from a reanalysis or satellite-derived
precipitation product already imported as a GRASS STRDS -- `t.in.era5`'s
`precipitation` variable is the primary target (its daily mm/d output
matches `rain_units=mm_per_day`, the default). Any other STRDS with the
same interval-registered (start, end) structure works too, including one
built from *r.in.sentinel*/*r.in.modis*/*r.in.landsat* derived products or
registered manually with *t.register*. `pet_strds=` follows the same
pattern for potential evapotranspiration, e.g. `t.in.era5`'s
`potential_evaporation` output, or a series of *i.evapo.pm*/*i.evapo.pt*/
*i.evapo.mh* outputs registered into a STRDS.

Every map in a forcing STRDS must be registered as an **interval** (an
explicit start AND end time), not an instantaneous point -- RRI's rain/PET
file format is a step function of elapsed time and needs both. A STRDS
built by *t.in.era5* already satisfies this.

### RRI-side simplifications

* Single land-use class only (`num_of_landuse=1`) -- the `landuse=`
  option, if given, is exported for RRI's own internal use, but this
  module's `ns_slope=`/`soildepth=`/etc. options apply the *same* scalar
  value to the whole domain rather than one value per class. See "Known
  gaps" below.
* River channel geometry (width/depth/height) is not exported; RRI's own
  internal power-law estimate from flow accumulation is used instead
  (`rivfile_switch=0` in the generated `RRI_Input.txt`).
* The model's own D8 flow-direction convention differs from
  *r.watershed*'s `drainage` output -- see NOTES.

## NOTES

### Flow direction convention

*r.watershed*'s `drainage` output numbers 8 directions counter-clockwise
from 1=north-east (`r.watershed.md`); RRI's own `dir` grid instead uses an
8-bit D8 bitmask (east=1, doubling clockwise: E=1, SE=2, S=4, SW=8, W=16,
NW=32, N=64, NE=128 -- documented in prose only in `RRI_Break.f90`'s
comment block). *r.hydro.rri* reclasses one into the other. This mapping
has been smoke-tested (see `tests/`) but not cross-validated against a
real watershed with known flow paths -- treat it as a reasonable,
documented judgment call, not a verified-against-ground-truth conversion.

A cell whose flow leaves the computational region gets a *negative*
`drainage` value from *r.watershed*; such cells become RRI outlet cells
(`dir=0`). *r.watershed*'s `accumulation` output separately uses a
negative sign to flag a per-cell reliability caveat (not a direction) --
this module always exports `abs(accumulation)`, since RRI only ever
compares accumulation's magnitude against `riv_thresh=`.

### Outlet/hydrograph station

*r.hydro.rri* auto-places a single hydrograph station, named `outlet`, at
the accumulation raster's maximum-magnitude cell. This is a reasonable
default for a single-outlet watershed but is wrong for a domain with more
than one drainage outlet (e.g. a delta) -- not handled by this module.

### Rain/PET file format

RRI's `rain.dat`/PET file is a sequence of timestep blocks: a header line
`t nx ny` (`t` = elapsed seconds since the forcing series' own first map's
start) followed by `ny` rows of `nx` whitespace-separated values in mm/h,
preceded by a `t=0` all-zero block (used only as the lower bound of RRI's
own internal time-interpolation search, never applied itself). Values are
converted from `rain_units=`/`pet_units=` to mm/h before writing. The
forcing grid's own georeference is written into `RRI_Input.txt`'s
`xllcorner_rain`/etc. fields -- it does not need to align with
`elevation=`'s grid; RRI does its own nearest-cell lookup at runtime.

## KNOWN GAPS

* Single land-use class only; multi-class per-cell parameterization is not
  implemented.
* River width/depth/height override rasters, dam operation, flow
  diversion, and boundary-condition files (all separate RRI features) are
  not exposed by this module.
* `final_storage=` (importing RRI's periodic per-cell output grids back as
  a GRASS raster) is not yet implemented -- RRI's `out/hs_*`/`out/hr_*`
  files are per-cell-index dumps in the model's own compressed indexing,
  not directly re-importable as a full grid; wiring this up needs a small
  reprojection step not built in this pass.
* Only the first hydrograph station's discharge column is imported into
  the output DB table, even if `location.txt` ever listed more than one
  (it currently never does -- see "Outlet/hydrograph station" above).

## EXAMPLES

Prepare RRI inputs from a DEM and an ERA5 precipitation STRDS, without
running the model:

```sh
t.in.era5 variables=precipitation start=2026-01-01 end=2026-01-10 \
  output_prefix=era5
r.hydro.rri elevation=dem rain_strds=era5_precipitation \
  project_dir=/data/rri_project lasth=240
```

Also run the model (OpenMP/CPU backend) and import the outlet hydrograph:

```sh
r.hydro.rri elevation=dem rain_strds=era5_precipitation \
  project_dir=/data/rri_project lasth=240 -r
```

With PET forcing and the GPU/OpenCL backend:

```sh
t.in.era5 variables=precipitation,potential_evaporation \
  start=2026-01-01 end=2026-01-10 output_prefix=era5
r.hydro.rri elevation=dem rain_strds=era5_precipitation \
  pet_strds=era5_potential_evaporation \
  project_dir=/data/rri_project lasth=240 -r -g
```

## SEE ALSO

*[i.evapo.mh](i.evapo.mh.md), [i.evapo.pm](i.evapo.pm.md),
[i.evapo.pt](i.evapo.pt.md), [r.hydro.hbv](r.hydro.hbv.md),
[r.hydro.hbv.basins](r.hydro.hbv.basins.md),
[r.hydro.hbv.forcing](r.hydro.hbv.forcing.md), [r.in.landsat](r.in.landsat.md),
[r.in.modis](r.in.modis.md), [r.in.sentinel](r.in.sentinel.md),
[r.watershed](r.watershed.md), [t.in.era5](t.in.era5.md),
[t.rast.list](t.rast.list.md)*

RRI model: T. Sayama et al., "Rainfall-Runoff-Inundation (RRI) Model"
(<https://github.com/YannChemin/RRI_1.4.2.7_Linux>). The C/OpenMP/OpenCL
engine this module drives: `$HOME/dev/RRI.opencl` (this user's own port,
see its README for physics/validation details).

## AUTHORS

Yann Chemin

