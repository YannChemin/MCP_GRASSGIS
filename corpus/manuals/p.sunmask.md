<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.sunmask*** - Shadow mask from DEM and sun position (OpenMP + optional OpenCL acceleration).

## KEYWORDS

[Planetary](Planetary.html), [Illumination](topic_Illumination.html), [shadow](keywords.html#shadow), [solar](keywords.html#solar), [OpenMP](keywords.html#OpenMP), [OpenCL](keywords.html#OpenCL)

## SYNOPSIS

<div id="name">

**p.sunmask**  

</div>

**p.sunmask --help**  

<div id="synopsis">

**p.sunmask** \[-**c**\] **elevation**=*name* **output**=*name* **altitude**=*float* **azimuth**=*float* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Force CPU (OpenMP) even if OpenCL is available

**--overwrite**  
Allow output files to overwrite existing files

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
Name of input elevation raster (metres)

**output**=*name* **\[required\]**  
Name for output shadow mask raster (1=sunlit, 0=shadow, NULL=nodata)

**altitude**=*float* **\[required\]**  
Sun altitude above horizon in degrees

Options: *0-89.999*

**azimuth**=*float* **\[required\]**  
Sun azimuth in degrees (0=N, 90=E, 180=S, 270=W)

Options: *0-360*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#algorithm" class="toc">Algorithm</a>
  - <a href="#parallelism" class="toc">Parallelism</a>
  - <a href="#memory" class="toc">Memory</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#installation" class="toc">INSTALLATION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.sunmask** computes a terrain shadow mask from a DEM and an explicit sun position (altitude and azimuth), using parallel processing on all available CPU cores (OpenMP) and optionally on a GPU or CPU accelerator via OpenCL.

It is a drop-in replacement for *r.sunmask* (altitude/azimuth mode) with the same output convention: **1 = sunlit, 0 = shadow, NULL = nodata**.

### <span id="algorithm">Algorithm</span>

For each output pixel P at position (r, c) with elevation h₀:

1.  Cast a ray from P *toward the sun* in the direction given by `azimuth` (from North, clockwise) at steps of 0.5 pixels.
2.  At each sample point Q along the ray, bilinearly interpolate the DEM to get elevation hQ.
3.  Compute the ray height at horizontal distance d metres: h_ray = h₀ + d × tan(altitude).
4.  If hQ \> h_ray: P is in shadow (output 0).
5.  If the ray exits the raster without occlusion: P is sunlit (output 1).

All pixels are independent, making the algorithm embarrassingly parallel.

### <span id="parallelism">Parallelism</span>

**OpenMP (always):** The outer pixel loop is parallelised with `#pragma omp parallel for` across all available CPU threads. Set `OMP_NUM_THREADS` to control the thread count.

**OpenCL (optional, probed at runtime):** If the module was built with `HAVE_OPENCL` and an OpenCL platform is found at runtime, the shadow kernel runs on the first available GPU device, or on the CPU device if no GPU is present (e.g. via PoCL). Falls back silently to OpenMP if no platform is found.

Use the **-c** flag to force CPU/OpenMP even when OpenCL is available.

### <span id="memory">Memory</span>

The entire DEM is loaded into RAM as a float array. Memory requirement: `nrows × ncols × 4 bytes`. For the LOLA South Polar 5 m DEM (30336×30336) ≈ 3.5 GB; for a 10×10 km region at 5 m (2000×2000) = 16 MB.

## <span id="parameters">PARAMETERS</span>

| Parameter   | Type   | Range      | Description                                       |
|-------------|--------|------------|---------------------------------------------------|
| `elevation` | raster | *required* | Input DEM raster (metres)                         |
| `output`    | raster | *required* | Output shadow mask (0=shadow, 1=sunlit)           |
| `altitude`  | float  | 0–89.999   | Sun elevation angle above horizon (degrees)       |
| `azimuth`   | float  | 0–360      | Sun azimuth angle from North, clockwise (degrees) |

## <span id="flags">FLAGS</span>

| Flag | Description                                       |
|------|---------------------------------------------------|
| `-c` | Force CPU/OpenMP path even if OpenCL is available |

## <span id="installation">INSTALLATION</span>

**Dependencies:**

- OpenMP: provided by GCC ≥ 4.2; no extra package needed.
- OpenCL headers: `sudo apt install opencl-c-headers`
- OpenCL ICD loader: `sudo apt install ocl-icd-opencl-dev`
- OpenCL runtime (choose one or more):
  - CPU only: `sudo apt install pocl-opencl-icd`
  - Intel GPU/CPU: Intel oneAPI OpenCL runtime
  - NVIDIA GPU: CUDA toolkit (includes OpenCL ICD)
  - AMD GPU: ROCm OpenCL

**Build and install:**

<div class="code">

    cd p.sunmask
    make MODULE_TOPDIR=$(grass --config path)
    sudo make install MODULE_TOPDIR=$(grass --config path)

</div>

The Makefile auto-detects OpenCL at build time via `pkg-config`. If OpenCL is not found the module is built with OpenMP only.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Basic usage (identical to r.sunmask altitude/azimuth mode)
    p.sunmask elevation=dem output=shadow altitude=5.0 azimuth=180.0

    # Force CPU/OpenMP path
    p.sunmask -c elevation=dem output=shadow altitude=5.0 azimuth=180.0

    # Control thread count
    OMP_NUM_THREADS=8 p.sunmask elevation=dem output=shadow altitude=5.0 azimuth=90.0

</div>

## <span id="notes">NOTES</span>

p.sunmask uses the same flat-earth ray-march approximation as *r.sunmask*. This is accurate for study areas smaller than a few hundred kilometres.

The output is integer CELL type: values 0 and 1. To match *r.sunmask*'s convention (1=sunlit, NULL=shadow), apply: `r.null map=output null=0`

*p.illumination.sunfraction* applies this internally, so no extra step is needed in the pipeline.

## <span id="see-also">SEE ALSO</span>

*[r.sunmask](https://grass.osgeo.org/grass-stable/manuals/r.sunmask.html), [p.illumination.sunfraction](p.illumination.sunfraction.html), [p.illumination.shadow](p.illumination.shadow.html)*

## <span id="references">REFERENCES</span>

- OpenMP specification: <https://www.openmp.org/>
- OpenCL specification: <https://www.khronos.org/opencl/>
- PoCL (CPU OpenCL runtime): <http://portablecl.org/>

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.sunmask source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.sunmask) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.sunmask))

Latest change: Sunday Jun 14 08:54:14 2026 in commit: 444c3ae5e46ba02daa16471d1c21819b949368d1

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
