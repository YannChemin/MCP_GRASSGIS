<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.illumination.sunfraction*** - Time-averaged solar illumination fraction and PSR mask for any planetary body.

## KEYWORDS

[Planetary](Planetary.html), [Illumination](topic_Illumination.html), [shadow](keywords.html#shadow), [solar](keywords.html#solar), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.illumination.sunfraction**  

</div>

**p.illumination.sunfraction --help**  

<div id="synopsis">

**p.illumination.sunfraction** \[-**kc**\] **dem**=*name* **body**=*name* \[**nsteps**=*integer*\] \[**window_days**=*float*\] \[**min_elevation**=*float*\] \[**prefix**=*string*\] \[**sunmask_module**=*string*\] \[**scan_res**=*float*\] \[**ephemeris**=*string*\] \[**start_epoch**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-k**  
Keep all per-timestep mask maps (warning: many maps)

**-c**  
Force the chunked subprocess path (disable in-RAM ctypes fast path)

**--help**  
Print usage summary

**--verbose**  
Verbose module output

**--quiet**  
Quiet module output

**--ui**  
Force launching GUI dialog

</div>

<div id="parameters">

### Parameters:

**dem**=*name* **\[required\]**  
Input DEM raster (metres)

Name of input raster map

**body**=*name* **\[required\]**  
Body descriptor JSON file

Name of input file

**nsteps**=*integer*  
Number of time steps to simulate

Divides nutation cycle (or \`window_days\` when set): 36 for quick tests, 360 for production.

Default: *36*

**window_days**=*float*  
Sample only over a window of this many days starting at start_epoch

0 (default) means sample across the body's full nutation cycle, the conventional long-term illumination integration. Set to a positive value to model a short mission window (e.g. 6.5 for an Artemis-style 6.5-day surface stay); the \`nsteps\` samples are then spread evenly across that window only.

Default: *0*

**min_elevation**=*float*  
Minimum solar elevation angle to count as illuminated (degrees)

Default: *0.0*

**prefix**=*string*  
Output map name prefix

Default: *illum*

**sunmask_module**=*string*  
Shadow-mask module to call (r.sunmask or p.sunmask)

Use p.sunmask for OpenMP+OpenCL acceleration (recommended).

Default: *p.sunmask*

**scan_res**=*float*  
Resolution for shadow computation in metres (0 = native DEM resolution)

Coarsen to e.g. 30 or 100 m to speed up per-step shadow maps and match published methodology resolutions.

Default: *0*

**ephemeris**=*string*  
Sub-solar point model

auto = SPICE if configured, else Meeus (Moon), else analytic; spice = force SPICE (needs p.spice.config); meeus = force Meeus (Moon only); analytic = force toy model.

Options: *auto, spice, meeus, analytic*

Default: *auto*

**start_epoch**=*string*  
UTC start epoch for the real ephemeris (ISO-8601, e.g. 2028-01-01T00:00:00)

Only used when ephemeris=auto/meeus. Defaults to body JSON 'start_epoch' or J2000.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#methodology-(turchinskaya-&amp;-slyuta-2024)" class="toc">Methodology (Turchinskaya &amp; Slyuta 2024)</a>
  - <a href="#solar-elevation-formula" class="toc">Solar elevation formula</a>
  - <a href="#engineering-criterion-(turchinskaya-&amp;-slyuta-2024)" class="toc">Engineering criterion (Turchinskaya &amp; Slyuta 2024)</a>
  - <a href="#ephemeris-cascade-(since-v0.6.4)" class="toc">Ephemeris cascade (since v0.6.4)</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#output-maps" class="toc">OUTPUT MAPS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#quick-test-run-(36-time-steps-over-nutation-cycle)" class="toc">Quick test run (36 time steps over nutation cycle)</a>
  - <a href="#production-run-(360-time-steps,-high-resolution)" class="toc">Production run (360 time steps, high resolution)</a>
  - <a href="#article-grade-run-with-coarsened-dem-(turchinskaya-&amp;-slyuta-2024-methodology)" class="toc">Article-grade run with coarsened DEM (Turchinskaya &amp; Slyuta 2024 methodology)</a>
  - <a href="#evaluate-luna-27-engineering-constraint-(≥35%-illumination)" class="toc">Evaluate Luna-27 engineering constraint (≥35% illumination)</a>
  - <a href="#permanent-shadowed-region-(psr)-analysis" class="toc">Permanent Shadowed Region (PSR) analysis</a>
  - <a href="#compare-accuracy-vs.-computation-time-(nsteps-trade-off)" class="toc">Compare accuracy vs. computation time (nsteps trade-off)</a>
  - <a href="#minimum-solar-elevation-criterion" class="toc">Minimum solar elevation criterion</a>
- <a href="#performance-and-hardware-tuning" class="toc">PERFORMANCE AND HARDWARE TUNING</a>
  - <a href="#choosing-the-back-end" class="toc">Choosing the back-end</a>
  - <a href="#measured-per-step-cost-(x-s/step-line)" class="toc">Measured per-step cost (<code>X s/step</code> line)</a>
  - <a href="#hardware-tuned-recipes" class="toc">Hardware-tuned recipes</a>
  - <a href="#when-the-in-ram-path-is-automatically-declined" class="toc">When the in-RAM path is automatically declined</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.illumination.sunfraction** computes the time-averaged solar illumination fraction and permanently shadowed region (PSR) mask for any planetary body over a complete nutation/orbital cycle.

### <span id="methodology-(turchinskaya-&-slyuta-2024)">Methodology (Turchinskaya & Slyuta 2024)</span>

The simulation follows Turchinskaya & Slyuta (2024), who used a 1-hour timestep over the full lunar nutation cycle (~18.6 years):

1.  The nutation cycle is divided into `nsteps` equally-spaced time steps.
2.  At each step the sub-solar position (latitude, longitude) is computed from the body's orbital and rotational parameters.
3.  Solar elevation and azimuth at the region centre are computed analytically from the sub-solar position and the region's geographic coordinates. An analytic inverse polar stereographic formula is applied for polar projected CRS (where projected coordinates are in metres, not degrees).
4.  The shadow mask is computed by `sunmask_module` (*p.sunmask* by default, using OpenMP+OpenCL acceleration).
5.  All per-step masks are averaged with *r.series method=average* to produce the illumination fraction.

### <span id="solar-elevation-formula">Solar elevation formula</span>

For a pixel at geographic coordinates (φ, λ) and sub-solar point (φs, λs):

<div class="code">

    cos(z) = sin(φ)sin(φs) + cos(φ)cos(φs)cos(λ − λs)
    elevation = 90° − z
    azimuth = atan2(sin(λ − λs), cos(φ)tan(φs) − sin(φ)cos(λ − λs))

</div>

### <span id="engineering-criterion-(turchinskaya-&-slyuta-2024)">Engineering criterion (Turchinskaya & Slyuta 2024)</span>

Luna-27 requires illumination \> 35% over the full nutation cycle. Candidate sites №1 and №2 reach 55–56% average illumination.

### <span id="ephemeris-cascade-(since-v0.6.4)">Ephemeris cascade (since v0.6.4)</span>

The sub-solar position is computed via a three-tier cascade with the `ephemeris=` option:

1.  **`spice`** — NAIF SPICE (planetary-cspice + a configured mapset meta-kernel via `p.spice.config`). Arcsecond-class accuracy for any body whose ephemeris kernels are loaded. Forced with `ephemeris=spice`; falls back to Meeus if SPICE is not configured under `ephemeris=auto`.

2.  **`meeus`** — Self-contained analytic ephemeris (no external kernels). For the Moon this is the full Meeus chapter 25+47+53 libration model (~0.003° latitude). For every other body it is a J2000-anchored seasonal model with body-specific Ls calibrations (~0.1° latitude). Default under `ephemeris=auto` when SPICE is unavailable. The body's J2000 solar longitude is read from `body['ls_at_j2000_deg']` if present, else from `p_lib._LS_AT_J2000` (Mercury / Venus / Earth / Moon / Mars / Ceres / Jupiter / Saturn / Uranus / Neptune / Pluto and the Galilean and Saturnian tidally-locked moons).

3.  **`analytic`** — Legacy single-sine toy model (kept as a back-compat alias). Only invoked when `ephemeris=analytic` is forced; not recommended (had a phase-zero bug at non-Moon bodies that put the sub-solar latitude near 0° regardless of epoch, breaking high-latitude landing-zone illumination).

The catalyst for the v0.6.4 rewrite was the Enceladus south-polar terrain run at southern summer (2032-01-01) failing with "Sun never above min_elevation at region centre": the toy ephemeris gave sub-solar latitudes that never reached the obliquity-driven ±26.7° required to illuminate the south pole. The Meeus path now correctly returns sub-solar latitude \$-26.55°\$ at the 2032 southern solstice, and the SPT pipeline completes 24/24 illumination steps.

## <span id="parameters">PARAMETERS</span>

| Parameter        | Default     | Description                                                                                                                                                                                                                                                                      |
|------------------|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `dem`            | *required*  | Input DEM raster (metres)                                                                                                                                                                                                                                                        |
| `body`           | *required*  | Body descriptor JSON                                                                                                                                                                                                                                                             |
| `nsteps`         | 36          | Time steps; 36 for tests, 360 for production, 1000+ to match Turchinskaya & Slyuta 2024 (≈1-h resolution over 18.6-yr nutation cycle)                                                                                                                                            |
| `min_elevation`  | 0.0         | Minimum solar elevation to count as illuminated (degrees)                                                                                                                                                                                                                        |
| `scan_res`       | 0           | Resolution in metres for shadow computation. 0 = native DEM resolution. Set to e.g. 30 to coarsen the DEM before per-step shadow casting — speeds up the loop by orders of magnitude and matches the article's working resolution. The computational region is restored on exit. |
| `prefix`         | `illum`     | Output map name prefix                                                                                                                                                                                                                                                           |
| `sunmask_module` | `p.sunmask` | Shadow-mask module to call                                                                                                                                                                                                                                                       |

## <span id="flags">FLAGS</span>

| Flag | Description                 |
|------|-----------------------------|
| `-k` | Keep per-timestep mask maps |

## <span id="output-maps">OUTPUT MAPS</span>

| Map                 | Description                       |
|---------------------|-----------------------------------|
| `<prefix>_fraction` | Illumination fraction \[0–1\]     |
| `<prefix>_psr_mask` | PSR mask (1=permanently shadowed) |

## <span id="examples">EXAMPLES</span>

### <span id="quick-test-run-(36-time-steps-over-nutation-cycle)">Quick test run (36 time steps over nutation cycle)</span>

<div class="code">

    # Fast preview: 36 steps ≈ 6 months per step, total ~18.6 years
    p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
                               nsteps=36 prefix=illum_quick

    # View results
    r.univar map=illum_quick_fraction
    r.univar map=illum_quick_psr_mask

    # Display illumination fraction (0=dark, 1=always lit)
    r.colors map=illum_quick_fraction color=viridis
    d.mon start=wx
    d.rast map=illum_quick_fraction

</div>

### <span id="production-run-(360-time-steps,-high-resolution)">Production run (360 time steps, high resolution)</span>

<div class="code">

    # Production: 360 steps ≈ 18.6 days per step, ~18.6 year full cycle
    # Takes ~6–12 hours on typical hardware (GPU recommended)
    p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
                               nsteps=360 prefix=illum_prod

    # Summary statistics
    r.univar map=illum_prod_fraction
    r.stats illum_prod_fraction columns=3

</div>

### <span id="article-grade-run-with-coarsened-dem-(turchinskaya-&-slyuta-2024-methodology)">Article-grade run with coarsened DEM (Turchinskaya & Slyuta 2024 methodology)</span>

The article uses 1-h timesteps (≈163 000 samples) over the full nutation cycle at 30 m working resolution. A practical approximation:

<div class="code">

    # 1000 steps ≈ 6.8 days per step, DEM coarsened to 30 m for speed.
    # Result is comparable to the article's reported illumination fractions
    # while completing in tens of minutes instead of days.
    p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
                               nsteps=1000 scan_res=30 prefix=illum_art

</div>

`scan_res=30` triggers a temporary `g.region res=30` plus DEM resampling (`r.resamp.stats method=average`); both are reverted on exit. The output maps inherit the *original* region — they are computed at 30 m but kept in the active region's resolution context for downstream MCDM/ranking.

### <span id="evaluate-luna-27-engineering-constraint-(≥35%-illumination)">Evaluate Luna-27 engineering constraint (≥35% illumination)</span>

<div class="code">

    # Run high-resolution illumination
    p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
                               nsteps=360 prefix=illum

    # Create binary compliance mask (1 = meets ≥35% requirement)
    r.mapcalc "illum_meets_requirement = if(illum_fraction >= 0.35, 1, 0)"

    # Find candidate regions
    r.univar map=illum_meets_requirement
    r.stats -c illum_meets_requirement

</div>

### <span id="permanent-shadowed-region-(psr)-analysis">Permanent Shadowed Region (PSR) analysis</span>

<div class="code">

    # Identify areas never receiving sunlight
    p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
                               nsteps=360 prefix=illum

    # PSR mask: 1 = permanently shadowed
    r.univar map=illum_psr_mask

    # Calculate PSR area (assuming 5m resolution, units are km²)
    r.stats -c illum_psr_mask
    # PSR_area_km² = N_pixels * 25 / 1e6

</div>

### <span id="compare-accuracy-vs.-computation-time-(nsteps-trade-off)">Compare accuracy vs. computation time (nsteps trade-off)</span>

<div class="code">

    # Quick (36 steps): 15–30 min, lower accuracy
    time p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
         nsteps=36 prefix=illum_36

    # Production (360 steps): 6–12 hours, high accuracy
    time p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
         nsteps=360 prefix=illum_360

    # Compare results
    r.univar map=illum_36_fraction
    r.univar map=illum_360_fraction

</div>

### <span id="minimum-solar-elevation-criterion">Minimum solar elevation criterion</span>

<div class="code">

    # Default (0°): all sunlit time
    p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
                               nsteps=360 prefix=illum_0deg min_elevation=0.0

    # Strict (5°): only higher elevation angles
    p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
                               nsteps=360 prefix=illum_5deg min_elevation=5.0

    # Compare: illum_5deg_fraction ≤ illum_0deg_fraction everywhere
    r.univar map=illum_0deg_fraction
    r.univar map=illum_5deg_fraction

</div>

## <span id="performance-and-hardware-tuning">PERFORMANCE AND HARDWARE TUNING</span>

The module has three back-ends, picked automatically in this order:

1.  **In-RAM + GPU (OpenCL)** — DEM uploaded to the GPU once, one kernel launch per time step, mask streamed back. Fastest by an order of magnitude when a GPU is available.
2.  **In-RAM + CPU/OpenMP** — DEM kept in a NumPy buffer, shadow cast via `libpsunmask.so` (`psunmask_cast`) per step. No per-step process fork or GRASS raster I/O.
3.  **Chunked subprocess** — original path: per step, fork `p.sunmask` (or `r.sunmask`), write the mask as a GRASS raster, then aggregate with `r.series`. Always available; selected when libpsunmask is missing or `-c` is passed.

The first two paths require `libpsunmask.so` (shipped by the `p-landing-grass` deb at `/usr/local/lib/libpsunmask.so`). The GPU back-end additionally requires an OpenCL ICD for the device (e.g. `nvidia-opencl-icd` for NVIDIA, plus a working kernel module).

### <span id="choosing-the-back-end">Choosing the back-end</span>

| Env var / flag                            | Effect                                                                                              |
|-------------------------------------------|-----------------------------------------------------------------------------------------------------|
| `SUNMASK_BACKEND=auto` *(default)*        | Try GPU; fall back to CPU/OpenMP if unavailable.                                                    |
| `SUNMASK_BACKEND=gpu`                     | Demand GPU; fail loudly if init fails. Useful for catching ICD/driver problems.                     |
| `SUNMASK_BACKEND=cpu`                     | Force CPU/OpenMP (hides any OpenCL ICDs for this run).                                              |
| `-c` flag                                 | Force the legacy chunked subprocess path; bypasses libpsunmask entirely.                            |
| `OMP_NUM_THREADS=N`                       | CPU thread count for `p.sunmask` / `psunmask_cast`. Match physical cores, **not** SMT logical CPUs. |
| `OMP_PROC_BIND=true OMP_PLACES="{0:N:1}"` | Pin to specific cores — useful on multi-CCD AMD CPUs to keep the working set on one cache domain.   |
| `LIBPSUNMASK=/path/to/libpsunmask.so`     | Override library lookup.                                                                            |

The module logs the in-RAM probe and the resulting backend at start-up:

<div class="code">

    In-RAM fast path: ~600 MB working set, 30797 MB available (backend pref=auto).
    Loading DEM into RAM (250 MB)…
    GPU backend active: Quadro P1000 (3.9 GiB VRAM, 1007 MiB max alloc)
    Simulating 1000 steps over 6793.7 days (dt=6.79 d/step, in-RAM)…
    ... Steps with sun above horizon: 540/1000. (in-RAM, 12345.6 s, 22.86 s/step)

</div>

### <span id="measured-per-step-cost-(x-s/step-line)">Measured per-step cost (`X s/step` line)</span>

Numbers below are on the Luna-27 polar sector (~62.5 M cells at 30 m, ~3.9 M cells at 120 m) over 200 timesteps. Use them to size a planned run on your own hardware before committing the publication-grade job.

| Hardware                              | scan_res | Back-end                            | s / contributing step | Illumination wall time |
|---------------------------------------|----------|-------------------------------------|-----------------------|------------------------|
| Intel i7-1165G7, 4 cores, 16 GB       | 120 m    | CPU/OpenMP (chunked, 8 OMP threads) | 3.5                   | ~12 min                |
| Intel i7-1165G7, 4 cores, 16 GB       | 120 m    | CPU/OpenMP (in-RAM, 8 OMP threads)  | 5.8                   | ~15 min                |
| AMD Ryzen 3950X, 16 cores, 32 GB      | 120 m    | CPU/OpenMP (in-RAM, 16 threads)     | 24                    | ~43 min                |
| AMD Ryzen 3950X + Quadro P1000 (4 GB) | 120 m    | GPU (OpenCL)                        | **0.34**              | **~0:40**              |

The GPU path is ~70× faster than 16 CPU threads on this AMD; the CPU result is bandwidth-limited because shadow casting is memory-bandwidth-bound and two CCDs contend on dual-channel DDR4.

### <span id="hardware-tuned-recipes">Hardware-tuned recipes</span>

Laptop (4 cores, no GPU) — chunked or in-RAM CPU is equivalent:

<div class="code">

    p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
        nsteps=200 scan_res=120 prefix=illum

</div>

Workstation with NVIDIA GPU (auto-pick GPU):

<div class="code">

    SUNMASK_BACKEND=gpu \
    p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
        nsteps=1000 scan_res=30 prefix=illum

</div>

Multi-CCD server, CPU-only (pin to one CCD to avoid cross-die memory traffic):

<div class="code">

    OMP_NUM_THREADS=8 OMP_PROC_BIND=true OMP_PLACES="{0:8:1}" \
    SUNMASK_BACKEND=cpu \
    p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
        nsteps=1000 scan_res=30 prefix=illum

</div>

Diagnose the GPU path (refuse to silently fall back):

<div class="code">

    SUNMASK_BACKEND=gpu \
    p.illumination.sunfraction dem=lola_5m body=bodies/moon.json \
        nsteps=10 scan_res=120 prefix=test
    # If GPU init fails the run aborts with the precise OpenCL error.

</div>

### <span id="when-the-in-ram-path-is-automatically-declined">When the in-RAM path is automatically declined</span>

The module computes the working-set size (`9 B/cell` heuristic) and skips the in-RAM path if `MemAvailable < 1.5 × working set`. The chunked subprocess path is then used. To force the chunked path regardless, pass `-c`. To override the heuristic, free RAM or override the DEM resolution via `scan_res`.

## <span id="notes">NOTES</span>

For the Moon, the full nutation cycle is 18.61 years; `nsteps=8766` (one step per hour) reproduces the Turchinskaya & Slyuta (2024) benchmark. Use `nsteps=360` for a quick preview at 1° orbital resolution. The output PSR mask is 1 where the illumination fraction equals zero (permanently shadowed region) and 0 elsewhere.

## <span id="see-also">SEE ALSO</span>

*[p.sunmask](p.sunmask.html), [p.illumination.shadow](p.illumination.shadow.html), [r.sunmask](https://grass.osgeo.org/grass-stable/manuals/r.sunmask.html), [r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html)*

## <span id="references">REFERENCES</span>

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:10.1016/j.actaastro.2024.06.011 *(1-h timestep, full nutation-cycle simulation, illumination methodology)*
- Noda, H. et al. (2008) Illumination conditions at the lunar polar regions by KAGUYA (SELENE) laser altimeter. *Geophysical Research Letters* 35, L24203.

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.illumination.sunfraction source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.illumination.sunfraction) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.illumination.sunfraction))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
