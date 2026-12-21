# r.hydro.swap

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.hydro.swap`
> **Language**: c, make, python. Entry point: `r.hydro.swap.py`.
> **Status**: local source; not necessarily published online.

Runs a per-pixel 1-D Richards-equation soil water balance (SWAP Phase 1 port) over space-time raster datasets.

## Interface (from parser directives / C definitions)

Flags:

- `-s` Enable solute transport (linear or Freundlich nonlinear adsorption; see r.hydro.swap manual)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| precipitation |  |  |  |  | Name of the input precipitation space time raster dataset (mm/day) |
| reference_et |  |  |  |  | Name of the input reference evapotranspiration space time raster dataset (mm/day) |
| crop_factor | double |  |  | 1.0 | Crop coefficient Kc applied to reference_et (Phase 1: single scalar) |
| soil_type |  | no | yes |  | Raster map(s) of soil class codes (integers matching the first column of soil_params). One map, or one per horizon (see horizon_bottom). |
| soil_params |  | no | yes |  | CSV file with columns class,thetar,thetas,alpha,n,ksat,lambda (ksat in cm/day). One file, or one per horizon, comma-separated. |
| par_thetar |  | no | yes |  | Raster map(s) of the van Genuchten thetar parameter (cm3/cm3); overrides soil_params per cell where not null. One map, or one per horizon. |
| par_thetas |  | no | yes |  | Raster map(s) of the van Genuchten thetas parameter (cm3/cm3); overrides soil_params per cell where not null. One map, or one per horizon. |
| par_alpha |  | no | yes |  | Raster map(s) of the van Genuchten alpha parameter (1/cm); overrides soil_params per cell where not null. One map, or one per horizon. |
| par_n |  | no | yes |  | Raster map(s) of the van Genuchten n parameter (>1); overrides soil_params per cell where not null. One map, or one per horizon. |
| par_ksat |  | no | yes |  | Raster map(s) of the saturated hydraulic conductivity (cm/day); overrides soil_params per cell where not null. One map, or one per horizon. |
| par_lambda |  | no | yes |  | Raster map(s) of the Mualem pore-connectivity exponent; overrides soil_params per cell where not null. One map, or one per horizon. |
| horizon_bottom | double | no | yes |  | Depth of the bottom of each soil horizon, cm, ascending (e.g. 20,50,100 for 3 horizons). Omit for a uniform-with-depth profile. soil_type/soil_params/par_* then take one value per horizon (or one value broadcast to all horizons). |
| depth | double |  |  | 100 | Total simulated soil profile depth (cm) |
| nz | integer |  |  | 20 | Number of vertical nodes (uniform spacing over depth) |
| bottom | string |  |  | free_drainage | Bottom boundary condition |
| bottom_head | double |  |  | -100 | Pressure head at the profile base, cm (used only if bottom=fixed_head and bottom_head_strds is not given) |
| bottom_head_strds |  | no |  |  | Optional daily STRDS of pressure head at the profile base, cm (used only if bottom=fixed_head); overrides bottom_head per day |
| temperature |  | no |  |  | Optional daily mean air temperature STRDS (deg C); enables the degree-day snow accumulation/melt model and the soil heat conduction + frost hydraulic-conductivity limiting model |
| snow_coef | double |  |  | 0.3 | Degree-day snowmelt factor, cm snow water equivalent per degC per day (used only if temperature is given) |
| snow_thresh | double |  |  | 0.0 | Air temperature threshold for rain/snow partitioning and snowmelt base, deg C (used only if temperature is given) |
| swe_init | double |  |  | 0.0 | Initial snow water equivalent, cm, uniform (used only if temperature is given) |
| lai |  | no |  |  | Optional daily leaf area index STRDS (dimensionless, e.g. from satellite imagery); enables canopy rainfall interception (Von Hoyningen-Hune & Braden method). Disabled on any day/cell where snow is involved (an existing pack or precip falling as snow that day), matching SWAP's own atmosphere/interception.f90 gating |
| cofab | double |  |  | 0.25 | Von Hoyningen-Hune & Braden interception coefficient, cm (used only if lai is given) |
| kdif | double |  |  | 0.6 | Extinction coefficient for diffuse visible light (used only if lai is given) |
| kdir | double |  |  | 0.75 | Extinction coefficient for direct visible light (used only if lai is given) |
| root_depth | double |  |  | 0.0 | Rooting depth, cm; enables root water uptake (Feddes reduction) when > 0 and lai is also given. Must not exceed depth. 0 (default) disables root uptake -- all potential ET goes to soil evaporation |
| hlim1 | double |  |  | -10.0 | Feddes root water uptake threshold, cm: pressure head at/above which uptake is fully anoxia-stressed (used only if root_depth > 0) |
| hlim2 | double |  |  | -25.0 | Feddes root water uptake threshold, cm: pressure head at/below which there is no anoxia stress (used only if root_depth > 0) |
| hlim3 | double |  |  | -400.0 | Feddes root water uptake threshold, cm: pressure head at/below which there is no drought stress (used only if root_depth > 0) |
| hlim4 | double |  |  | -8000.0 | Feddes root water uptake threshold, cm: pressure head at/below which uptake is fully drought-stressed (wilting point; used only if root_depth > 0) |
| tscf | double |  |  | 1.0 | Transpiration stream concentration factor, 0-1 (used only if root_depth > 0 and -s is given): fraction of bulk soil solute concentration taken up with root water uptake |
| lambda_dry | double |  |  | 0.25 | Dry soil thermal conductivity, W/(m*K) (used only if temperature is given) |
| lambda_sat | double |  |  | 2.2 | Saturated soil thermal conductivity, W/(m*K) (used only if temperature is given) |
| c_solid | double |  |  | 1.92e6 | Volumetric heat capacity of dry mineral soil solids, J/(m^3*K) (used only if temperature is given) |
| tfroststa | double |  |  | 0.0 | Soil temperature at/above which hydraulic conductivity is not frost-reduced, deg C (used only if temperature is given) |
| tfrostend | double |  |  | -1.0 | Soil temperature at/below which hydraulic conductivity is fully frost-reduced (to 0), deg C (used only if temperature is given) |
| tsoil_init | double |  |  | 10.0 | Initial soil temperature, deg C, uniform (used only if temperature is given) |
| kf | double |  |  | 0.0 | Freundlich solute distribution coefficient, cm^3/g (linear Kd when frexp=1; used only with -s) |
| frexp | double |  |  | 1.0 | Freundlich adsorption exponent (1.0 = linear adsorption; used only with -s) |
| cref | double |  |  | 1.0 | Reference concentration for the Freundlich normalization, mass/cm^3 (irrelevant when frexp=1; used only with -s) |
| bdens | double |  |  | 1.4 | Dry soil bulk density, g/cm^3 (used only with -s) |
| ddif | double |  |  | 0.864 | Molecular diffusion coefficient of the solute in free water, cm^2/day (used only with -s) |
| ldis | double |  |  | 5.0 | Longitudinal dispersivity, cm (used only with -s) |
| decpot | double |  |  | 0.0 | Potential first-order solute decay rate at reference conditions, /day (used only with -s; decay also requires temperature to be given) |
| rtheta | double |  |  | 0.3 | Reference water content for the solute decay moisture response, cm3/cm3 (used only with -s) |
| bexp | double |  |  | 1.0 | Solute decay moisture-response exponent (used only with -s) |
| gampar | double |  |  | 0.08 | Solute decay temperature-response coefficient, /degC (used only with -s) |
| c_top | double |  |  | 0.0 | Solute concentration of infiltrating precipitation/irrigation water, mass/cm^3 (used only with -s) |
| c_bottom | double |  |  | 0.0 | Solute concentration of any upward-seeping water at the bottom boundary, mass/cm^3 (used only with -s) |
| cml_init | double |  |  | 0.0 | Initial solute concentration, mass/cm^3, uniform (used only with -s) |
| h_init | double |  |  | -100 | Initial pressure head, cm, uniform over the profile |
| pondmx | double |  |  | 0.2 | Maximum surface ponding depth before runoff starts, cm |
| rsro | double |  |  | 0.5 | Runoff drainage resistance (days); near 0 spills ponding above pondmx instantly |
| rsroexp | double |  |  | 1.0 | Runoff power-law exponent (1.0 = linear in excess ponding depth) |
| output | string | yes |  |  | Basename for the output space time raster datasets |
| start_date | string | no |  |  | Restrict the run to maps starting on or after this date (YYYY-MM-DD) |
| end_date | string | no |  |  | Restrict the run to maps starting on or before this date (YYYY-MM-DD) |

## Source map

- `lib/heat.c`: `heat_capacity@37`, `heat_frost_reduction@110`
- `lib/richards.c`: `clamp_h@36`, `column_storage@250`
- `lib/soilhydraulics.c`: `vg_derive_m@8`, `vg_se@13`, `watcon@28`, `moiscap@35`, `hconduc@54`, `hcomean@66`
- `lib/solute.c`: `freundlich_kads@64`
- `lib/swap_engine.c`: `fill_nodata_row@16`, `params_sane@243`, `build_node_horizon@256`, `swap_run_grid@545`
- `lib/swapcore.py`: `_as_ptr@138`, `build_soil_par@142`, `build_soil_par_layered@158`, `run_grid@173`
- `lib/test/test_engine.c`: `loam@25`, `test_retention_bounds@40`, `test_hydrostatic_equilibrium@92`, `test_mass_balance_closure@132`, `test_ponding_and_runoff@170`, `test_ponding_with_root_uptake_conserves_mass@238`, `test_heat_conduction_and_frost@301`, `test_solute_retardation_and_mass_balance@375`, `test_root_uptake_removes_solute_mass@468`, `test_freundlich_nonlinear_adsorption@654`, `find_h_star@701`, `test_layered_horizon_stiff_case_converges@798`, `test_steady_state_matches_analytical_equilibrium@862`, `test_fixed_head_top_bc_reaches_saturated_steady_state@900`, `test_fixed_head_top_bc_infiltration_increases_with_head@966`, `main@1025`
- `r.hydro.swap.py`: `read_soil_params@387`, `list_strds_maps@422`, `read_daily_stack@450`, `_split_option_list@483`, `_broadcast_to_horizons@491`, `_resolve_soil_params_for_horizon@510`, `resolve_soil_params@613`, `main@676`
- `tests/conftest.py`: `swap_session@9`
- `tests/r_hydro_swap_test.py`: `_build_daily_strds@25`, `test_r_hydro_swap_runs_and_produces_strds@65`, `test_r_hydro_swap_per_parameter_rasters@115`, `test_r_hydro_swap_ponding_produces_runoff@171`, `test_r_hydro_swap_snow_delays_infiltration@230`, `test_r_hydro_swap_snow_liquid_retention_and_rain_on_snow@295`, `test_r_hydro_swap_failed_cell_is_null_not_crash@365`, `test_r_hydro_swap_masked_cell_is_null_not_garbage@417`, `test_r_hydro_swap_time_varying_bottom_head@480`, `test_r_hydro_swap_layered_horizons@537`, `test_r_hydro_swap_frost_chokes_drainage@609`, `test_r_hydro_swap_solute_retardation@681`, `test_r_hydro_swap_freundlich_nonlinear_adsorption@738`, `test_r_hydro_swap_darcy_limited_evaporation@799`, `test_r_hydro_swap_requires_a_parameter_source@861`, `test_r_hydro_swap_rejects_invalid_nz_and_depth@883`, `test_r_hydro_swap_rejects_invalid_frost_temps@924`, `test_r_hydro_swap_rejects_invalid_horizon_bottom@973`, `test_r_hydro_swap_interception_matches_closed_form@1019`, `test_r_hydro_swap_transpiration_matches_closed_form@1076`, `test_r_hydro_swap_rejects_invalid_root_uptake_options@1140`, `test_r_hydro_swap_root_uptake_removes_solute@1207`, `test_r_hydro_swap_frost_blocks_root_uptake@1273`

## Documentation found in the project

<!-- source: r.hydro.swap.html -->

## DESCRIPTION

*r.hydro.swap* runs a per-pixel, one-dimensional Richards-equation soil water balance over a raster grid, driven by daily precipitation and reference evapotranspiration space time raster datasets (STRDS), and produces new STRDS of simulated soil moisture, drainage, runoff and actual evapotranspiration.

It is a **Phase 1-5a port** of the SWAP 4.2.0 soil water engine (swap.wur.nl) to C+OpenMP: the Mualem-van Genuchten retention/conductivity model, an implicit, mass-conservative modified-Picard Richards solver (Celia, Bouloutas & Zarba, 1990), a ponding/runoff top-boundary solve, Darcy-limited bare-soil evaporation, a degree-day snow model, canopy rainfall interception, Feddes-reduced root water uptake, an optional time-varying bottom water table, optional per-horizon (vertically layered) soil parameters, soil heat conduction with frost hydraulic-conductivity limiting, and solute transport with linear or Freundlich nonlinear adsorption, run independently and in parallel for every pixel of the region. It does **not** yet include SWAP's full crop growth model or macropore flow -- see `README_for_LLM.md` in the source tree for the full phase plan and what each output approximates.

Each pixel is treated as an independent soil column of *nz* uniform layers over *depth* cm. The six van Genuchten soil hydraulic parameters (`thetar, thetas, alpha, n, ksat, lambda`) can each come from either or both of two sources, chosen independently per parameter:

- *soil_type* (an integer class raster) plus the *soil_params* CSV table (columns `class,thetar,thetas,alpha,n,ksat,lambda`, `ksat` in cm/day) -- a shared baseline for all six parameters. A ready-to-edit example table for the USDA textural classes (Carsel & Parrish, 1988) ships in `data/vg_params_example.csv`.
- a continuous per-parameter raster (*par_thetar*, *par_thetas*, *par_alpha*, *par_n*, *par_ksat*, *par_lambda*), which overrides the class lookup on a per-cell basis wherever it is not null.

Every parameter needs at least one of these two sources; mixing them is fine and expected -- e.g. a coarse soil-class map for most parameters with a locally surveyed *par_ksat* raster overriding just conductivity. A pixel missing any parameter (no class match and no raster value) is masked out of the run rather than guessed at.

The profile need not be uniform with depth: *horizon_bottom* (comma list of depths, cm, ascending, e.g. `20,50,100`) splits it into that many horizons -- same depths everywhere in the region, only the soil class/parameters within each horizon vary spatially, matching how depth-interval soil products (SoilGrids and similar) are delivered. *soil_type*, *soil_params* and every *par\_\** option then each accept either one value (broadcast to every horizon) or one value per horizon, comma-separated. Omit *horizon_bottom* for the default single, uniform profile.

The top boundary condition is a prescribed flux equal to precipitation minus reference ET times *crop_factor*, plus a **ponding/runoff solve**: water the profile cannot absorb because its surface node is saturated accrues to a bounded surface reservoir (*pondmx*), which spills through SWAP's own runoff power law (*rsro*, *rsroexp*) once exceeded -- an operator-split approximation of SWAP's coupled switching flux/head top boundary (`boundtop.f90`), exactly mass-conservative but without the extra infiltration drive a true positive ponding head would add. Soil evaporation is **Darcy-limited**: matching SWAP's own `HATM = -2.75e5` cm air-dry equilibrium head constant (`soilhydraulics.f90`), actual evaporation is capped each day at the flux the top node's own hydraulic conductivity can supply toward that dry-air boundary, `Emax = K1atm * ((h0 - HATM) / disnod0 - 1)`, using the run's own *swkmean* averaging of `K(h0)` and `K(HATM)` -- arithmetic averaging (the default) gives a physically sensible drying-out transition, whereas geometric/harmonic averaging incorrectly suppress evaporation even in wet soil (dominated by the vanishingly small `K(HATM)`). This is evaluated once per day from the start-of-day surface head, a daily-lagged approximation; it limits bare-soil evaporation supply only. Transpiration is a separate pathway, Feddes-limited by root water uptake when *root_depth* is given (see below) rather than by this mechanism.

If *temperature* (a daily mean air temperature STRDS, deg C) is given, a degree-day **snow model** runs ahead of the boundary above: precipitation at or below *snow_thresh* accumulates as snow water equivalent instead of reaching the surface. Rain falling while a pack already exists is intercepted by it rather than reaching the soil directly, and drives melt two ways: `snow_coef * max(0, tavg - snow_thresh)` cm/day (temperature-driven), plus a **rain-on-snow enhancement** from the sensible heat the rain carries in (SWAP's own specific-heat-of-water and latent-heat-of-melting constants) -- a negative temperature-driven term can partially offset a positive rain-on-snow term before the daily total floors at zero. Liquid water is **retained** in the pack up to 7% of its total water content; any excess **drains** out as additional same-day melt, and a deficit correction keeps the pack's state from going negative on a day where melt demand exceeds what it actually holds. This is a simplification of `atmosphere/snow.f90` -- still a single *snow_thresh* for rain/snow partitioning rather than SWAP's two-temperature interpolation, and no sublimation/ET coupling. Omitting *temperature* disables snow entirely (precipitation reaches the surface unmodified).

The same *temperature* input also enables a **soil heat conduction** model (pure conduction, no convective term; thermal conductivity from a two-endpoint Johansen/Kersten interpolation between *lambda_dry* and *lambda_sat*; heat capacity from *c_solid* plus water content), solved once per day from the *previous* day's water content (a lagged, operator-split coupling with the water balance). The resulting soil temperature drives **frost hydraulic-conductivity limiting**: between *tfroststa* (full conductivity) and *tfrostend* (fully blocked, as if the pore space were ice), conductivity is scaled linearly, matching SWAP's own `rfcp` mechanism. This is a simplification of `heat/temperature.f90`'s numerical (`swcalt=2`) mode and `heat/frozencond.f90` -- see README_for_LLM.md section 2 for exactly what's simplified (no de Vries mineral-composition mixing, no convective heat transport, a Robin rather than Dirichlet top boundary, unconditionally insulated bottom boundary).

If *lai* (a daily leaf area index STRDS, dimensionless -- e.g. produced externally from satellite imagery) is given, **canopy rainfall interception** runs ahead of the top boundary too (Von Hoyningen-Hune & Braden method): a fraction of each day's rain is captured by the canopy and evaporates directly rather than reaching the soil, following `cofbb = 1 - exp(-kdif*kdir*lai)` and `interception = cofab*lai*(1 - 1/(1 + rain*cofbb/(cofab*lai)))`, reported as a new *interception* output (mm/day). This is disabled on any day/cell where snow is involved (an existing pack or precipitation falling as snow that day), matching SWAP's own `atmosphere/interception.f90` gating exactly. Omitting *lai* disables interception entirely (precipitation reaches the top boundary unmodified by this mechanism). No canopy-storage carryover between days (unlike SWAP's alternative Gash or Rutter methods, neither of which this port implements) and no irrigation term (this port has only a single precipitation input).

If *root_depth* (cm) is given together with *lai*, **root water uptake / transpiration** runs alongside the water balance (Feddes, 1978, linear reduction): total potential ET is split into transpiration and soil-evaporation demand by the same canopy-cover fraction used for interception, `frac_transp = 1 - exp(-kdif*kdir*lai)`, so the two demands never double-count the same potential-ET budget; each node within *root_depth* is extracted from with uniform density, reduced by a piecewise-linear factor of its own pressure head between *hlim1* (anoxia-stressed) through *hlim2*/*hlim3* (full uptake) to *hlim4* (wilting point), reported as a new *transpiration* output (mm/day). Uptake is also fully blocked in frozen soil (*temperature* given and soil temperature below 0 degC), matching SWAP's own frost-stress behavior. This is a simplification of `crop/rootextraction.f90` -- Feddes head-based reduction plus frost stress only, no oxygen/salinity stress beyond that, no compensated (Jong van Lier) uptake, and a uniform root density over *root_depth* rather than a time-varying, crop-grown root profile (this port has no crop calendar to derive one from). Omitting *root_depth* (or *lai*) disables root uptake entirely: all potential ET goes to (Darcy-limited) soil evaporation, as in every earlier phase. Combined with *-s* (solute transport), root uptake also removes solute mass at concentration *tscf* times the bulk soil concentration (*tscf*=1.0, the default, is uptake at full bulk concentration -- no exclusion).

The bottom boundary is either free drainage (unit gradient) or a groundwater head -- a constant *bottom_head* for the whole run, or, if *bottom_head_strds* is given, a real time-varying water table read per day like precipitation.

If *-s* is given, **solute transport** runs alongside the water balance: advection (from the day's own water fluxes) plus dispersion (molecular diffusion *ddif* and mechanical dispersivity *ldis*) plus Freundlich adsorption (`bdens*kf*(cml/cref)^frexp`; *frexp*=1, the default, is linear adsorption with retardation `1 + bdens*kf/theta`) plus, when *temperature* is also given, first-order decay (*decpot*, moisture-modulated by *rtheta*/*bexp*, temperature-modulated by *gampar* -- matching `solute.f90`'s own behavior of disabling decay entirely without temperature simulation). Infiltrating water carries solute at concentration *c_top*; any upward seepage at the bottom boundary carries *c_bottom*. This is a simplification of `solute/solute.f90` -- root uptake removes solute at *tscf* times bulk concentration when *root_depth* is also given (see above); lateral drainage solute removal is still absent (structurally zero, absent a multi-level-drainage model) -- see README_for_LLM.md section 2 for the full list of what's simplified and why.

## NOTES

Precipitation and reference ET must be supplied in mm/day; the engine itself works internally in cm/day (SWAP's native units) and the Python wrapper converts at the boundary. Output *drainage*, *runoff*, *actual_et*, *interception* and *transpiration* STRDS are in mm; *swe* is in mm; *theta* is volumetric water content (cm3/cm3, dimensionless) of the uppermost soil node; *tsoil* is deg C (no conversion) of the uppermost soil node; *cml* is mass/cm^3 (no conversion) of the uppermost soil node and *leaching* is mass/cm^2/day (no conversion) at the bottom boundary -- pick *c_top*/*c_bottom* units consistently with whatever mass unit you want *cml*/*leaching* reported in. *temperature*, *bottom_head_strds* and *lai* are read as-is, no unit conversion (deg C, cm and dimensionless respectively, matching the module's own *snow_thresh*/*bottom_head* option units).

Memory: the whole (precipitation, reference ET, output) time series is held in memory for the run's duration as `ncells x ndays` arrays -- fine for a season at field/catchment resolution, not for continental/decadal runs (see README_for_LLM.md phase table, item 5b, for the planned streaming fix).

Numerical robustness: a soil horizon whose retention curve is both close to saturation under the run's forcing/initial condition *and* has `n` close to 1 (typical of pure clays) is a known stiff case for this solver. An adaptive backtracking relaxation scheme (Phase 7a) closed the specific worked failure case found during testing (a sand-over-clay layered profile under 100 mm/day rain), but this is not a guarantee of convergence for arbitrarily extreme parameter combinations -- a cell that still fails to converge on a given day gets null output for that day only (see `n_failed_cells` in the module's warning message), and the run continues. Prefer `n` values comfortably above ~1.1 and an *h_init* that doesn't start any horizon essentially saturated as a margin of safety regardless. See README_for_LLM.md section 2 for the mechanism and the fix.

## EXAMPLE

<div class="code">

    r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
      soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
      depth=100 nz=20 bottom=free_drainage h_init=-100 \
      pondmx=0.2 rsro=0.5 rsroexp=1.0 \
      output=swap_run

</div>

This registers `swap_run_theta`, `swap_run_drainage`, `swap_run_runoff` and `swap_run_actual_et` as new space time raster datasets.

Fully map-driven parameterization (no class lookup at all):

<div class="code">

    r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
      par_thetar=thetar_map par_thetas=thetas_map par_alpha=alpha_map \
      par_n=n_map par_ksat=ksat_map par_lambda=lambda_map \
      depth=100 nz=20 output=swap_run

</div>

With a degree-day snow model and a time-varying water table:

<div class="code">

    r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
      temperature=tavg_daily snow_coef=0.3 snow_thresh=0 \
      soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
      depth=100 nz=20 bottom=fixed_head bottom_head_strds=water_table_daily \
      output=swap_run

</div>

This additionally registers `swap_run_swe` (snow water equivalent) and `swap_run_tsoil` (top-node soil temperature), and applies frost hydraulic-conductivity limiting using the default *tfroststa*/*tfrostend* (0 / -1 degC) and thermal properties (*lambda_dry*/*lambda_sat*/*c_solid*).

Canopy rainfall interception driven by a satellite-derived LAI time series:

<div class="code">

    r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
      lai=lai_daily cofab=0.25 kdif=0.6 kdir=0.75 \
      soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
      depth=100 nz=20 output=swap_run

</div>

This additionally registers `swap_run_interception` (canopy rainfall interception, mm/day).

Root water uptake / transpiration (Feddes reduction), together with interception:

<div class="code">

    r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
      lai=lai_daily root_depth=50 hlim1=-10 hlim2=-25 hlim3=-400 hlim4=-8000 \
      soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
      depth=100 nz=20 output=swap_run

</div>

This additionally registers `swap_run_transpiration` (root water uptake, mm/day) alongside `swap_run_interception`.

A layered profile: sand from 0-30cm over loam from 30-100cm:

<div class="code">

    r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
      soil_type=soil_sand,soil_loam horizon_bottom=30,100 \
      soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
      depth=100 nz=20 output=swap_run

</div>

Solute transport (e.g. a tracer or nutrient applied with irrigation):

<div class="code">

    r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
      soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
      depth=100 nz=20 -s kf=0.5 bdens=1.4 ldis=5.0 c_top=1.0 \
      output=swap_run

</div>

This additionally registers `swap_run_cml` (top-node concentration) and `swap_run_leaching` (bottom-boundary mass flux).

With nonlinear Freundlich adsorption (e.g. many pesticides and some nutrients sorb sub-linearly, *frexp*\<1):

<div class="code">

    r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
      soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
      depth=100 nz=20 -s kf=0.5 frexp=0.7 cref=1.0 bdens=1.4 ldis=5.0 c_top=1.0 \
      output=swap_run

</div>

Solute transport together with root water uptake (plant solute uptake via *tscf*):

<div class="code">

    r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
      lai=lai_daily root_depth=50 \
      soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
      depth=100 nz=20 -s kf=0.5 bdens=1.4 ldis=5.0 c_top=1.0 tscf=0.8 \
      output=swap_run

</div>

## REFERENCES

- Kroes, J.G. et al., 2017. *SWAP version 4, Theory description and user manual.* Wageningen Environmental Research, ESG Report 2780.
- Van Genuchten, M.Th., 1980. *A closed-form equation for predicting the hydraulic conductivity of unsaturated soils.* Soil Sci. Soc. Am. J. 44.
- Celia, M.A., Bouloutas, E.T. & Zarba, R.L., 1990. *A general mass-conservative numerical solution for the unsaturated flow equation.* Water Resources Research 26(7).
- Carsel, R.F. & Parrish, R.S., 1988. *Developing joint probability distributions of soil water retention characteristics.* Water Resources Research 24(5).

## SEE ALSO

*[r.hydro.hbv](r.hydro.hbv.html), [t.rast.list](t.rast.list.html), [t.create](t.create.html), [t.register](t.register.html)*

## AUTHORS

Yann Chemin

<!-- source: r.hydro.swap.md -->

# r.hydro.swap

## DESCRIPTION

*r.hydro.swap* runs a per-pixel, one-dimensional Richards-equation soil
water balance over a raster grid, driven by daily precipitation and
reference evapotranspiration space time raster datasets (STRDS), and
produces new STRDS of simulated soil moisture, drainage, runoff and actual
evapotranspiration.

It is a **Phase 1-5a port** of the SWAP 4.2.0 soil water engine
(swap.wur.nl) to C+OpenMP: the Mualem-van Genuchten retention/conductivity
model, an implicit, mass-conservative modified-Picard Richards solver
(Celia, Bouloutas & Zarba, 1990), a ponding/runoff top-boundary solve,
Darcy-limited bare-soil evaporation, a degree-day snow model, canopy
rainfall interception, Feddes-reduced root water uptake, an optional
time-varying bottom water table, optional per-horizon (vertically
layered) soil parameters, soil heat conduction with frost
hydraulic-conductivity limiting, and solute transport with linear or
Freundlich nonlinear adsorption, run independently and in parallel for
every pixel of the region. It does **not** yet include SWAP's full crop
growth model or macropore flow -- see `README_for_LLM.md` in the source
tree for the full phase plan and what each output approximates.

Each pixel is treated as an independent soil column of *nz* uniform
layers over *depth* cm. The six van Genuchten soil hydraulic parameters
(`thetar, thetas, alpha, n, ksat, lambda`) can each come from either or
both of two sources, chosen independently per parameter:

- *soil_type* (an integer class raster) plus the *soil_params* CSV table
  (columns `class,thetar,thetas,alpha,n,ksat,lambda`, `ksat` in cm/day) --
  a shared baseline for all six parameters. A ready-to-edit example table
  for the USDA textural classes (Carsel & Parrish, 1988) ships in
  `data/vg_params_example.csv`.
- a continuous per-parameter raster (*par_thetar*, *par_thetas*,
  *par_alpha*, *par_n*, *par_ksat*, *par_lambda*), which overrides the
  class lookup on a per-cell basis wherever it is not null.

Every parameter needs at least one of these two sources; mixing them is
fine and expected -- e.g. a coarse soil-class map for most parameters
with a locally surveyed *par_ksat* raster overriding just conductivity.
A pixel missing any parameter (no class match and no raster value) is
masked out of the run rather than guessed at.

The profile need not be uniform with depth: *horizon_bottom* (comma
list of depths, cm, ascending, e.g. `20,50,100`) splits it into that
many horizons -- same depths everywhere in the region, only the soil
class/parameters within each horizon vary spatially, matching how
depth-interval soil products (SoilGrids and similar) are delivered.
*soil_type*, *soil_params* and every *par_\** option then each accept
either one value (broadcast to every horizon) or one value per horizon,
comma-separated. Omit *horizon_bottom* for the default single, uniform
profile.

The top boundary condition is a prescribed flux equal to precipitation
minus reference ET times *crop_factor*, plus a **ponding/runoff solve**:
water the profile cannot absorb because its surface node is saturated
accrues to a bounded surface reservoir (*pondmx*), which spills through
SWAP's own runoff power law (*rsro*, *rsroexp*) once exceeded -- an
operator-split approximation of SWAP's coupled switching flux/head top
boundary (`boundtop.f90`), exactly mass-conservative but without the
extra infiltration drive a true positive ponding head would add. Soil
evaporation is **Darcy-limited**: matching SWAP's own `HATM = -2.75e5` cm
air-dry equilibrium head constant (`soilhydraulics.f90`), actual
evaporation is capped each day at the flux the top node's own hydraulic
conductivity can supply toward that dry-air boundary,
`Emax = K1atm * ((h0 - HATM) / disnod0 - 1)`, using the run's own
*swkmean* averaging of `K(h0)` and `K(HATM)` -- arithmetic averaging (the
default) gives a physically sensible drying-out transition, whereas
geometric/harmonic averaging incorrectly suppress evaporation even in wet
soil (dominated by the vanishingly small `K(HATM)`). This is evaluated
once per day from the start-of-day surface head, a daily-lagged
approximation; it limits bare-soil evaporation supply only.
Transpiration is a separate pathway, Feddes-limited by root water uptake
when *root_depth* is given (see below) rather than by this mechanism.

If *temperature* (a daily mean air temperature STRDS, deg C) is given, a
degree-day **snow model** runs ahead of the boundary above: precipitation
at or below *snow_thresh* accumulates as snow water equivalent instead of
reaching the surface. Rain falling while a pack already exists is
intercepted by it rather than reaching the soil directly, and drives
melt two ways: `snow_coef * max(0, tavg - snow_thresh)` cm/day
(temperature-driven), plus a **rain-on-snow enhancement** from the
sensible heat the rain carries in (SWAP's own specific-heat-of-water and
latent-heat-of-melting constants) -- a negative temperature-driven term
can partially offset a positive rain-on-snow term before the daily total
floors at zero. Liquid water is **retained** in the pack up to 7% of its
total water content; any excess **drains** out as additional same-day
melt, and a deficit correction keeps the pack's state from going
negative on a day where melt demand exceeds what it actually holds. This
is a simplification of `atmosphere/snow.f90` -- still a single
*snow_thresh* for rain/snow partitioning rather than SWAP's
two-temperature interpolation, and no sublimation/ET coupling. Omitting
*temperature* disables snow entirely (precipitation reaches the surface
unmodified).

The same *temperature* input also enables a **soil heat conduction**
model (pure conduction, no convective term; thermal conductivity from a
two-endpoint Johansen/Kersten interpolation between *lambda_dry* and
*lambda_sat*; heat capacity from *c_solid* plus water content), solved
once per day from the *previous* day's water content (a lagged,
operator-split coupling with the water balance). The resulting soil
temperature drives **frost hydraulic-conductivity limiting**: between
*tfroststa* (full conductivity) and *tfrostend* (fully blocked, as if
the pore space were ice), conductivity is scaled linearly, matching
SWAP's own `rfcp` mechanism. This is a simplification of
`heat/temperature.f90`'s numerical (`swcalt=2`) mode and
`heat/frozencond.f90` -- see README_for_LLM.md section 2 for exactly
what's simplified (no de Vries mineral-composition mixing, no
convective heat transport, a Robin rather than Dirichlet top boundary,
unconditionally insulated bottom boundary).

If *lai* (a daily leaf area index STRDS, dimensionless -- e.g. produced
externally from satellite imagery) is given, **canopy rainfall
interception** runs ahead of the top boundary too (Von Hoyningen-Hune &
Braden method): a fraction of each day's rain is captured by the canopy
and evaporates directly rather than reaching the soil, following
`cofbb = 1 - exp(-kdif*kdir*lai)` and
`interception = cofab*lai*(1 - 1/(1 + rain*cofbb/(cofab*lai)))`, reported
as a new *interception* output (mm/day). This is disabled on any day/cell
where snow is involved (an existing pack or precipitation falling as
snow that day), matching SWAP's own `atmosphere/interception.f90` gating
exactly. Omitting *lai* disables interception entirely (precipitation
reaches the top boundary unmodified by this mechanism). No canopy-storage
carryover between days (unlike SWAP's alternative Gash or Rutter
methods, neither of which this port implements) and no irrigation term
(this port has only a single precipitation input).

If *root_depth* (cm) is given together with *lai*, **root water uptake /
transpiration** runs alongside the water balance (Feddes, 1978, linear
reduction): total potential ET is split into transpiration and
soil-evaporation demand by the same canopy-cover fraction used for
interception, `frac_transp = 1 - exp(-kdif*kdir*lai)`, so the two
demands never double-count the same potential-ET budget; each node
within *root_depth* is extracted from with uniform density, reduced by a
piecewise-linear factor of its own pressure head between *hlim1*
(anoxia-stressed) through *hlim2*/*hlim3* (full uptake) to *hlim4*
(wilting point), reported as a new *transpiration* output (mm/day).
Uptake is also fully blocked in frozen soil (*temperature* given and
soil temperature below 0 degC), matching SWAP's own frost-stress
behavior. This is a simplification of `crop/rootextraction.f90` --
Feddes head-based reduction plus frost stress only, no oxygen/salinity
stress beyond that, no compensated (Jong van Lier) uptake, and a uniform
root density over *root_depth* rather than a time-varying, crop-grown
root profile (this port has no crop calendar to derive one from).
Omitting *root_depth* (or *lai*)
disables root uptake entirely: all potential ET goes to (Darcy-limited)
soil evaporation, as in every earlier phase. Combined with *-s* (solute
transport), root uptake also removes solute mass at concentration
*tscf* times the bulk soil concentration (*tscf*=1.0, the default, is
uptake at full bulk concentration -- no exclusion).

The bottom boundary is either free drainage (unit gradient) or a
groundwater head -- a constant *bottom_head* for the whole run, or, if
*bottom_head_strds* is given, a real time-varying water table read per
day like precipitation.

If *-s* is given, **solute transport** runs alongside the water balance:
advection (from the day's own water fluxes) plus dispersion (molecular
diffusion *ddif* and mechanical dispersivity *ldis*) plus Freundlich
adsorption (`bdens*kf*(cml/cref)^frexp`; *frexp*=1, the default, is
linear adsorption with retardation `1 + bdens*kf/theta`) plus, when
*temperature* is also given, first-order decay (*decpot*,
moisture-modulated by *rtheta*/*bexp*, temperature-modulated by
*gampar* -- matching `solute.f90`'s own behavior of disabling decay
entirely without temperature simulation). Infiltrating water carries
solute at concentration *c_top*; any upward seepage at the bottom
boundary carries *c_bottom*. This is a simplification of
`solute/solute.f90` -- root uptake removes solute at *tscf* times bulk
concentration when *root_depth* is also given (see above); lateral
drainage solute removal is still absent (structurally zero, absent a
multi-level-drainage model) -- see README_for_LLM.md section 2 for
the full list of what's simplified and why.

## NOTES

Precipitation and reference ET must be supplied in mm/day; the engine
itself works internally in cm/day (SWAP's native units) and the Python
wrapper converts at the boundary. Output *drainage*, *runoff*,
*actual_et*, *interception* and *transpiration* STRDS are in mm; *swe*
is in mm; *theta* is volumetric water content (cm3/cm3, dimensionless)
of the uppermost soil node; *tsoil* is deg C (no conversion) of the
uppermost soil node; *cml* is mass/cm^3 (no conversion) of the uppermost
soil node and *leaching* is mass/cm^2/day (no conversion) at the bottom
boundary -- pick *c_top*/*c_bottom* units consistently with whatever
mass unit you want *cml*/*leaching* reported in. *temperature*,
*bottom_head_strds* and *lai* are read as-is, no unit conversion (deg C,
cm and dimensionless respectively, matching the module's own
*snow_thresh*/*bottom_head* option units).

Memory: the whole (precipitation, reference ET, output) time series is
held in memory for the run's duration as `ncells x ndays` arrays -- fine
for a season at field/catchment resolution, not for continental/decadal
runs (see README_for_LLM.md phase table, item 5b, for the planned
streaming fix).

Numerical robustness: a soil horizon whose retention curve is both close
to saturation under the run's forcing/initial condition *and* has `n`
close to 1 (typical of pure clays) is a known stiff case for this
solver. An adaptive backtracking relaxation scheme (Phase 7a) closed the
specific worked failure case found during testing (a sand-over-clay
layered profile under 100 mm/day rain), but this is not a guarantee of
convergence for arbitrarily extreme parameter combinations -- a cell
that still fails to converge on a given day gets null output for that
day only (see `n_failed_cells` in the module's warning message), and
the run continues. Prefer `n` values comfortably above ~1.1 and an
`h_init` that doesn't start any horizon essentially saturated as a
margin of safety regardless. See README_for_LLM.md section 2 for the
mechanism and the fix.

## EXAMPLE

```sh
r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
  soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
  depth=100 nz=20 bottom=free_drainage h_init=-100 \
  pondmx=0.2 rsro=0.5 rsroexp=1.0 \
  output=swap_run
```

This registers `swap_run_theta`, `swap_run_drainage`, `swap_run_runoff`
and `swap_run_actual_et` as new space time raster datasets.

With a degree-day snow model and a time-varying water table:

```sh
r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
  temperature=tavg_daily snow_coef=0.3 snow_thresh=0 \
  soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
  depth=100 nz=20 bottom=fixed_head bottom_head_strds=water_table_daily \
  output=swap_run
```

This additionally registers `swap_run_swe` (snow water equivalent) and
`swap_run_tsoil` (top-node soil temperature), and applies frost
hydraulic-conductivity limiting using the default *tfroststa*/*tfrostend*
(0 / -1 degC) and thermal properties (*lambda_dry*/*lambda_sat*/
*c_solid*).

Canopy rainfall interception driven by a satellite-derived LAI time series:

```sh
r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
  lai=lai_daily cofab=0.25 kdif=0.6 kdir=0.75 \
  soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
  depth=100 nz=20 output=swap_run
```

This additionally registers `swap_run_interception` (canopy rainfall
interception, mm/day).

Root water uptake / transpiration (Feddes reduction), together with interception:

```sh
r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
  lai=lai_daily root_depth=50 hlim1=-10 hlim2=-25 hlim3=-400 hlim4=-8000 \
  soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
  depth=100 nz=20 output=swap_run
```

This additionally registers `swap_run_transpiration` (root water uptake,
mm/day) alongside `swap_run_interception`.

Fully map-driven parameterization (no class lookup at all):

```sh
r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
  par_thetar=thetar_map par_thetas=thetas_map par_alpha=alpha_map \
  par_n=n_map par_ksat=ksat_map par_lambda=lambda_map \
  depth=100 nz=20 output=swap_run
```

A layered profile: sand from 0-30cm over loam from 30-100cm:

```sh
r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
  soil_type=soil_sand,soil_loam horizon_bottom=30,100 \
  soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
  depth=100 nz=20 output=swap_run
```

Solute transport (e.g. a tracer or nutrient applied with irrigation):

```sh
r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
  soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
  depth=100 nz=20 -s kf=0.5 bdens=1.4 ldis=5.0 c_top=1.0 \
  output=swap_run
```

This additionally registers `swap_run_cml` (top-node concentration) and
`swap_run_leaching` (bottom-boundary mass flux).

With nonlinear Freundlich adsorption (e.g. many pesticides and some
nutrients sorb sub-linearly, `frexp<1`):

```sh
r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
  soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
  depth=100 nz=20 -s kf=0.5 frexp=0.7 cref=1.0 bdens=1.4 ldis=5.0 c_top=1.0 \
  output=swap_run
```

Solute transport together with root water uptake (plant solute uptake
via *tscf*):

```sh
r.hydro.swap precipitation=precip_daily reference_et=et0_daily \
  lai=lai_daily root_depth=50 \
  soil_type=soil_class soil_params=$GISBASE/etc/r.hydro.swap/data/vg_params_example.csv \
  depth=100 nz=20 -s kf=0.5 bdens=1.4 ldis=5.0 c_top=1.0 tscf=0.8 \
  output=swap_run
```

## REFERENCES

- Kroes, J.G. et al., 2017. *SWAP version 4, Theory description and user
  manual.* Wageningen Environmental Research, ESG Report 2780.
- Van Genuchten, M.Th., 1980. *A closed-form equation for predicting the
  hydraulic conductivity of unsaturated soils.* Soil Sci. Soc. Am. J. 44.
- Celia, M.A., Bouloutas, E.T. & Zarba, R.L., 1990. *A general
  mass-conservative numerical solution for the unsaturated flow equation.*
  Water Resources Research 26(7).
- Carsel, R.F. & Parrish, R.S., 1988. *Developing joint probability
  distributions of soil water retention characteristics.* Water Resources
  Research 24(5).

## SEE ALSO

*[r.hydro.hbv](r.hydro.hbv.md), [t.rast.list](t.rast.list.md),
[t.create](t.create.md), [t.register](t.register.md)*

## AUTHORS

Yann Chemin

