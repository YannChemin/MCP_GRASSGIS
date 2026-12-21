<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.illumination.shadow*** - Shadow frequency and extreme lighting masks for any planetary body.

## KEYWORDS

[Planetary](Planetary.html), [Illumination](topic_Illumination.html), [shadow](keywords.html#shadow), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.illumination.shadow**  

</div>

**p.illumination.shadow --help**  

<div id="synopsis">

**p.illumination.shadow** **dem**=*name* **body**=*name* \[**nsteps**=*integer*\] \[**shadow_threshold**=*float*\] \[**grazing_threshold**=*float*\] \[**prefix**=*string*\] \[**sunmask_module**=*string*\] \[**ephemeris**=*string*\] \[**start_epoch**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**shadow_threshold**=*float*  
Shadow frequency above which a pixel is flagged as hazardous (0-1)

Default: *0.70*

**grazing_threshold**=*float*  
Solar elevation below which lighting is considered extreme grazing (degrees)

Default: *5.0*

**prefix**=*string*  
Output map name prefix

Default: *shadow*

**sunmask_module**=*string*  
Shadow-mask module to call (r.sunmask or p.sunmask)

Use p.sunmask for OpenMP+OpenCL acceleration (recommended).

Default: *p.sunmask*

**ephemeris**=*string*  
Sub-solar point model

auto = SPICE if configured, else Meeus (Moon), else analytic; spice = force SPICE (needs p.spice.config); meeus = force Meeus (Moon only); analytic = force toy model.

Options: *auto, spice, meeus, analytic*

Default: *auto*

**start_epoch**=*string*  
UTC start epoch for the real ephemeris (ISO-8601, e.g. 2028-01-01T00:00:00)

Only used when ephemeris=auto/meeus/spice. Defaults to body JSON 'start_epoch' or J2000.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#outputs" class="toc">Outputs</a>
  - <a href="#methodology-(turchinskaya-&amp;-slyuta-2024)" class="toc">Methodology (Turchinskaya &amp; Slyuta 2024)</a>
  - <a href="#ephemeris-model" class="toc">Ephemeris model</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#output-maps" class="toc">OUTPUT MAPS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.illumination.shadow** computes shadow frequency, grazing-light frequency, and maximum solar elevation over a full planetary cycle. It complements *p.illumination.sunfraction* by characterising the shadow side of the illumination picture.

### <span id="outputs">Outputs</span>

- **Shadow frequency**: fraction of timesteps each pixel is in shadow. Pixels above `shadow_threshold` (default 0.70 = shadowed \> 70% of the time) are flagged as hazardous cold traps.
- **Grazing-light frequency**: fraction of illuminated timesteps where solar elevation is below `grazing_threshold` (default 5°). Grazing light creates long shadows and extreme thermal gradients.
- **Maximum solar elevation**: peak solar elevation across the full cycle.

### <span id="methodology-(turchinskaya-&-slyuta-2024)">Methodology (Turchinskaya & Slyuta 2024)</span>

Same simulation engine as *p.illumination.sunfraction*: sub-solar position → solar elevation/azimuth → shadow mask via `sunmask_module` → aggregation. Shadow frequency = 1 − illumination fraction.

The approach follows Turchinskaya & Slyuta (2024), who used 1-h timesteps over the full ~18.6-year lunar nutation cycle for Luna-27 candidate sites.

### <span id="ephemeris-model">Ephemeris model</span>

The sub-solar point at each timestep is computed with the `ephemeris=` cascade:

- **spice** — true NAIF positions for any body with kernels; requires *p.in.spice* + *p.spice.config* (and `libcspice.so`).
- **meeus** — self-contained truncated analytic ephemeris (Earth's Moon only); no external kernels.
- **analytic** — low-fidelity single-sine toy model (any body).

**auto** (default) picks the best available. The start epoch comes from `start_epoch=`, the body JSON, or defaults to J2000.

## <span id="parameters">PARAMETERS</span>

| Parameter           | Default     | Description                                                                          |
|---------------------|-------------|--------------------------------------------------------------------------------------|
| `dem`               | *required*  | Input DEM raster (metres)                                                            |
| `body`              | *required*  | Body descriptor JSON                                                                 |
| `nsteps`            | 36          | Number of time steps                                                                 |
| `shadow_threshold`  | 0.70        | Shadow frequency threshold for hazard flag (0–1)                                     |
| `grazing_threshold` | 5.0         | Solar elevation for grazing-light flag (degrees)                                     |
| `prefix`            | `shadow`    | Output map name prefix                                                               |
| `sunmask_module`    | `p.sunmask` | Shadow-mask module to call                                                           |
| `ephemeris`         | `auto`      | Sub-solar model: `auto`, `spice`, `meeus`, `analytic` (cascade spice→meeus→analytic) |
| `start_epoch`       | J2000       | UTC start epoch (ISO-8601) for the real ephemeris                                    |

## <span id="output-maps">OUTPUT MAPS</span>

| Map                      | Description                                      |
|--------------------------|--------------------------------------------------|
| `<prefix>_frequency`     | Shadow frequency \[0–1\]                         |
| `<prefix>_hazard_mask`   | 1 where shadow frequency exceeds threshold       |
| `<prefix>_grazing_freq`  | Fraction of illuminated steps with grazing light |
| `<prefix>_max_elevation` | Maximum solar elevation in the cycle (degrees)   |

## <span id="examples">EXAMPLES</span>

<div class="code">

    p.illumination.shadow dem=lola_5m body=bodies/moon.json \
                          nsteps=36 shadow_threshold=0.65 prefix=shadow

</div>

## <span id="notes">NOTES</span>

The timestep and solar-position method must match those used in *p.illumination.sunfraction* so that shadow frequency and illumination fraction sum to a consistent picture. For polar sites, convergence of the shadow-frequency estimate requires at least 1000 timesteps; fewer steps are acceptable for preview maps but not publication-quality results.

## <span id="see-also">SEE ALSO</span>

*[p.illumination.sunfraction](p.illumination.sunfraction.html), [p.sunmask](p.sunmask.html), [r.series](https://grass.osgeo.org/grass-stable/manuals/r.series.html)*

## <span id="references">REFERENCES</span>

- Turchinskaya, O.I. & Slyuta, E.N. (2024) Landing site choice for Luna-27 mission in the Moon South Polar Region. *Acta Astronautica* 222, 346–358. doi:10.1016/j.actaastro.2024.06.011

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.illumination.shadow source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.illumination.shadow) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.illumination.shadow))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
