# t.oil.drift

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/t.oil.drift`
> **Language**: make, python. Entry point: `t.oil.drift.py`.
> **Status**: local source; not necessarily published online.

Lagrangian drift of surface oil driven by current and wind space-time raster datasets, forwards or backwards in time, on a CPU or an OpenCL GPU.

## Interface (from parser directives / C definitions)

Flags:

- `-b` Integrate backwards in time from start (source search); particles meeting land stay at sea
- `-n` Prepare the run directory (forcing, land mask, particles, run.txt) without running the engine; needs rundir
- `-s` Count stranded particles in the density maps as well

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| current_u |  |  |  |  | Eastward surface current (m/s) |
| current_v |  |  |  |  | Northward surface current (m/s) |
| wind_u |  |  |  |  | Eastward 10 m wind (m/s) |
| wind_v |  |  |  |  | Northward 10 m wind (m/s) |
| seed |  |  |  |  | Initial slick: areas (particles placed at random inside) or points (particles shared among them) |
| land |  | no |  |  | Land mask (non-zero and non-null cells are land); without it particles never strand |
| land_resolution | double | no |  | 100 | Cell size of the land mask in map units (finer than the forcing grid, for the coast) |
| start | string | yes |  |  | Release time (UTC), YYYY-MM-DD HH:MM |
| release_end | string | no |  |  | End of a continuous release (UTC), YYYY-MM-DD HH:MM; particles are released uniformly from start to release_end |
| duration | double | yes |  |  | Simulated time in hours, counted from start (backwards with -b) |
| particles | integer | no |  | 20000 | Number of particles |
| step | double | no |  | 600 | Time step in seconds |
| forcing_step | double | no |  | 3 | Interval in hours of the forcing fields handed to the engine (linear in time between input maps) |
| output_step | double | no |  | 3 | Interval in hours between density maps |
| windage | double | no |  | 0.03 | Fraction of the 10 m wind added to the current (0.03 is the usual oil value) |
| windage_spread | double | no |  | 0.0 | Half width of a uniform per-particle spread of the windage (ensemble) |
| deflection | double | no |  | 0 | Clockwise deflection of the wind drift from the wind direction, degrees |
| diffusivity | double | no |  | 10 | Horizontal diffusivity of the random walk (m2/s) |
| current_scale | double | no |  | 1.0 | Factor applied to the current (calibration) |
| u,v | double | no | yes |  | Velocity added to the drift (m/s), for example the residual between observed and modelled slick displacement |
| bias_time | string | no |  |  | Time of the last observation (UTC); after it the bias decays exponentially |
| bias_decay | double | no |  | 48 | e-folding time of the bias after bias_time, hours |
| seed_number | integer | no |  | 1 | Random seed |
| output |  | no |  |  | Output STRDS of particle density (particles per cell, on the current region) |
| particles_output |  | no |  |  | Output points: final particle positions with state, release and stranding times |
| backend | string | no |  | opencl | Particle engine backend |
| host | string | no |  |  | Remote host (user@host) to run driftcl on over ssh, for a remote GPU |
| driftcl | string | no |  | driftcl | driftcl executable (on the remote host with host=) |
| rundir |  | no |  |  | Keep the engine run directory here (forcing, particles, outputs) for reuse |

## Source map

- `t.oil.drift.py`: `cleanup@243`, `parse_time@250`, `strds_maps@259`, `fill_nan@312`, `seed_points@327`, `run_engine@371`, `main@399`
- `tests/conftest.py`: `tod@31`
- `tests/drift_test.py`: `test_parse_time@16`, `fake_series@22`, `test_series_linear_in_time@31`, `test_series_outside_fails@39`, `test_fill_nan@50`, `test_run_engine_uniform_current@59`

## Documentation found in the project

<!-- source: t.oil.drift.html -->

## DESCRIPTION

*t.oil.drift* computes the drift of surface oil, or of any floating material, with a Lagrangian particle model driven by space-time raster datasets (STRDS) of surface current and 10 m wind. It runs forwards in time (where will the slick go, and when does it reach the coast) or backwards (where did it come from).

Each particle moves with the surface current plus a fraction of the wind (the **windage**, 3% by default for oil), optionally deflected clockwise by **deflection** degrees, plus a random walk of horizontal **diffusivity** K:

dx = (u_current + windage · R(deflection) · u_wind) dt + sqrt(2 K \|dt\|) N(0, 1)

The deterministic part is integrated with a second-order Runge-Kutta (midpoint) scheme. Currents and winds are interpolated bilinearly in space and linearly in time.

The particle engine is *driftcl*, a C library with an OpenCL 1.1 GPU backend and a bit-matched C reference backend (the same counter-based random numbers on both, so a GPU run reproduces a CPU run to float rounding). With **host**, the run directory is copied to a remote machine over ssh, run there (for example on a GPU server), and copied back.

### Inputs

- **current_u**, **current_v**, **wind_u**, **wind_v**: STRDS in m/s, for example from *t.in.hycom* (currents) and *t.in.ecmwf* or *t.in.era5* (winds; ECMWF IFS also provides ocean currents, *sve* and *svn*). They may have different time steps; each is read on the current region and interpolated in time onto a common axis every **forcing_step** hours. Missing cells (land in an ocean model) take the value of the nearest valid cell.
- **seed**: the initial slick. With areas, **particles** points are drawn at random inside them (with *v.random*); with points, particles are shared among them.
- **land** (optional): a land mask. It is read on the region extent at **land_resolution** (100 m by default, finer than the forcing grid, so that coasts and harbours are resolved). A particle that would step onto land strands at its last sea position (forwards); backwards, it stays at sea.

### Release

All particles are released at **start**, or, with **release_end**, uniformly between **start** and **release_end**: a continuous leak from a point or an area.

### Observation constraint

**current_scale** multiplies the current and **bias** adds a constant velocity. Both serve to fold satellite observations into a forecast: when two observations of the same slick give a displacement that the forcing does not reproduce, the residual velocity (observed minus modelled) is passed as **bias**, and decays after the last observation (**bias_time**) with an e-folding time of **bias_decay** hours.

### Outputs

- **output**: a STRDS of particle counts per cell of the current region every **output_step** hours (active particles; with **-s**, stranded ones too).
- **particles_output**: the final particle positions, with their state (active, stranded, outside the region, waiting), release time, windage and stranding time.
- **rundir**: keeps the engine directory (forcing, particles, raw outputs). With **-n**, the directory is prepared and not run: batches of experiments can then reuse the same forcing with *driftcl*.

## NOTES

The region sets the forcing grid and the density grid; it must have square cells in a projected (metric) CRS. A cell of 0.5 to 1 km suits ocean model currents at 1/12 degree.

The time step (**step**, 600 s by default) should keep the particle displacement per step below the forcing cell size.

The windage of 3% of the 10 m wind (with no deflection) is the usual value for fresh oil when the currents do not include wave-induced Stokes drift (HYCOM and the ECMWF ocean currents do not). Values of 2.5 to 4% are common; **windage_spread** runs them all at once.

## EXAMPLES

Forecast from an observed slick polygon with HYCOM currents and ECMWF winds, on a remote GPU:

<div id="cb1" class="sourceCode">

``` sourceCode
g.region n=2965000 s=2745000 w=200000 e=500000 res=1000
t.oil.drift current_u=hycom_u current_v=hycom_v \
    wind_u=ifs_10u wind_v=ifs_10v seed=slick_20261021 land=land \
    start="2026-10-21 02:14" duration=120 particles=50000 \
    windage=0.03 windage_spread=0.01 diffusivity=10 \
    output=drift_fc particles_output=drift_fc_final \
    host=yann@10.42.0.89 driftcl=dev/driftcl/build/driftcl
t.rast.list drift_fc
```

</div>

Backtracking from the same slick for 72 hours:

<div id="cb2" class="sourceCode">

``` sourceCode
t.oil.drift -b current_u=hycom_u current_v=hycom_v \
    wind_u=ifs_10u wind_v=ifs_10v seed=slick_20261021 land=land \
    start="2026-10-21 02:14" duration=72 output=drift_back
```

</div>

## SEE ALSO

*[t.in.ecmwf](t.in.ecmwf.md), [t.in.era5](t.in.era5.md), [t.in.hycom](t.in.hycom.md), [t.rast.list](https://grass.osgeo.org/grass-stable/manuals/t.rast.list.html), [v.random](https://grass.osgeo.org/grass-stable/manuals/v.random.html)*

## REFERENCES

- Dagestad, K.-F. et al. (2018). OpenDrift v1.0: a generic framework for trajectory modelling. *Geoscientific Model Development* 11, 1405-1420.
- Salmon, J. K. et al. (2011). Parallel random numbers: as easy as 1, 2, 3. *SC'11* (Philox generator).

## AUTHORS

Yann Chemin

<!-- source: t.oil.drift.md -->

## DESCRIPTION

*t.oil.drift* computes the drift of surface oil, or of any floating
material, with a Lagrangian particle model driven by space-time raster
datasets (STRDS) of surface current and 10 m wind. It runs forwards in
time (where will the slick go, and when does it reach the coast) or
backwards (where did it come from).

Each particle moves with the surface current plus a fraction of the
wind (the **windage**, 3% by default for oil), optionally deflected
clockwise by **deflection** degrees, plus a random walk of horizontal
**diffusivity** K:

dx = (u_current + windage · R(deflection) · u_wind) dt + sqrt(2 K |dt|) N(0, 1)

The deterministic part is integrated with a second-order Runge-Kutta
(midpoint) scheme. Currents and winds are interpolated bilinearly in
space and linearly in time.

The particle engine is *driftcl*, a C library with an OpenCL 1.1 GPU
backend and a bit-matched C reference backend (the same counter-based
random numbers on both, so a GPU run reproduces a CPU run to float
rounding). With **host**, the run directory is copied to a remote
machine over ssh, run there (for example on a GPU server), and copied
back.

### Inputs

- **current_u**, **current_v**, **wind_u**, **wind_v**: STRDS in m/s,
  for example from *t.in.hycom* (currents) and *t.in.ecmwf* or
  *t.in.era5* (winds; ECMWF IFS also provides ocean currents, *sve* and
  *svn*). They may have different time steps; each is read on the
  current region and interpolated in time onto a common axis every
  **forcing_step** hours. Missing cells (land in an ocean model) take
  the value of the nearest valid cell.
- **seed**: the initial slick. With areas, **particles** points are
  drawn at random inside them (with *v.random*); with points, particles
  are shared among them.
- **land** (optional): a land mask. It is read on the region extent at
  **land_resolution** (100 m by default, finer than the forcing grid, so
  that coasts and harbours are resolved). A particle that would step
  onto land strands at its last sea position (forwards); backwards, it
  stays at sea.

### Release

All particles are released at **start**, or, with **release_end**,
uniformly between **start** and **release_end**: a continuous leak from
a point or an area.

### Observation constraint

**current_scale** multiplies the current and **bias** adds a constant
velocity. Both serve to fold satellite observations into a forecast:
when two observations of the same slick give a displacement that the
forcing does not reproduce, the residual velocity (observed minus
modelled) is passed as **bias**, and decays after the last observation
(**bias_time**) with an e-folding time of **bias_decay** hours.

### Outputs

- **output**: a STRDS of particle counts per cell of the current
  region every **output_step** hours (active particles; with **-s**,
  stranded ones too).
- **particles_output**: the final particle positions, with their state
  (active, stranded, outside the region, waiting), release time,
  windage and stranding time.
- **rundir**: keeps the engine directory (forcing, particles, raw
  outputs). With **-n**, the directory is prepared and not run: batches
  of experiments can then reuse the same forcing with *driftcl*.

## NOTES

The region sets the forcing grid and the density grid; it must have
square cells in a projected (metric) CRS. A cell of 0.5 to 1 km suits
ocean model currents at 1/12 degree.

The time step (**step**, 600 s by default) should keep the particle
displacement per step below the forcing cell size.

The windage of 3% of the 10 m wind (with no deflection) is the usual
value for fresh oil when the currents do not include wave-induced Stokes
drift (HYCOM and the ECMWF ocean currents do not). Values of 2.5 to 4%
are common; **windage_spread** runs them all at once.

## EXAMPLES

Forecast from an observed slick polygon with HYCOM currents and ECMWF
winds, on a remote GPU:

```sh
g.region n=2965000 s=2745000 w=200000 e=500000 res=1000
t.oil.drift current_u=hycom_u current_v=hycom_v \
    wind_u=ifs_10u wind_v=ifs_10v seed=slick_20261021 land=land \
    start="2026-10-21 02:14" duration=120 particles=50000 \
    windage=0.03 windage_spread=0.01 diffusivity=10 \
    output=drift_fc particles_output=drift_fc_final \
    host=yann@10.42.0.89 driftcl=dev/driftcl/build/driftcl
t.rast.list drift_fc
```

Backtracking from the same slick for 72 hours:

```sh
t.oil.drift -b current_u=hycom_u current_v=hycom_v \
    wind_u=ifs_10u wind_v=ifs_10v seed=slick_20261021 land=land \
    start="2026-10-21 02:14" duration=72 output=drift_back
```

## SEE ALSO

*[t.in.ecmwf](t.in.ecmwf.md),
[t.in.era5](t.in.era5.md),
[t.in.hycom](t.in.hycom.md),
[t.rast.list](https://grass.osgeo.org/grass-stable/manuals/t.rast.list.html),
[v.random](https://grass.osgeo.org/grass-stable/manuals/v.random.html)*

## REFERENCES

- Dagestad, K.-F. et al. (2018). OpenDrift v1.0: a generic framework
  for trajectory modelling. *Geoscientific Model Development* 11,
  1405-1420.
- Salmon, J. K. et al. (2011). Parallel random numbers: as easy as
  1, 2, 3. *SC'11* (Philox generator).

## AUTHORS

Yann Chemin

