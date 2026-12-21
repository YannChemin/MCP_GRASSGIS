# r.hydro.anuga

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.hydro.anuga`
> **Language**: c, make, python, shell. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Simulates overland flow and flooding with ANUGA's shallow-water 

## Source map

- `cl/anuga_common.h`: `anuga_bed@52`
- `cl/anuga_sw.h`: `sw_rotate@139`, `sw_store3@322`
- `dem_stack.c`: `build_count_sat@60`, `cmp_double@139`, `dem_stack_free@260`, `smoothstep@272`, `blend_weight@281`, `point_from@297`, `dem_stack_point@319`
- `evolve.c`: `log_step@120`, `evolve_log_free@208`
- `hashmap.h`: `hashmap_mix@30`, `hashmap_init@43`, `hashmap_free@57`, `hashmap_slot@66`, `hashmap_get@77`
- `kernels_ocl.c`: `check@83`, `build@108`, `release_program@154`, `ocl_solver_init@167`, `ocl_solver_free@257`, `run@294`, `read_partials@305`, `sum_partials@313`, `ocl_protect@324`, `ocl_extrapolate@346`, `ocl_boundaries@392`, `ocl_fluxes@419`, `ocl_friction@464`, `ocl_update@502`, `ocl_backup@522`, `ocl_saxpy@537`, `ocl_volume@562`, `ocl_sync_to_host@588`, `ocl_stats@599`, `ocl_sync_stats_to_host@626`
- `kernels_omp.c`: `omp_protect@18`, `omp_extrapolate@32`, `omp_boundaries@58`, `omp_fluxes@70`, `omp_friction@94`, `omp_update@114`, `omp_backup@125`, `omp_saxpy@135`, `omp_volume@148`, `omp_sync_to_host@160`, `omp_stats@165`
- `main.c`: `flag@139`, `define_options@150`, `parse_positive@482`, `validate@497`, `count_max_outputs@572`, `print_backend@581`, `level_for_res@690`, `wants_summaries@727`, `count_detail_layers@769`, `main@995`
- `mesh.c`: `node_key@45`, `emit_leaf@87`, `compute_geometry@166`, `edge_key@237`, `compute_connectivity@270`, `compute_bed@332`, `mesh_free@438`
- `mesh.h`: `bed_dequantize@32`
- `ocl_backend.c`: `device_has_extension@40`, `device_compiles_fp64@61`, `fill_device_info@90`, `ocl_backend_init@197`, `ocl_backend_free@243`, `ocl_backend_tier_name@258`
- `output.c`: `leaf_key@59`, `write_history@64`, `output_mesh_level@73`, `in_triangle@130`, `out_grid_free@265`, `output_parse_quantities@275`, `output_parse_start@294`, `n_outputs@311`, `index_width@316`, `check_raster@339`, `output_check_names@348`, `prepare_arrays@396`, `signed_volume@445`, `put_value@519`, `set_metadata@533`, `output_step_fn@614`, `run_command@706`, `register_strds@713`, `output_end@738`
- `preflight.c`: `is_multiple@28`, `scan_dem@38`, `cmp_dem_res@92`, `preflight_describe_dems@99`, `preflight_levels@154`, `domain_area@218`, `bytes_per_triangle@255`, `preflight_print@331`
- `quadtree.c`: `spread_bits@25`, `quadtree_morton@38`, `quadtree_leaf_size@47`, `cmp_morton@63`, `quadtree_free@114`, `bm_get@130`, `bm_free@149`, `bm_dilate@156`, `visit@201`, `level_key@226`, `compute_hanging@253`
- `sampler.c`: `raster_grid_load@23`, `raster_grid_free@78`, `cell@84`, `raster_grid_nearest@92`, `raster_grid_bilinear@100`
- `setup.c`: `side_tag@45`, `setup_boundaries@60`, `copy@165`, `snapshot_free@194`
- `state.c`: `solver_config_init@22`, `zeros@56`, `state_free@138`
- `tests/conftest.py`: `pytest_report_header@37`, `_module_bin_dir@45`, `_session_tools@60`, `tools@70`, `latlong_tools@78`, `dual_dem@86`
- `tests/mesh_test.py`: `anuga_python@19`, `build_mesh@29`, `test_mesh_is_bitwise_anuga@44`, `test_node_elevation_rules@62`, `test_null_cells_become_null_boundaries@86`, `test_domain_mask_and_mesh_level@99`, `test_negative_bed_and_datum@115`, `test_elevation_range_too_large_fails@127`, `test_opencl_dequantization_is_bitwise@134`, `test_nothing_to_do@149`
- `tests/multilevel_test.py`: `dual_dem@18`, `test_levels_and_fans@29`, `test_lake_at_rest_across_levels@43`, `test_bitwise_equal_to_anuga_on_multilevel_mesh@61`, `test_fringe_reflection@92`, `test_vertical_bias_check@131`, `test_seam_blending@149`, `test_refine_area@173`, `test_coarsen_not_implemented@192`, `test_opencl_bitwise_on_multilevel_mesh@198`, `test_detail_outputs@219`
- `tests/opencl_test.py`: `opencl_available@15`, `ocl_tools@25`, `run_both@31`, `channel@37`, `test_bitwise_equal_without_friction@44`, `test_friction_within_ulps@63`, `test_lake_at_rest@82`, `test_mass_balance_identity@102`
- `tests/output_test.py`: `dam_break@14`, `raster_sum@30`, `read_massbalance@35`, `test_absolute_time_series@40`, `test_relative_time_series@56`, `test_depth_raster_preserves_volume@67`, `test_finer_output_grid@86`, `test_summaries@97`, `test_dry_cells_null@123`, `test_mass_balance_table@132`, `test_existing_outputs_fail_before_running@145`, `test_whole_seconds_required@156`, `test_opencl_rasters_equal_openmp@163`
- `tests/preflight_test.py`: `dry_run@9`, `test_levels_snapping_and_estimate@14`, `test_keep_order_flag@39`, `test_explicit_res_min@47`, `test_memory_options_change_estimate@56`, `test_region_not_multiple_of_base_cell_fails@71`, `test_units_are_required@77`, `test_infiltration_needs_soil@82`, `test_non_square_cells_fail@87`, `test_latlong_fails@94`, `test_duration_required@101`, `test_unimplemented_options_are_refused@122`
- `tests/solver_test.py`: `run@17`, `test_bitwise_equal_to_anuga@39`, `test_lake_at_rest@86`, `stoker@107`, `ritter@141`, `dam_break_errors@151`, `test_dam_break_wet@186`, `test_dam_break_dry@195`, `test_closed_box_conserves_mass@204`, `test_open_boundaries_mass_balance@223`, `test_mass_balance_identity_with_clamping@244`
- `validation/compare_mesh_anuga.py`: `load_export@23`, `main@37`
- `validation/compare_state_anuga.py`: `main@32`

## Documentation found in the project

<!-- source: r.hydro.anuga.html -->

## DESCRIPTION

*r.hydro.anuga* simulates overland flow and flooding with the shallow-water solver of [ANUGA](https://github.com/anuga-community/anuga_core), the discontinuous-elevation (DE) finite-volume scheme on triangles. It runs in OpenCL on a GPU (or on a CPU OpenCL device such as PoCL), with a plain OpenMP fallback.

The mesh is built directly from one or more DEMs given in **elevation**. At each location it uses the finest DEM available, for example IGN LiDAR HD or RGE ALTI at 0.5-1 m inside a village and a 30 m DEM around it. Resolution levels are powers of two between **res_min** and **res_max**. The transition between levels is graded over **fringe** cells per level. Every square cell is split into triangles fanned from its centre: 4 triangles (the ANUGA `rectangular_cross` pattern), or up to 8 next to a finer neighbour, which keeps the mesh conforming.

Forcing can be constant, a raster map, or a space-time raster dataset. The latter covers ERA5 rainfall, evaporation, wind and pressure imported with *t.in.era5*. Units are always given explicitly (**rain_units**, **evap_units**, **pressure_units**); the module never guesses them. Infiltration uses Green-Ampt with ponded head (**infiltration**=*ga*, Rawls et al. 1983 parameters), or Green-Ampt with redistribution between storms (**infiltration**=*gar*, Ogden and Saghafian 1997).

Outputs are space-time raster datasets of depth and, on request, stage, velocity, speed, direction, unit discharge, Froude number, hazard rating and cumulative infiltration. The module can also write rasters of maximum depth, speed, stage and hazard, arrival time, inundation duration, the mesh level, gauge time series and a mass balance report.

**Development status:** phases 0 to 5 of the implementation plan (`PLAN.md`) are complete. The **-p** pre-flight report selects the compute device, describes the DEM stack at native resolution, snaps the resolution levels, and estimates the number of triangles and the device memory. Meshes are built from one or several DEMs at different resolutions. The solver runs on the selected OpenCL device or with OpenMP, and its results are bitwise identical to ANUGA's own C kernels (OpenMP; OpenCL too when there is no friction). Raster time series, summary rasters, detail outputs and the mass balance table are written as described below.

Rainfall, evaporation, wind and pressure forcing, inflows, stage boundaries, infiltration, gauges, **end**, **min_timestep**, **coarsen** and **relief_tolerance** are not implemented yet (`PLAN.md`, phases 6 to 9). Their options are defined so that **-p** can estimate the memory of a complete run, but a simulation given any of them stops with an error instead of ignoring it.

## NOTES

### Compute device

With **device**=*auto*, the first GPU with double precision support (`cl_khr_fp64`) is used, then a CPU OpenCL device, then OpenMP. Devices are chosen by capability, not by platform order. Each candidate must build a small double precision OpenCL C 1.1 probe kernel. For example, with Mesa, the rusticl platform may expose a GPU without double precision next to the Clover platform exposing the same GPU with it; the Clover device is selected. **device**=*gpu* or *cpu* fail if no such device exists, rather than falling back silently.

The solver runs on the selected device. OpenCL guarantees correctly rounded double arithmetic and square roots, so the OpenCL and OpenMP solvers give bitwise identical results without friction. Manning friction uses a power function whose OpenCL accuracy is a few units in the last place, so results then differ at the 1e-15 relative level.

### Resolution levels

**res_min** defaults to the finest DEM resolution. **res_max** defaults to the coarsest, rounded up to **res_min** times a power of two, and the rounding is reported: 1 m and 30 m DEMs give levels of 1, 2, 4, 8, 16 and 32 m. The current region must be a whole number of **res_max** cells. Otherwise the module stops and prints an aligned *g.region* command. DEMs must have square cells. Latitude-longitude projects are not supported.

### Several DEMs

When **elevation** lists several DEMs, each is read at its own resolution. At each location the finest DEM with data governs the elevation (with **-o**, the order given is the priority order). Its resolution sets the mesh level there. **res_min** coarsens the finest level if needed.

Around each finer area the mesh steps down one level at a time, with at least **fringe** cells of every intermediate level. For example, 2 m cells are surrounded by bands of 4, 8 and 16 m cells before reaching 32 m. Neighbouring cells always differ by at most one level. A cell next to a finer neighbour is split into 5 to 8 triangles instead of 4, so the mesh stays conforming.

**refine** (with **refine_res**) requests a finer resolution over any other area, such as a channel or a dike.

Before meshing, each DEM is compared with the next coarser one where they overlap. If the median vertical difference exceeds **dem_bias_tolerance** (default 0.5 m), the module stops and reports it. Mixing vertical datums (for example NGF-IGN69 altitudes and EGM2008 geoid heights) is a common cause. The difference is never corrected silently: give **dem_offset** (one value per map of **elevation**, in the same order) to apply a correction explicitly. Within tolerance, the seam is blended smoothly over **blend_width** cells of the coarser DEM, inside the finer DEM's footprint. Region edges are not treated as seams.

With **-f**, every output (time series, summary rasters and final state) is also written on a detail grid over each finer DEM's footprint, at that DEM's mesh resolution. The names get the suffix `_detail1`, `_detail2`, and so on.

### Mesh-only mode

With **mesh_output** and/or **mesh_level** but no **output**, the module builds the mesh and exits. **mesh_level** is a raster of the mesh level of each cell of the current region (0 is the coarsest, NULL outside the domain). **mesh_output** is a directory with `manifest.json` and one raw binary file per array (node coordinates and elevations, triangles, geometry, neighbours, boundary edges and tags, fp64 and scaled centroid bed). Coordinates are relative to the origin given in the manifest. Arrays follow ANUGA's conventions, so they can be loaded into `anuga.Domain` directly. For a single DEM without NULL cells, the mesh is identical, bit for bit, to `anuga.rectangular_cross` (see `validation/compare_mesh_anuga.py`).

Leaves are active where the DEM has valid cells and, if **domain** is given, where the leaf centre lies inside the domain. Mesh edges facing an inactive cell carry the boundary tag *null*; edges on the region edge are tagged *north*, *south*, *east* or *west*. Node elevations are bilinear between DEM cell centres at leaf corners and the mean of the DEM cells inside the leaf at leaf centres. The triangle bed is the mean of its three vertices.

### Solver runs

With **state_output** and **duration** (seconds), the module runs the solver and writes a directory with `manifest.json` and raw arrays: the initial and final centroid stage and momenta, bed, friction, boundary setup, and the time of every step. The manifest holds the mass budget: water volume (positive depths only, as ANUGA reports it, and signed), the integrated boundary flux, and the water added by clamping negative depths. The change of the signed volume equals the boundary flux plus the clamping mass.

**algorithm** selects ANUGA's DE0 (Euler), DE1 (second-order Runge-Kutta, default) or DE2 (third-order Runge-Kutta) parameter sets. The default CFL numbers are 0.9 (DE0), 0.5 (DE1; ANUGA uses 1.0) and 1.0 (DE2); **cfl** overrides them. **max_timestep** caps the time step (default 1000 s, as ANUGA). **friction_method** is *flat* (default, as ANUGA) or *sloped*. **boundary** sets each side (*north*, *south*, *east*, *west*, or *null* for edges facing NULL or masked-out cells) to *reflective* (default), *transmissive* or *dirichlet:stage\[:xmom:ymom\]*. **initial_depth** or **initial_stage** give the initial water; **manning** or **manning_value** give Manning's n.

For thin water films on coarse, steep terrain (typical of rain-on-grid), DE1 and DE2 at a CFL of 1 can drive depths negative often; clamping them adds water. This is why DE1 defaults to a CFL of 0.5. The added amount is reported, with a warning above 1% of the initial volume; a lower **cfl** or DE0 reduces it further. ANUGA behaves identically at the same settings.

### Outputs

Output rasters are written on the current region. A region cell at least as large as the mesh cells takes the area-weighted mean of the triangles it contains, so Σ depth × cell area equals the simulated water volume. A finer cell takes the value of the triangle containing its centre. Velocities are momentum-weighted (Σ uh / Σ h). Cells outside the domain are NULL.

With **output**, each quantity listed in **outputs** (default *depth*) is written at t = 0, every **output_step** seconds and at the end, as maps `<output>_<quantity>_<index>`. They are registered in a space-time raster dataset `<output>_<quantity>` with a colour table. With **start**, times are absolute from that date; otherwise they are relative, in seconds. **output_step** must then be a whole number of seconds. The quantities are:

- *depth*, *stage* (m);
- *xvelocity*, *yvelocity*, *speed* (m/s);
- *direction* (degrees counter-clockwise from east; NULL where still);
- *discharge*, the unit discharge \|h u\| (m2/s);
- *xmomentum*, *ymomentum* (m2/s);
- *froude*;
- *hazard*, h (v + 0.5) (m2/s).

Cells shallower than **min_depth** are dry: depth, velocities and derived quantities are written as 0, or as NULL with **-n**. **-d** writes DCELL instead of FCELL maps.

The summary rasters use statistics updated on the compute device at every time step, not only at output times:

- **max_depth**, **max_speed**, **max_stage** and **max_hazard**: maxima over the contributing triangles.
- **arrival_time**: first time the depth exceeds **arrival_depth**; NULL where it never does.
- **inundation_duration**: total time above **arrival_depth**.
- **final_prefix**: writes `<prefix>_stage`, `_xmom` and `_ymom` for a later hot start.

Speed is zeroed where the depth is at most **min_depth**, following ANUGA's maximum-quantities operator, whose threshold defaults to 1e-5 m.

**massbalance** writes a CSV table with one line per output time:

- time;
- volume (positive depths only);
- signed volume;
- cumulative boundary inflow;
- cumulative water added by clamping negative depths;
- the mass error and the relative error.

**-m** prints the final mass error. Output names are checked before the simulation starts, and existing maps are only replaced with **--overwrite**.

### Elevation precision

On the compute device, elevation is stored as unsigned 32-bit integers in units of 0.1 mm above an integer datum, and converted back exactly. The CPU and GPU paths therefore see bitwise identical terrain. Water levels and velocities remain in double precision.

## EXAMPLES

Pre-flight report for a 1 m RGE ALTI tile over a 30 m Copernicus DEM, restricted to a watershed mask:

<div id="cb1" class="sourceCode">

``` sourceCode
g.region n=6780000 s=6728992 e=282016 w=230976 res=32
r.hydro.anuga -p elevation=rgealti_1m,dem_glo30 domain=anuga_domain
```

</div>

Dam break in a closed channel, 60 s, with the solver state written out:

<div id="cb2" class="sourceCode">

``` sourceCode
g.region n=200 s=0 e=1000 w=0 res=10
r.mapcalc "dem = 0"
r.mapcalc "h0 = if(x() < 500, 2.0, 0.5)"
r.hydro.anuga elevation=dem initial_depth=h0 duration=60 output_step=30 \
    state_output=/tmp/dam_break
```

</div>

Dam break with time series of depth and speed from a given date, peak maps and a mass balance table:

<div id="cb3" class="sourceCode">

``` sourceCode
g.region n=200 s=0 e=1000 w=0 res=10
r.mapcalc "dem = -0.002 * x()"
r.mapcalc "h0 = if(x() < 400, 2.0, 0.0)"
r.hydro.anuga elevation=dem initial_depth=h0 duration=600 output_step=60 \
    start="2026-01-15 06:00" output=flood outputs=depth,speed \
    max_depth=flood_max_depth arrival_time=flood_arrival \
    boundary=west:dirichlet:2.5,east:transmissive massbalance=flood.csv
t.rast.list flood_depth
```

</div>

The same report as `key=value` pairs, for scripts:

<div id="cb4" class="sourceCode">

``` sourceCode
r.hydro.anuga -p elevation=rgealti_1m,dem_glo30 domain=anuga_domain format=shell
```

</div>

Build the mesh of a watershed from a 30 m DEM and map it:

<div id="cb5" class="sourceCode">

``` sourceCode
g.region raster=dem_glo30
r.hydro.anuga elevation=dem_glo30 domain=anuga_domain \
    mesh_level=mesh_level mesh_output=/tmp/plumergat_mesh
```

</div>

## REFERENCES

- Green, W. H., and Ampt, G. A. (1911). Studies on soil physics. *The Journal of Agricultural Science*, 4(1), 1-24.
- Rawls, W. J., Brakensiek, D. L., and Miller, N. (1983). Green-Ampt infiltration parameters from soils data. *Journal of Hydraulic Engineering*, 109(1), 62-70.
- Ogden, F. L., and Saghafian, B. (1997). Green and Ampt infiltration with redistribution. *Journal of Irrigation and Drainage Engineering*, 123(5), 386-393.
- La Follette, P., Ogden, F. L., and Jan, A. (2023). Layered Green and Ampt infiltration with redistribution. *Water Resources Research*, 59, e2022WR033742.
- Fernández-Pato, J., Caviedes-Voullième, D., and García-Navarro, P. (2016). Rainfall/runoff simulation with 2D full shallow water equations: sensitivity analysis and calibration of infiltration parameters. *Journal of Hydrology*, 536, 496-513.

## SEE ALSO

*[r.hydro.hbv](r.hydro.hbv.html), [r.hydro.rri](r.hydro.rri.html), [r.sim.water](r.sim.water.html), [r.watershed.opencl](r.watershed.opencl.html), [t.in.era5](t.in.era5.html), [t.rast.list](t.rast.list.html)*

## AUTHORS

Yann Chemin. The shallow-water numerics are derived from ANUGA (Copyright 2004-2015 Australian National University and Geoscience Australia, Apache License 2.0). This addon was developed with AI assistance (Claude); see `PLAN.md`.

<!-- source: r.hydro.anuga.md -->

## DESCRIPTION

*r.hydro.anuga* simulates overland flow and flooding with the
shallow-water solver of [ANUGA](https://github.com/anuga-community/anuga_core),
the discontinuous-elevation (DE) finite-volume scheme on triangles. It
runs in OpenCL on a GPU (or on a CPU OpenCL device such as PoCL), with a
plain OpenMP fallback.

The mesh is built directly from one or more DEMs given in
**elevation**. At each location it uses the finest DEM available, for
example IGN LiDAR HD or RGE ALTI at 0.5-1 m inside a village and a 30 m
DEM around it. Resolution levels are powers of two between **res_min**
and **res_max**. The transition between levels is graded over **fringe**
cells per level. Every square cell is split into triangles fanned from
its centre: 4 triangles (the ANUGA `rectangular_cross` pattern), or up
to 8 next to a finer neighbour, which keeps the mesh conforming.

Forcing can be constant, a raster map, or a space-time raster dataset.
The latter covers ERA5 rainfall, evaporation, wind and pressure imported
with *t.in.era5*. Units are always given explicitly (**rain_units**,
**evap_units**, **pressure_units**); the module never guesses them.
Infiltration uses Green-Ampt with ponded head
(**infiltration**=*ga*, Rawls et al. 1983 parameters), or Green-Ampt
with redistribution between storms (**infiltration**=*gar*, Ogden and
Saghafian 1997).

Outputs are space-time raster datasets of depth and, on request, stage,
velocity, speed, direction, unit discharge, Froude number, hazard rating
and cumulative infiltration. The module can also write rasters of
maximum depth, speed, stage and hazard, arrival time, inundation
duration, the mesh level, gauge time series and a mass balance report.

**Development status:** phases 0 to 5 of the implementation plan
(`PLAN.md`) are complete. The **-p** pre-flight report selects the
compute device, describes the DEM stack at native resolution, snaps the
resolution levels, and estimates the number of triangles and the device
memory. Meshes are built from one or several DEMs at different
resolutions. The solver runs on the selected OpenCL device or with
OpenMP, and its results are bitwise identical to ANUGA's own C kernels
(OpenMP; OpenCL too when there is no friction). Raster time series,
summary rasters, detail outputs and the mass balance table are written
as described below.

Rainfall, evaporation, wind and pressure forcing, inflows, stage
boundaries, infiltration, gauges, **end**,
**min_timestep**, **coarsen** and **relief_tolerance** are not
implemented yet (`PLAN.md`, phases 6 to 9). Their options are defined
so that **-p** can estimate the memory of a complete run, but a
simulation given any of them stops with an error instead of ignoring
it.

## NOTES

### Compute device

With **device**=*auto*, the first GPU with double precision support
(`cl_khr_fp64`) is used, then a CPU OpenCL device, then OpenMP. Devices
are chosen by capability, not by platform order. Each candidate must
build a small double precision OpenCL C 1.1 probe kernel. For example,
with Mesa, the rusticl platform may expose a GPU without double
precision next to the Clover platform exposing the same GPU with it;
the Clover device is selected. **device**=*gpu* or *cpu* fail if no
such device exists, rather than falling back silently.

The solver runs on the selected device. OpenCL guarantees correctly
rounded double arithmetic and square roots, so the OpenCL and OpenMP
solvers give bitwise identical results without friction. Manning
friction uses a power function whose OpenCL accuracy is a few units in
the last place, so results then differ at the 1e-15 relative level.

### Resolution levels

**res_min** defaults to the finest DEM resolution. **res_max**
defaults to the coarsest, rounded up to **res_min** times a power of
two, and the rounding is reported: 1 m and 30 m DEMs give levels of 1,
2, 4, 8, 16 and 32 m. The current region must be a whole number of
**res_max** cells. Otherwise the module stops and prints an aligned
*g.region* command. DEMs must have square cells. Latitude-longitude
projects are not supported.

### Several DEMs

When **elevation** lists several DEMs, each is read at its own
resolution. At each location the finest DEM with data governs the
elevation (with **-o**, the order given is the priority order). Its
resolution sets the mesh level there. **res_min** coarsens the finest
level if needed.

Around each finer area the mesh steps down one level at a time, with at
least **fringe** cells of every intermediate level. For example, 2 m
cells are surrounded by bands of 4, 8 and 16 m cells before reaching 32
m. Neighbouring cells always differ by at most one level. A cell next to
a finer neighbour is split into 5 to 8 triangles instead of 4, so the
mesh stays conforming.

**refine** (with **refine_res**) requests a finer resolution over any
other area, such as a channel or a dike.

Before meshing, each DEM is compared with the next coarser one where
they overlap. If the median vertical difference exceeds
**dem_bias_tolerance** (default 0.5 m), the module stops and reports
it. Mixing vertical datums (for example NGF-IGN69 altitudes and EGM2008
geoid heights) is a common cause. The difference is never corrected
silently: give **dem_offset** (one value per map of **elevation**, in
the same order) to apply a correction explicitly. Within tolerance, the
seam is blended smoothly over **blend_width** cells of the coarser DEM,
inside the finer DEM's footprint. Region edges are not treated as seams.

With **-f**, every output (time series, summary rasters and final
state) is also written on a detail grid over each finer DEM's
footprint, at that DEM's mesh resolution. The names get the suffix
`_detail1`, `_detail2`, and so on.

### Mesh-only mode

With **mesh_output** and/or **mesh_level** but no **output**, the module
builds the mesh and exits. **mesh_level** is a raster of the mesh level
of each cell of the current region (0 is the coarsest, NULL outside
the domain). **mesh_output** is a directory with `manifest.json` and one
raw binary file per array (node coordinates and elevations, triangles,
geometry, neighbours, boundary edges and tags, fp64 and scaled centroid
bed). Coordinates are relative to the origin given in the manifest.
Arrays follow ANUGA's conventions, so they can be loaded into
`anuga.Domain` directly. For a single DEM without NULL cells, the mesh
is identical, bit for bit, to `anuga.rectangular_cross` (see
`validation/compare_mesh_anuga.py`).

Leaves are active where the DEM has valid cells and, if **domain** is
given, where the leaf centre lies inside the domain. Mesh edges facing
an inactive cell carry the boundary tag *null*; edges on the region
edge are tagged *north*, *south*, *east* or *west*. Node elevations are
bilinear between DEM cell centres at leaf corners and the mean of the
DEM cells inside the leaf at leaf centres. The triangle bed is the mean
of its three vertices.

### Solver runs

With **state_output** and **duration** (seconds), the module runs the
solver and writes a directory with `manifest.json` and raw arrays: the
initial and final centroid stage and momenta, bed, friction, boundary
setup, and the time of every step. The manifest holds the mass budget:
water volume (positive depths only, as ANUGA reports it, and signed),
the integrated boundary flux, and the water added by clamping negative
depths. The change of the signed volume equals the boundary flux plus
the clamping mass.

**algorithm** selects ANUGA's DE0 (Euler), DE1 (second-order
Runge-Kutta, default) or DE2 (third-order Runge-Kutta) parameter sets.
The default CFL numbers are 0.9 (DE0), 0.5 (DE1; ANUGA uses 1.0) and 1.0
(DE2); **cfl** overrides them. **max_timestep** caps the time step
(default 1000 s, as ANUGA). **friction_method** is *flat*
(default, as ANUGA) or *sloped*. **boundary** sets each side (*north*,
*south*, *east*, *west*, or *null* for edges facing NULL or
masked-out cells) to *reflective* (default), *transmissive* or
*dirichlet:stage[:xmom:ymom]*. **initial_depth** or **initial_stage**
give the initial water; **manning** or **manning_value** give
Manning's n.

For thin water films on coarse, steep terrain (typical of
rain-on-grid), DE1 and DE2 at a CFL of 1 can drive depths negative
often; clamping them adds water. This is why DE1 defaults to a CFL of
0.5. The added amount is reported, with a warning above 1% of the
initial volume; a lower **cfl** or DE0 reduces it further. ANUGA
behaves identically at the same settings.

### Outputs

Output rasters are written on the current region. A region cell at
least as large as the mesh cells takes the area-weighted mean of the
triangles it contains, so Σ depth × cell area equals the simulated
water volume. A finer cell takes the value of the triangle containing
its centre. Velocities are momentum-weighted (Σ uh / Σ h). Cells outside
the domain are NULL.

With **output**, each quantity listed in **outputs** (default *depth*)
is written at t = 0, every **output_step** seconds and at the end, as
maps `<output>_<quantity>_<index>`. They are registered in a space-time
raster dataset `<output>_<quantity>` with a colour table. With
**start**, times are absolute from that date; otherwise they are
relative, in seconds. **output_step** must then be a whole number of
seconds. The quantities are:

- *depth*, *stage* (m);
- *xvelocity*, *yvelocity*, *speed* (m/s);
- *direction* (degrees counter-clockwise from east; NULL where still);
- *discharge*, the unit discharge |h u| (m2/s);
- *xmomentum*, *ymomentum* (m2/s);
- *froude*;
- *hazard*, h (v + 0.5) (m2/s).

Cells shallower than **min_depth** are dry: depth, velocities and
derived quantities are written as 0, or as NULL with **-n**. **-d**
writes DCELL instead of FCELL maps.

The summary rasters use statistics updated on the compute device at
every time step, not only at output times:
- **max_depth**, **max_speed**, **max_stage** and **max_hazard**:
  maxima over the contributing triangles.
- **arrival_time**: first time the depth exceeds **arrival_depth**;
  NULL where it never does.
- **inundation_duration**: total time above **arrival_depth**.
- **final_prefix**: writes `<prefix>_stage`, `_xmom` and `_ymom` for a
  later hot start.

Speed is zeroed where the depth is at most **min_depth**, following
ANUGA's maximum-quantities operator, whose threshold defaults to
1e-5 m.

**massbalance** writes a CSV table with one line per output time:
- time;
- volume (positive depths only);
- signed volume;
- cumulative boundary inflow;
- cumulative water added by clamping negative depths;
- the mass error and the relative error.

**-m** prints the final mass error. Output names are checked before the
simulation starts, and existing maps are only replaced with
**--overwrite**.

### Elevation precision

On the compute device, elevation is stored as unsigned 32-bit integers
in units of 0.1 mm above an integer datum, and converted back exactly.
The CPU and GPU paths therefore see bitwise identical terrain. Water
levels and velocities remain in double precision.

## EXAMPLES

Pre-flight report for a 1 m RGE ALTI tile over a 30 m Copernicus DEM,
restricted to a watershed mask:

```sh
g.region n=6780000 s=6728992 e=282016 w=230976 res=32
r.hydro.anuga -p elevation=rgealti_1m,dem_glo30 domain=anuga_domain
```

Dam break in a closed channel, 60 s, with the solver state written
out:

```sh
g.region n=200 s=0 e=1000 w=0 res=10
r.mapcalc "dem = 0"
r.mapcalc "h0 = if(x() < 500, 2.0, 0.5)"
r.hydro.anuga elevation=dem initial_depth=h0 duration=60 output_step=30 \
    state_output=/tmp/dam_break
```

Dam break with time series of depth and speed from a given date, peak
maps and a mass balance table:

```sh
g.region n=200 s=0 e=1000 w=0 res=10
r.mapcalc "dem = -0.002 * x()"
r.mapcalc "h0 = if(x() < 400, 2.0, 0.0)"
r.hydro.anuga elevation=dem initial_depth=h0 duration=600 output_step=60 \
    start="2026-01-15 06:00" output=flood outputs=depth,speed \
    max_depth=flood_max_depth arrival_time=flood_arrival \
    boundary=west:dirichlet:2.5,east:transmissive massbalance=flood.csv
t.rast.list flood_depth
```

The same report as `key=value` pairs, for scripts:

```sh
r.hydro.anuga -p elevation=rgealti_1m,dem_glo30 domain=anuga_domain format=shell
```

Build the mesh of a watershed from a 30 m DEM and map it:

```sh
g.region raster=dem_glo30
r.hydro.anuga elevation=dem_glo30 domain=anuga_domain \
    mesh_level=mesh_level mesh_output=/tmp/plumergat_mesh
```

## REFERENCES

- Green, W. H., and Ampt, G. A. (1911). Studies on soil physics. *The
  Journal of Agricultural Science*, 4(1), 1-24.
- Rawls, W. J., Brakensiek, D. L., and Miller, N. (1983). Green-Ampt
  infiltration parameters from soils data. *Journal of Hydraulic
  Engineering*, 109(1), 62-70.
- Ogden, F. L., and Saghafian, B. (1997). Green and Ampt infiltration
  with redistribution. *Journal of Irrigation and Drainage
  Engineering*, 123(5), 386-393.
- La Follette, P., Ogden, F. L., and Jan, A. (2023). Layered Green and
  Ampt infiltration with redistribution. *Water Resources Research*,
  59, e2022WR033742.
- Fernández-Pato, J., Caviedes-Voullième, D., and García-Navarro, P.
  (2016). Rainfall/runoff simulation with 2D full shallow water
  equations: sensitivity analysis and calibration of infiltration
  parameters. *Journal of Hydrology*, 536, 496-513.

## SEE ALSO

*[r.hydro.hbv](r.hydro.hbv.md),
[r.hydro.rri](r.hydro.rri.md),
[r.sim.water](r.sim.water.md),
[r.watershed.opencl](r.watershed.opencl.md),
[t.in.era5](t.in.era5.md),
[t.rast.list](t.rast.list.md)*

## AUTHORS

Yann Chemin. The shallow-water numerics are derived from ANUGA
(Copyright 2004-2015 Australian National University and Geoscience
Australia, Apache License 2.0). This addon was developed with AI
assistance (Claude); see `PLAN.md`.

