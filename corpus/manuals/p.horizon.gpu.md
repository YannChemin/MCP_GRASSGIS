<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.horizon.gpu*** - Horizon elevation rasters from DEM (OpenCL + OpenMP). Drop-in for r.horizon in p_lib.precompute_horizons.

## KEYWORDS

[Planetary](Planetary.html), [Terrain Analysis](topic_Terrain_Analysis.html), [horizon](keywords.html#horizon), [OpenMP](keywords.html#OpenMP), [OpenCL](keywords.html#OpenCL)

## SYNOPSIS

<div id="name">

**p.horizon.gpu**  

</div>

**p.horizon.gpu --help**  

<div id="synopsis">

**p.horizon.gpu** \[-**c**\] **elevation**=*name* **output**=*string* \[**direction**=*float*\] \[**start**=*float*\] \[**end**=*float*\] \[**step**=*float*\] \[**maxdistance**=*float*\] \[**bodyradius**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Force OpenMP CPU backend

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

**elevation**=*name* **\[required\]**  
Input DEM raster (metres)

**output**=*string* **\[required\]**  
Output basename; per-az maps suffixed

**direction**=*float*  
Single azimuth, degrees CCW from east

**start**=*float*  
Azimuth sweep start (degrees)

Default: *0*

**end**=*float*  
Azimuth sweep end exclusive (degrees)

Default: *360*

**step**=*float*  
Azimuth sweep step (degrees); omit to use direction=

**maxdistance**=*float*  
Ray cap in metres

Default: *10000*

**bodyradius**=*float*  
Planetary radius in metres (default Moon)

Default: *1737400*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#algorithm" class="toc">Algorithm</a>
  - <a href="#supported-projections-(crs-guard)" class="toc">Supported projections (CRS guard)</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#output" class="toc">OUTPUT</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#single-azimuth-(moon)" class="toc">Single azimuth (Moon)</a>
  - <a href="#16-azimuth-sweep,-force-cpu-backend-(mars)" class="toc">16-azimuth sweep, force CPU backend (Mars)</a>
  - <a href="#use-as-r.horizon-replacement-inside-p_lib" class="toc">Use as r.horizon replacement inside p_lib</a>
- <a href="#performance" class="toc">PERFORMANCE</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.horizon.gpu* computes per-pixel horizon elevation rasters from a DEM, one raster per requested azimuth. It is a CLI-compatible accelerator for *r.horizon*'s most common use case — precomputing a fixed set of azimuths for later interpolation — and produces the same filename convention (`basename_NNN_F`), so it is a drop-in for `p_lib.precompute_horizons` without code changes downstream.

Ray-marching runs on an OpenCL device (auto-detected GPU, or CPU device via PoCL) and falls back to OpenMP if no OpenCL platform is available. Use the **-c** flag to force the OpenMP backend.

**Numerics are NOT bit-comparable to r.horizon.** *r.horizon*'s direction estimator perturbs lat/lon by 0.0001 rad (≈ 174 km on the lunar pole), then re-projects to derive a unit walk direction; the resulting chord-vs-tangent error drifts the ray laterally by metres to hundreds of metres on polar projections. *p.horizon.gpu* uses a per-pixel local-tangent rotation plane computed by perturbing longitude by 1e-4° in projected coords, giving the geometrically correct geographic walk direction. On polar DEMs the two implementations agree on east/west azimuths within 0.1° mean and disagree by up to a few degrees on north/south azimuths — in favour of this module.

### <span id="algorithm">Algorithm</span>

1.  Pre-compute one rotation angle per DEM pixel: the angle from projected +x to the local geographic-east tangent, via `PJ_FWD → +ε lon → PJ_INV`.
2.  Upload the DEM as an OpenCL `image2d_t` (CL_R/CL_FLOAT, nearest sampling) and the rotation plane as a float buffer.
3.  For each requested azimuth (CCW from geographic east, degrees), launch one kernel: each work-item walks its ray cell-by-cell at half-cell sub-cell steps, samples the DEM at cell centres, applies curvature correction `−d²/(2R)`, and reduces to max horizon elevation.
4.  Convert to degrees and write one output raster per azimuth.

### <span id="supported-projections-(crs-guard)">Supported projections (CRS guard)</span>

The kernel needs to know how a projected step (Δx, Δy) maps to a true geographic step in metres so that the ray-distance cap, the curvature term −d²/(2R), and the horizon angle atan2(dz, d) are all geometrically faithful. Two regimes are supported:

**Conformal projections** — east and north are locally orthogonal AND the local metric is isotropic (cell size encodes the local metre). Handled with a single per-pixel rotation angle that maps projected +x to local geographic east; per-row metric factors are 1.0. Accepted PROJ identifiers:

- `stere`, `sterea`, `ups` — Stereographic / Universal Polar Stereographic
- `merc` — Mercator
- `tmerc`, `etmerc`, `utm` — (Extended) Transverse Mercator / UTM
- `lcc` — Lambert Conformal Conic
- `omerc`, `somerc`, `gstmerc` — Oblique Mercator variants

**Cylindrical anisotropic projections** (since v0.6.3) — east and north are still orthogonal in projected coords but the metric is row-dependent. Handled with NO rotation and per-row metric factors (`metric_x[row]`, `metric_y[row]`) computed via PJ_FWD/PJ_INV perturbation along the central column. Accepted PROJ identifiers:

- `eqc` — Equirectangular / Plate Carrée (most planetary mosaics, e.g. Mars MOLA global, HiRISE-derived DTMs, Mars 2015 Sphere products, Bland-2022 Europa Galileo SSI DTMs, Dawn Ceres HAMO global DTM)
- `cea` — Lambert Cylindrical Equal Area

For vanilla `eqc` (`lat_ts=0`) the metric reduces to `metric_x[row] = cos(latitude_at_row)` and `metric_y[row] = 1.0`, i.e. the well-known cos(φ) latitude correction. For non-standard `lat_ts` and for `cea`, the perturbation method recovers the exact metric automatically. At polar latitudes the metric is clamped at 0.1 (beyond ~84°) to avoid pathological ray envelopes; the module will issue a warning if the AOI's DEM straddles such a clamped region.

Lat/lon locations and other non-conformal/non-cylindrical projections (Albers Equal Area, Sinusoidal, Mollweide, Lambert Azimuthal Equal Area, …) are rejected. Re-project the DEM (`r.proj`) into one of the supported CRS first.

## <span id="parameters">PARAMETERS</span>

| Option        | Default | Description                                                                          |
|---------------|---------|--------------------------------------------------------------------------------------|
| `elevation`   | —       | Input DEM raster (metres).                                                           |
| `output`      | —       | Output basename; per-azimuth maps written as `basename_NNN_F` (mirrors *r.horizon*). |
| `direction`   | —       | Single azimuth, degrees CCW from east. Omit when using `start`/`end`/`step`.         |
| `start`       | 0       | Azimuth sweep start (degrees).                                                       |
| `end`         | 360     | Azimuth sweep end exclusive (degrees).                                               |
| `step`        | —       | Azimuth sweep step (degrees).                                                        |
| `maxdistance` | 10000   | Ray cap in metres.                                                                   |
| `bodyradius`  | 1737400 | Planetary radius (metres) for curvature correction. Default Moon.                    |
| `-c`          | off     | Force the OpenMP CPU backend even if OpenCL is available.                            |

## <span id="output">OUTPUT</span>

One `FCELL` raster per azimuth, named `basename_NNN_F` where `NNN_F` is the integer/decimal split of the azimuth (e.g. `22.5°` → `022_5`). Values are in **degrees** (matching *r.horizon -d*).

## <span id="examples">EXAMPLES</span>

### <span id="single-azimuth-(moon)">Single azimuth (Moon)</span>

<div class="code">

    p.horizon.gpu elevation=ldem_5m output=hor \
        direction=45 maxdistance=10000 bodyradius=1737400

</div>

### <span id="16-azimuth-sweep,-force-cpu-backend-(mars)">16-azimuth sweep, force CPU backend (Mars)</span>

<div class="code">

    p.horizon.gpu elevation=mola_30m output=mars_hor \
        start=0 end=360 step=22.5 \
        maxdistance=20000 bodyradius=3389500 -c

</div>

### <span id="use-as-r.horizon-replacement-inside-p_lib">Use as r.horizon replacement inside p_lib</span>

<div class="code">

    # Any module that calls p_lib.precompute_horizons() will use the GPU
    # backend automatically when this env var is set:
    HORIZON_BACKEND=gpu grass ~/grassdata/Moon_SouthPole_5m/mapset --exec \
        p.visibility.earth elevation=ldem_5m mission=missions/artemis.json \
            horizon_step=22.5

</div>

## <span id="performance">PERFORMANCE</span>

Wall-clock dominates by the per-azimuth kernel launch, which scales linearly in `nx × ny × (maxdistance/cell_m)`. On a Quadro P1000 and a 3000×3000 polar DEM at 5 m with `maxdistance=5 km` (1000 ray steps), one azimuth completes in \< 2 s; the equivalent *r.horizon* single-threaded run is ≈ 3 min. The CPU/OpenMP fallback gives roughly an order of magnitude less throughput than the GPU but still 3–6× *r.horizon* with `nprocs=16`.

## <span id="notes">NOTES</span>

OpenCL device selection follows the `OPENCL_DEVICE` environment variable, or defaults to the first GPU device found. If no OpenCL device is available the module falls back to an OpenMP-parallel CPU path that is slower but otherwise identical. Output filenames follow the `r.horizon` convention (`basename_NNN_F` for azimuth NNN), so *p.horizon.gpu* is a drop-in replacement in any pipeline using that naming scheme.

## <span id="see-also">SEE ALSO</span>

*[r.horizon](https://grass.osgeo.org/grass-stable/manuals/r.horizon.html), [p.sunmask](p.sunmask.html), [p.visibility.earth](p.visibility.earth.html), [p.visibility.orbiter](p.visibility.orbiter.html), [p.visibility.los](p.visibility.los.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin, planetary remote sensing.

## SOURCE CODE

Available at: [p.horizon.gpu source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.horizon.gpu) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.horizon.gpu))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
