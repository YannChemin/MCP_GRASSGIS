<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.visibility.earth*** - Earth/relay visibility fraction over a full planetary cycle.

## KEYWORDS

[Planetary](Planetary.html), [Visibility](topic_Visibility.html), [communication](keywords.html#communication), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.visibility.earth**  

</div>

**p.visibility.earth --help**  

<div id="synopsis">

**p.visibility.earth** **dem**=*name* **body**=*name* \[**nsteps**=*integer*\] \[**window_days**=*float*\] \[**min_elevation**=*float*\] \[**horizon_step**=*float*\] \[**scan_res**=*float*\] \[**ephemeris**=*string*\] \[**start_epoch**=*string*\] \[**prefix**=*string*\] \[**nprocs**=*integer*\] \[**memory**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

Default: *36*

**window_days**=*float*  
Sample only over a window of this many days starting at start_epoch

0 (default) means sample across the body's full nutation cycle, the conventional long-term Earth-visibility integration. Set to a positive value to model a short mission window (e.g. 6.5 for an Artemis-style 6.5-day surface stay); the \`nsteps\` samples are then spread evenly across that window only.

Default: *0*

**min_elevation**=*float*  
Minimum Earth elevation angle above local horizon (degrees)

Default: *3.0*

**horizon_step**=*float*  
Angular step for pre-computing horizon angles (degrees)

Default: *22.5*

**scan_res**=*float*  
Resolution for horizon computation in metres (0 = native DEM resolution)

Coarsen to e.g. 30 or 100 m to speed up r.horizon and match published methodology resolutions.

Default: *0*

**ephemeris**=*string*  
Sub-Earth point model

auto = SPICE if configured, else Meeus libration (Moon), else analytic; spice = force SPICE (needs p.spice.config); meeus = force Meeus (Moon only); analytic = force toy model.

Options: *auto, spice, meeus, analytic*

Default: *auto*

**start_epoch**=*string*  
UTC start epoch for the real ephemeris (ISO-8601, e.g. 2028-01-01T00:00:00)

Only used when ephemeris=auto/meeus. Defaults to body JSON 'start_epoch' or J2000.

**prefix**=*string*  
Output map name prefix

Default: *earth_vis*

**nprocs**=*integer*  
OpenMP threads for r.horizon (parallelises the azimuth precompute)

Default: *1*

**memory**=*integer*  
r.horizon row-cache size in MB

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#methodology-(turchinskaya-&amp;-slyuta-2024)" class="toc">Methodology (Turchinskaya &amp; Slyuta 2024)</a>
  - <a href="#engineering-criterion-(turchinskaya-&amp;-slyuta-2024)" class="toc">Engineering criterion (Turchinskaya &amp; Slyuta 2024)</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#output-maps" class="toc">OUTPUT MAPS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#quick-test-(default-36-steps)" class="toc">Quick test (default 36 steps)</a>
  - <a href="#article-grade-run-(turchinskaya-&amp;-slyuta-2024-methodology)" class="toc">Article-grade run (Turchinskaya &amp; Slyuta 2024 methodology)</a>
- <a href="#performance-and-hardware-tuning" class="toc">PERFORMANCE AND HARDWARE TUNING</a>
  - <a href="#gpu-horizon-backend-(horizon_backend)" class="toc">GPU horizon backend (<code>HORIZON_BACKEND</code>)</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.visibility.earth** computes the fraction of time each surface pixel has a direct line-of-sight to Earth over a complete planetary nutation cycle, using pre-computed terrain horizon angles.

### <span id="methodology-(turchinskaya-&-slyuta-2024)">Methodology (Turchinskaya & Slyuta 2024)</span>

Earth visibility is checked at each timestep by comparing Earth's elevation above the local terrain horizon to `min_elevation` (default 3°). This follows Turchinskaya & Slyuta (2024), who required Earth elevation \> 3° for uninterrupted Luna-27 communication throughout its active mission period.

1.  Horizon elevation angles in 16+ directions are pre-computed once with *r.horizon* (step mode).
2.  At each timestep the sub-Earth point is determined from the Moon's libration model (±8° in longitude, ±7° in latitude over the nutation cycle).
3.  Earth elevation and azimuth at the region centre are computed analytically.
4.  The terrain horizon angle at that azimuth is linearly interpolated from the pre-computed horizon maps.
5.  A pixel is Earth-visible if Earth elevation \> horizon elevation + `min_elevation`.
6.  Visibility fraction = fraction of timesteps the condition is satisfied.

### <span id="engineering-criterion-(turchinskaya-&-slyuta-2024)">Engineering criterion (Turchinskaya & Slyuta 2024)</span>

Luna-27 requires Earth visibility \> 50%. All five South Polar candidate sites achieve 85–92% average visibility, with peak values of 100% over most of the ellipse area (Table 4 of Turchinskaya & Slyuta 2024).

## <span id="parameters">PARAMETERS</span>

| Parameter       | Default     | Description                                                                                                                                                                                                                                                     |
|-----------------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `dem`           | *required*  | Input DEM raster (metres)                                                                                                                                                                                                                                       |
| `body`          | *required*  | Body descriptor JSON                                                                                                                                                                                                                                            |
| `nsteps`        | 36          | Number of time steps over the nutation cycle. 1000+ recommended to capture libration cycles correctly per Turchinskaya & Slyuta 2024                                                                                                                            |
| `min_elevation` | 3.0         | Minimum Earth elevation above horizon (degrees)                                                                                                                                                                                                                 |
| `horizon_step`  | 22.5        | Angular step for pre-computing horizon maps (degrees)                                                                                                                                                                                                           |
| `scan_res`      | 0           | Resolution in metres for `r.horizon`. 0 = native DEM resolution. Set to e.g. 30 to coarsen the DEM before horizon computation — speeds up the polar-stereographic horizon pass by 1–2 orders of magnitude on dense DEMs. Computational region restored on exit. |
| `prefix`        | `earth_vis` | Output map name prefix                                                                                                                                                                                                                                          |

## <span id="output-maps">OUTPUT MAPS</span>

| Map                 | Description                                      |
|---------------------|--------------------------------------------------|
| `<prefix>_fraction` | Earth visibility fraction \[0–1\]                |
| `<prefix>_mask`     | 1 where fraction meets the engineering criterion |

## <span id="examples">EXAMPLES</span>

### <span id="quick-test-(default-36-steps)">Quick test (default 36 steps)</span>

<div class="code">

    p.visibility.earth dem=lola_5m body=bodies/moon.json \
                       nsteps=36 min_elevation=3.0 prefix=earth_vis

</div>

### <span id="article-grade-run-(turchinskaya-&-slyuta-2024-methodology)">Article-grade run (Turchinskaya & Slyuta 2024 methodology)</span>

1000 timesteps captures lunar libration to ±1°; `scan_res=30` aligns the horizon computation with the article's working resolution and finishes in minutes instead of hours.

<div class="code">

    p.visibility.earth dem=lola_5m body=bodies/moon.json \
                       nsteps=1000 min_elevation=3.0 \
                       horizon_step=22.5 scan_res=30 prefix=earth_vis_art

</div>

## <span id="performance-and-hardware-tuning">PERFORMANCE AND HARDWARE TUNING</span>

| Parameter | Default | Effect                                                                                                                                                                                |
|-----------|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `nprocs`  | `1`     | OpenMP threads for the `r.horizon` precompute (16 azimuths). Set to your physical core count for the production run; this one-time precompute is the only opportunity to parallelise. |
| `memory`  | `300`   | Forwarded to `r.horizon`; current GRASS releases ignore the keyword but accept it.                                                                                                    |

Called via `p.landing`, both keys are forwarded automatically — and a mission JSON `"nprocs"` / `"memory"` overrides the CLI verbatim.

Hardware-tuned examples (called directly):

<div class="code">

    # Laptop (4 cores)
    p.visibility.earth dem=lola_30m body=bodies/moon.json nsteps=200 \
        horizon_step=22.5 prefix=earth_vis

    # 16-core workstation
    p.visibility.earth dem=lola_30m body=bodies/moon.json nsteps=1000 \
        horizon_step=22.5 nprocs=16 memory=6000 prefix=earth_vis

</div>

Approximate cost of the one-time horizon precompute on the Luna-27 sector (62 M cells × 16 azimuths at 30 m): single-thread ~3 h, `nprocs=16` ~10–15 min. The per-step accumulator is a scalar `r.mapcalc` and does not benefit from `nprocs`.

### <span id="gpu-horizon-backend-(horizon_backend)">GPU horizon backend (`HORIZON_BACKEND`)</span>

Setting the environment variable `HORIZON_BACKEND=gpu` swaps the internal *r.horizon* precompute call for *[p.horizon.gpu](p.horizon.gpu.html)* (OpenCL ray-marching). On a Quadro P1000, the 16-azimuth precompute on a 3000×3000@5 m polar DEM drops from ~50 min (*r.horizon* with `nprocs=16`) to seconds.

The GPU backend requires a **conformal** CRS (UTM, polar stereographic, Lambert Conformal Conic, Mercator and variants); non-conformal projections produce a fatal error. Horizon numerics differ from *r.horizon* on polar DEMs (*p.horizon.gpu* uses a geometrically correct local-tangent walk; see *[p.horizon.gpu](p.horizon.gpu.html)* for details). The `nprocs`/`memory` options have no effect on the GPU path.

<div class="code">

    HORIZON_BACKEND=gpu grass ~/grassdata/Moon_SouthPole_5m/mapset --exec \
        p.visibility.earth dem=lola_5m body=bodies/moon.json nsteps=200 \
            horizon_step=22.5 prefix=earth_vis

</div>

## <span id="notes">NOTES</span>

Horizon rasters must be pre-computed with *p.horizon.gpu* or *r.horizon* and named via `horizon_prefix=`. For surface sites more than 60° from the mean sub-Earth point, Earth visibility is near 100% and this module is not required. The 3° minimum-elevation default follows the Luna-27 communications link budget (Turchinskaya & Slyuta 2024).

## <span id="see-also">SEE ALSO</span>

*[p.visibility.los](p.visibility.los.html), [p.visibility.orbiter](p.visibility.orbiter.html), [r.horizon](https://grass.osgeo.org/grass-stable/manuals/r.horizon.html)*

## <span id="references">REFERENCES</span>

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:10.1016/j.actaastro.2024.06.011 *(Earth visibility \> 3° above horizon criterion; Table 4: 85–92% results)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.visibility.earth source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.visibility.earth) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.visibility.earth))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
