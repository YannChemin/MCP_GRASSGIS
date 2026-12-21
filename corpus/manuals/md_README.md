<div id="top">

<div id="titlearea">

<table data-cellspacing="0" data-cellpadding="0">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr id="projectrow" class="odd">
<td id="projectalign"><div id="projectname">
My Project
</div></td>
</tr>
</tbody>
</table>

</div>

<div id="main-nav">

</div>

<div id="MSearchSelectWindow" onmouseover="return searchBox.OnSearchSelectShow()" onmouseout="return searchBox.OnSearchSelectHide()" onkeydown="return searchBox.OnSearchSelectKey(event)">

</div>

<div id="MSearchResultsWindow">

<div id="MSearchResults">

<div class="SRPage">

<div id="SRIndex">

<div id="SRResults">

</div>

<div id="Loading" class="SRStatus">

Loading...

</div>

<div id="Searching" class="SRStatus">

Searching...

</div>

<div id="NoMatches" class="SRStatus">

No Matches

</div>

</div>

</div>

</div>

</div>

</div>

<div>

<div class="header">

<div class="headertitle">

<div class="title">

i.hyper.smac - SMAC Atmospheric Correction for Hyperspectral Data

</div>

</div>

</div>

<div class="contents">

<div class="textblock">

<span id="autotoc_md241" class="anchor"></span> A GRASS GIS addon module implementing atmospheric correction for hyperspectral imagery, combining the Simplified Method for Atmospheric Correction (SMAC) with a libRadtran look-up table (LUT) approach and ISOFIT-inspired enhancements.

**Current Implementation**: The module currently uses the LUT method (libRadtran DISORT) as the default and only implemented method. The simple and libradtran methods are documented for reference but are not yet implemented in this version.

# <span id="autotoc_md242" class="anchor"></span> Overview

This module converts top-of-atmosphere (TOA) radiance to surface reflectance by correcting for atmospheric effects including:

- Rayleigh (molecular) scattering
- Aerosol scattering and absorption
- Gaseous absorption (H2O, O3, O2, CO2, CH4, NO2, CO)
- Adjacency effects (photon scattering from neighbouring pixels)

Based on the SMAC algorithm by Rahman & Dedieu (1994) and the implementation by Olivier Hagolle, extended with a libRadtran LUT inversion and techniques from the ISOFIT optimal estimation framework (Thompson et al., 2018).

# <span id="autotoc_md243" class="anchor"></span> Features

- **LUT Method** (current implementation): Full multiple-scattering LUT from libRadtran DISORT with per-pixel H2O retrieval and ISOFIT-inspired enhancements
- **Simple Method** (planned): Fast analytical correction using empirical formulas  
- **libradtran Method** (planned): SMAC coefficients fitted to libRadtran simulations
- **Hyperspectral Support**: Handles hundreds of spectral bands (400-2500nm)
- **Multiple Sensors**: Pre-configured for PRISMA, AVIRIS, AVIRIS-NG, HYPERION, EnMAP, Tanager, and more
- **OpenCL GPU Acceleration**: GPU and multi-core acceleration for faster processing
- **Automatic Parameter Estimation**:
  - Aerosol Optical Depth (AOD) using MODIS Dark Target algorithm (Kaufman 1997, Levy 2007) with Dark Pixel and constant fallbacks
  - Water Vapor Content (WVC) using continuum-removal band-depth at 940nm/1130nm with air mass correction, multi-band averaging, and weighted combination
  - Ozone from: Chappuis band method (500-700nm)
- **ISOFIT-Inspired Enhancements** (LUT method):
  - Superpixel atmospheric retrieval with spatial interpolation
  - In-loop adjacency effect correction (Vermote et al., 1997)
  - Surface reflectance prior (3-component Gaussian mixture)
  - Per-band reflectance uncertainty propagation
  - MAP inner loop (prior-weighted inversion)
  - Model discrepancy matrix (per-band RT error floor)
- **Aerosol Spectral Calibration**:
  - Native Shettle/Fenn aerosol spectral shape (no Angstrom override)
  - Scene-retrieved Angstrom exponent from Dark Target
  - NIR transmittance correction from dark vegetation targets
- **SWIR H2O Accuracy**: Dense 7-point H2O LUT grid with log-space transmittance interpolation for accurate continuum absorption
- **Coefficient Generation**: Generate SMAC coefficients using libRadtran or analytical formulas
- **Four Aerosol Models**: Continental, Maritime, Urban, Desert

# <span id="autotoc_md244" class="anchor"></span> Project Structure

<div class="fragment">

<div class="line">

i.hyper.smac/

</div>

<div class="line">

├── i.hyper.smac.py \# Main GRASS GIS module

</div>

<div class="line">

├── i.hyper.smac.html \# GRASS HTML manual

</div>

<div class="line">

├── i.hyper.smac.md \# Module documentation

</div>

<div class="line">

├── Makefile \# GRASS module build file

</div>

<div class="line">

├── lib/ \# Support library

</div>

<div class="line">

│ ├── \_\_init\_\_.py \# Package exports

</div>

<div class="line">

│ ├── smac.py \# Core SMAC algorithm

</div>

<div class="line">

│ ├── lut.py \# Atmospheric LUT (libRadtran DISORT)

</div>

<div class="line">

│ ├── adjacency.py \# Adjacency effect correction (Vermote 1997)

</div>

<div class="line">

│ ├── superpixel.py \# SLIC segmentation and spatial interpolation

</div>

<div class="line">

│ ├── surface_model.py \# Surface prior (Gaussian mixture, MAP)

</div>

<div class="line">

│ ├── uncertainty.py \# Reflectance uncertainty and model discrepancy

</div>

<div class="line">

│ ├── spectral_polish.py \# Spectral outlier detection and smoothing

</div>

<div class="line">

│ ├── aod.py \# AOD estimation (Dark Target method)

</div>

<div class="line">

│ ├── wvc.py \# Water vapor estimation

</div>

<div class="line">

│ ├── o3.py \# Ozone estimation

</div>

<div class="line">

│ ├── radtran.py \# libRadtran integration

</div>

<div class="line">

│ ├── smac_coef_generator.py \# Coefficient generation

</div>

<div class="line">

│ └── utils.py \# Shared utilities

</div>

<div class="line">

├── scripts/

</div>

<div class="line">

│ └── generate_hyperspectral_coefs.py \# Batch coefficient generation

</div>

<div class="line">

├── COEFS/ \# Pre-generated coefficient files (10nm, 350-2500nm)

</div>

<div class="line">

│ ├── CONTINENTAL/ \# Continental aerosol (216 files)

</div>

<div class="line">

│ ├── MARITIME/ \# Maritime aerosol (216 files)

</div>

<div class="line">

│ ├── URBAN/ \# Urban aerosol (216 files)

</div>

<div class="line">

│ ├── DESERT/ \# Desert aerosol (216 files)

</div>

<div class="line">

│ └── LUT/ \# Cached atmospheric LUTs (.npz)

</div>

<div class="line">

├── tests/ \# Unit tests

</div>

<div class="line">

│ ├── test_smac.py \# SMAC algorithm tests

</div>

<div class="line">

│ └── test_utils.py \# Utility function tests

</div>

<div class="line">

└── docs/

</div>

<div class="line">

└── SMAC_COEFFICIENT_SPECIFICATION.md

</div>

</div>

# <span id="autotoc_md245" class="anchor"></span> Requirements

## <span id="autotoc_md246" class="anchor"></span> Required

- GRASS GIS 8.0+
- Python 3.8+
- NumPy
- SciPy

## <span id="autotoc_md247" class="anchor"></span> Optional

- libRadtran (for LUT generation and coefficient fitting)
- scikit-image (for superpixel segmentation — SLIC)
- ephem (for solar position calculations)

# <span id="autotoc_md248" class="anchor"></span> Installation

## <span id="autotoc_md249" class="anchor"></span> As GRASS GIS Addon

<div class="fragment">

<div class="line">

\# From GRASS GIS

</div>

<div class="line">

g.extension extension=i.hyper.smac url=/path/to/i.hyper.smac

</div>

</div>

## <span id="autotoc_md250" class="anchor"></span> Manual Installation

<div class="fragment">

<div class="line">

\# Clone/copy to GRASS addons directory

</div>

<div class="line">

cp -r i.hyper.smac \$GISBASE/scripts/

</div>

<div class="line">

</div>

<div class="line">

\# Or add to GRASS_ADDON_PATH

</div>

<div class="line">

export GRASS_ADDON_PATH=/path/to/i.hyper.smac:\$GRASS_ADDON_PATH

</div>

</div>

# <span id="autotoc_md251" class="anchor"></span> Usage

Atmospheric parameters (AOD, water vapour, ozone) are auto-estimated from the scene when not specified. The aerosol model selects the Shettle/Fenn spectral shape used for LUT generation; the atmosphere profile affects the gas transmittance columns.

## <span id="autotoc_md252" class="anchor"></span> Desert / arid land (Sahara, Arabian Peninsula)

Mineral dust has a coarse size distribution (low Ångström exponent) and very low precipitable water. A wide AOD range is needed to cover heavy dust events.

<div class="fragment">

<div class="line">

i.hyper.smac input=algeria_radiance output=algeria_refl \\

</div>

<div class="line">

dem=elevation solar_zenith=40 solar_azimuth=160 \\

</div>

<div class="line">

view_zenith=5 view_azimuth=310 \\

</div>

<div class="line">

aerosol_model=desert \\

</div>

<div class="line">

aod=0.5 water_vapor=0.4 ozone=0.28

</div>

</div>

## <span id="autotoc_md253" class="anchor"></span> Tropical rainforest (Amazon, Congo)

Very high water vapour (\> 5 g/cm²) and low AOD. Auto water vapour retrieval from the 940 nm band works well in clean-sky tropical conditions. Adjacency correction is important at forest-river boundaries.

<div class="fragment">

<div class="line">

i.hyper.smac input=amazon_radiance output=amazon_refl \\

</div>

<div class="line">

dem=elevation solar_zenith=28 solar_azimuth=90 \\

</div>

<div class="line">

view_zenith=0 view_azimuth=0 \\

</div>

<div class="line">

aerosol_model=continental \\

</div>

<div class="line">

adjacency_psf=1.5 -p

</div>

</div>

## <span id="autotoc_md254" class="anchor"></span> Continental urban temperate mid-winter (e.g. Paris, January)

High SZA (\> 70°), low H₂O, and elevated urban AOD. The `-u` flag is particularly valuable here because the long atmospheric path inflates AOD sensitivity. Auto-estimated AOD from the Dark Target algorithm detects pollution over urban surfaces.

<div class="fragment">

<div class="line">

i.hyper.smac input=paris_radiance output=paris_refl \\

</div>

<div class="line">

dem=elevation solar_zenith=72 solar_azimuth=175 \\

</div>

<div class="line">

view_zenith=5 view_azimuth=55 \\

</div>

<div class="line">

aerosol_model=urban \\

</div>

<div class="line">

water_vapor=0.5 ozone=0.34 \\

</div>

<div class="line">

output_uncertainty=paris_refl_unc -u

</div>

</div>

## <span id="autotoc_md255" class="anchor"></span> Coastal temperate mid-summer (e.g. Mediterranean, July)

Low AOD, maritime sea-salt aerosol, moderate H₂O. Adjacency correction is critical at land-sea boundaries: bright land reflectance leaks into adjacent water pixels through the diffuse transmittance component of maritime aerosol.

<div class="fragment">

<div class="line">

i.hyper.smac input=med_radiance output=med_refl \\

</div>

<div class="line">

dem=elevation solar_zenith=22 solar_azimuth=200 \\

</div>

<div class="line">

view_zenith=0 view_azimuth=0 \\

</div>

<div class="line">

aerosol_model=maritime \\

</div>

<div class="line">

adjacency_psf=0.5 \\

</div>

<div class="line">

output_uncertainty=med_refl_unc -u

</div>

</div>

## <span id="autotoc_md256" class="anchor"></span> Sub-arctic mid-winter — boreal forest under snow

Very low H₂O, low AOD, extremely high SZA. The MAP surface prior (`-u` + surface regularisation in the LUT pipeline) constrains bright-snow spectral spikes from residual gas-correction errors.

<div class="fragment">

<div class="line">

i.hyper.smac input=sweden_radiance output=sweden_refl \\

</div>

<div class="line">

dem=elevation solar_zenith=78 solar_azimuth=175 \\

</div>

<div class="line">

view_zenith=8 view_azimuth=355 \\

</div>

<div class="line">

aerosol_model=continental \\

</div>

<div class="line">

water_vapor=0.3 ozone=0.34 \\

</div>

<div class="line">

output_uncertainty=sweden_refl_unc -u -p

</div>

</div>

## <span id="autotoc_md257" class="anchor"></span> Sub-arctic mid-summer — tundra / boreal

Moderate sun, clean sub-arctic air with biogenic terpene aerosol. Auto-estimated parameters work well in this low-AOD regime.

<div class="fragment">

<div class="line">

i.hyper.smac input=yukon_radiance output=yukon_refl \\

</div>

<div class="line">

dem=elevation solar_zenith=45 solar_azimuth=180 \\

</div>

<div class="line">

view_zenith=2 view_azimuth=0 \\

</div>

<div class="line">

aerosol_model=continental -p

</div>

</div>

## <span id="autotoc_md258" class="anchor"></span> Full ISOFIT-Inspired Processing

Combines all six enhancements: per-pixel AOD/H₂O maps, Gaussian spatial smoothing, adjacency correction, surface prior MAP, uncertainty output, and model discrepancy floor.

<div class="fragment">

<div class="line">

i.hyper.smac input=toa_radiance output=surface_reflectance \\

</div>

<div class="line">

dem=elevation solar_zenith=30 solar_azimuth=180 \\

</div>

<div class="line">

view_zenith=0 view_azimuth=0 adjacency_psf=1.0 \\

</div>

<div class="line">

output_uncertainty=reflectance_unc -p -u

</div>

</div>

## <span id="autotoc_md259" class="anchor"></span> Legacy Methods

<div class="fragment">

<div class="line">

\# libradtran method with runtime coefficient generation

</div>

<div class="line">

i.hyper.smac input=toa_radiance output=surface_reflectance \\

</div>

<div class="line">

dem=elevation solar_zenith=30 method=libradtran -g

</div>

<div class="line">

</div>

<div class="line">

\# Simple analytical method

</div>

<div class="line">

i.hyper.smac input=toa_radiance output=surface_reflectance \\

</div>

<div class="line">

dem=elevation solar_zenith=30 method=simple

</div>

</div>

## <span id="autotoc_md260" class="anchor"></span> Parameters

| Parameter          | Description                                                             | Default     |
|--------------------|-------------------------------------------------------------------------|-------------|
| input              | Input 3D raster (TOA radiance W/m²/sr/um)                               | required    |
| output             | Output 3D raster (surface reflectance)                                  | required    |
| dem                | DEM raster for pressure correction                                      | required    |
| solar_zenith       | Solar zenith angle (degrees)                                            | required    |
| solar_azimuth      | Solar azimuth angle (degrees)                                           | required    |
| view_zenith        | View zenith angle (degrees)                                             | required    |
| view_azimuth       | View azimuth angle (degrees)                                            | required    |
| method             | Correction method: lut (only implemented)                               | lut         |
| sensor             | Sensor type for band configuration                                      | \-          |
| aod                | Aerosol optical depth at 550nm                                          | auto        |
| water_vapor        | Water vapor column (g/cm²)                                              | auto        |
| ozone              | Ozone column (cm-atm)                                                   | 0.30        |
| aerosol_model      | continental/maritime/urban/desert                                       | continental |
| angstrom           | Angstrom exponent override (default: scene-retrieved or native Shettle) | auto        |
| adjacency_psf      | Adjacency PSF radius in km (0=disabled)                                 | 0           |
| output_uncertainty | Output uncertainty 3D raster (requires -u)                              | \-          |
| opencl_device      | OpenCL device type (auto,gpu,cpu)                                       | auto        |
| opencl_memory      | OpenCL memory limit in MB (0=unlimited)                                 | 1024        |

## <span id="autotoc_md261" class="anchor"></span> Flags

| Flag | Description                                                             |
|------|-------------------------------------------------------------------------|
| -k   | Keep temporary bands (debugging)                                        |
| -g   | Generate SMAC coefficients from libRadtran at runtime (planned feature) |
| -p   | Apply spectral polishing (outlier band removal)                         |
| -c   | Clear cached LUT and regenerate                                         |
| -u   | Compute per-band reflectance uncertainty                                |

## <span id="autotoc_md262" class="anchor"></span> Supported Sensors

- PRISMA (ASI)
- AVIRIS, AVIRIS-NG (NASA)
- HYPERION (EO-1)
- EnMAP (DLR)
- Tanager (Planet)
- OSK GHOST, PIXXEL, ESPER, IPERLITE
- KUVASPACE (23/32 bands), WYVERN (23/32 bands), HYP4U

# <span id="autotoc_md263" class="anchor"></span> OpenCL GPU Acceleration

The module supports OpenCL GPU and multi-core acceleration for significantly faster processing:

## <span id="autotoc_md264" class="anchor"></span> Performance Benefits

- **3-15x speedup** depending on hardware and dataset size
- **Parallel processing**: Multiple bands processed simultaneously
- **Memory optimization**: Configurable memory limits for different hardware
- **Automatic fallback**: Graceful degradation to CPU processing

## <span id="autotoc_md265" class="anchor"></span> Usage Examples

<div class="fragment">

<div class="line">

\# Auto-detect best device (GPU preferred)

</div>

<div class="line">

i.hyper.smac input=rad output=corr opencl_device=auto ...

</div>

<div class="line">

</div>

<div class="line">

\# Force GPU acceleration

</div>

<div class="line">

i.hyper.smac input=rad output=corr opencl_device=gpu ...

</div>

<div class="line">

</div>

<div class="line">

\# Use CPU OpenCL (multi-core)

</div>

<div class="line">

i.hyper.smac input=rad output=corr opencl_device=cpu ...

</div>

<div class="line">

</div>

<div class="line">

\# Limit memory usage

</div>

<div class="line">

i.hyper.smac input=rad output=corr opencl_memory=2048 ...

</div>

</div>

## <span id="autotoc_md266" class="anchor"></span> Installation

<div class="fragment">

<div class="line">

\# Install pyOpenCL

</div>

<div class="line">

sudo apt install python3-pyopencl

</div>

<div class="line">

</div>

<div class="line">

\# Verify installation

</div>

<div class="line">

python3 -c "import pyopencl; print('OpenCL available')"

</div>

</div>

## <span id="autotoc_md267" class="anchor"></span> Supported Devices

- **NVIDIA GPUs**: RTX series, GTX series, Tesla series
- **AMD GPUs**: RX series, Radeon series
- **Intel GPUs**: Arc series, integrated graphics
- **Multi-core CPUs**: Intel, AMD processors

See <a href="md_OPENCL__INTEGRATION.html" class="el">OPENCL_INTEGRATION.md</a> for detailed documentation.

# <span id="autotoc_md268" class="anchor"></span> LUT Atmospheric Correction

The LUT method (default) uses a precomputed 3D look-up table from libRadtran DISORT 16-stream simulations. The LUT is indexed by (wavelength, AOD, H2O) and stores four atmospheric parameters: path reflectance (R_atm), downward transmittance (T_down), upward transmittance (T_up), and spherical albedo (s).

**Alternative backend**: The companion module [i.hyper.atcorr](../i.hyper.atcorr/) implements the same LUT approach using a native C port of 6SV2.1 (no libRadtran required). It supports all six standard atmosphere profiles, four aerosol models, custom Mie aerosols, and nine BRDF surface models. The Python bindings (`lib/atcorr.py` + `lib/libatcorr.so`) allow i.hyper.smac to use the 6SV2.1 engine without a separate GRASS invocation.

## <span id="autotoc_md269" class="anchor"></span> LUT Generation

Each LUT is built from two-albedo runs (albedo=0 and albedo=0.5) across 9 AOD values and 7 H2O values = 126 libRadtran simulations. The dense 7-point H2O grid (0.3x-2.5x scene mean) accurately captures the nonlinear H2O continuum absorption in SWIR bands (1500-2500nm). Transmittance parameters (T_down, T_up) are interpolated in log-space, since ln(T) is nearly linear in H2O column, eliminating the systematic bias from linear interpolation on the convex exp(-tau) function. The 6S-style decomposition separates direct and diffuse transmittance components.

Generated LUTs are cached as `.npz` files in `COEFS/LUT/` and reused when scene geometry matches. Use `-c` to force regeneration.

## <span id="autotoc_md270" class="anchor"></span> Per-Pixel H2O Retrieval

Water vapor is retrieved per-pixel from the 940nm absorption band (ISOFIT-style). For each H2O value in the LUT grid, the observed radiance at 865nm (shoulder), 945nm (absorption), and 1040nm (shoulder) is inverted. The correct H2O produces a smooth continuum across the absorption feature.

## <span id="autotoc_md271" class="anchor"></span> ISOFIT-Inspired Processing Pipeline

When enabled, the LUT method applies the following processing chain:

<div class="fragment">

<div class="line">

1\. Load per-pixel maps (AOD, WVC, ozone, DEM)

</div>

<div class="line">

2\. Generate/load 3D LUT (7-point H2O grid)

</div>

<div class="line">

3\. SLIC superpixel segmentation on NIR band \[#1 superpixel\]

</div>

<div class="line">

4\. Smooth AOD/H2O via superpixels \[#1 superpixel\]

</div>

<div class="line">

5\. Calibrate path radiance + NIR transmittance \[dark target calibration\]

</div>

<div class="line">

6\. Retrieve per-pixel H2O from 940nm

</div>

<div class="line">

7\. Per-band loop:

</div>

<div class="line">

a\. Extract band, convert to TOA reflectance

</div>

<div class="line">

b\. LUT interpolation with per-pixel H2O \[log-space T interp\]

</div>

<div class="line">

c\. Path radiance calibration (VIS, \<1000nm)

</div>

<div class="line">

d\. NIR/SWIR transmittance correction (\>=700nm)

</div>

<div class="line">

e\. Algebraic inversion

</div>

<div class="line">

f\. In-loop adjacency correction \[#2 adjacency\]

</div>

<div class="line">

g\. Per-band uncertainty computation \[#4 uncertainty\]

</div>

<div class="line">

8\. After all bands:

</div>

<div class="line">

a\. Surface prior regularization / MAP blend \[#3/#5 surface prior\]

</div>

<div class="line">

b\. Model discrepancy added to uncertainty \[#6 discrepancy\]

</div>

<div class="line">

c\. Spectral polishing (on regularized data)

</div>

<div class="line">

d\. Write reflectance + uncertainty rasters

</div>

</div>

# <span id="autotoc_md272" class="anchor"></span> SMAC Coefficient Generation

SMAC uses 49 coefficients per spectral band to parameterize atmospheric transmission, scattering, and absorption. These coefficients are generated by fitting the SMAC analytical formulas to libRadtran radiative transfer simulations across a range of atmospheric conditions.

## <span id="autotoc_md273" class="anchor"></span> Pre-generated Coefficients

The `COEFS/` directory ships with coefficients at 10nm intervals from 350-2500nm for all four aerosol models (864 files total):

<div class="fragment">

<div class="line">

COEFS/

</div>

<div class="line">

├── CONTINENTAL/ coef_350nm_CONTINENTAL.dat ... coef_2500nm_CONTINENTAL.dat

</div>

<div class="line">

├── MARITIME/ coef_350nm_MARITIME.dat ... coef_2500nm_MARITIME.dat

</div>

<div class="line">

├── URBAN/ coef_350nm_URBAN.dat ... coef_2500nm_URBAN.dat

</div>

<div class="line">

└── DESERT/ coef_350nm_DESERT.dat ... coef_2500nm_DESERT.dat

</div>

</div>

At runtime, `find_coef_file()` selects the nearest available wavelength file (max 5nm mismatch with the 10nm grid).

## <span id="autotoc_md274" class="anchor"></span> Generating Coefficients with \<tt\>smac_coef_generator.py\</tt\>

The generator runs libRadtran simulations and uses `scipy.optimize.curve_fit` to fit the SMAC formulas. It requires **libRadtran** and **scipy**.

### <span id="autotoc_md275" class="anchor"></span> Single wavelength

<div class="fragment">

<div class="line">

\# Generate coefficients for 550nm, continental aerosol

</div>

<div class="line">

python3 lib/smac_coef_generator.py single 550 --aerosol continental --verbose

</div>

<div class="line">

</div>

<div class="line">

\# Specify output file and FWHM

</div>

<div class="line">

python3 lib/smac_coef_generator.py single 940 --fwhm 5 --output coef_940nm.dat --verbose

</div>

</div>

### <span id="autotoc_md276" class="anchor"></span> Batch generation (10nm resolution)

<div class="fragment">

<div class="line">

\# Default: 350-2500nm at 10nm steps, all four aerosol types

</div>

<div class="line">

python3 lib/smac_coef_generator.py batch

</div>

<div class="line">

</div>

<div class="line">

\# Custom range and step

</div>

<div class="line">

python3 lib/smac_coef_generator.py batch --min 400 --max 1000 --step 10

</div>

<div class="line">

</div>

<div class="line">

\# Single aerosol type

</div>

<div class="line">

python3 lib/smac_coef_generator.py batch --aerosol continental --verbose

</div>

</div>

### <span id="autotoc_md277" class="anchor"></span> Batch generation at 1nm resolution

For maximum spectral accuracy (e.g., narrow-band sensors or resolving sharp gas absorption features), generate at 1nm intervals:

<div class="fragment">

<div class="line">

\# All aerosol types, 1nm steps (350-2500nm)

</div>

<div class="line">

python3 lib/smac_coef_generator.py batch --min 350 --max 2500 --step 1

</div>

<div class="line">

</div>

<div class="line">

\# Single aerosol type for faster generation (~2h instead of ~8h)

</div>

<div class="line">

python3 lib/smac_coef_generator.py batch --min 350 --max 2500 --step 1 \\

</div>

<div class="line">

--aerosol continental --verbose

</div>

</div>

## <span id="autotoc_md278" class="anchor"></span> Runtime Generation with the \<tt\>-g\</tt\> Flag

Instead of using pre-generated files, coefficients can be generated on the fly from libRadtran during atmospheric correction. Generated coefficients are cached to the `COEFS/` directory for reuse:

<div class="fragment">

<div class="line">

i.hyper.smac input=toa_radiance output=surface_reflectance \\

</div>

<div class="line">

dem=elevation method=libradtran solar_zenith=30 \\

</div>

<div class="line">

aerosol_model=continental -g

</div>

</div>

# <span id="autotoc_md279" class="anchor"></span> Library API

The `lib/` package can be used independently:

<div class="fragment">

<div class="line">

<span class="keyword">from</span> lib <span class="keyword">import</span> smac, estimate_aod, estimate_wvc

</div>

<div class="line">

<span class="keyword">from</span> lib.lut <span class="keyword">import</span> AtmosphericLUT

</div>

<div class="line">

<span class="keyword">from</span> lib.surface_model <span class="keyword">import</span> SurfaceModel

</div>

<div class="line">

<span class="keyword">from</span> lib.uncertainty <span class="keyword">import</span> compute_reflectance_uncertainty, compute_model_discrepancy

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# LUT-based correction</span>

</div>

<div class="line">

lut = AtmosphericLUT.get_or_generate(

</div>

<div class="line">

sza=30, vza=0, phi=0, pressure=1013.25,

</div>

<div class="line">

aerosol_model=<span class="stringliteral">'continental'</span>, h2o=1.5, o3=0.3

</div>

<div class="line">

)

</div>

<div class="line">

R_atm, T_down, T_up, s = lut.interpolate(wavelength=550, aod=0.15, h2o=1.5)

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# Surface prior regularization</span>

</div>

<div class="line">

model = SurfaceModel(wavelengths)

</div>

<div class="line">

regularized = model.regularize(reflectance_stack, weight=0.1)

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# Model discrepancy</span>

</div>

<div class="line">

sigma_model = compute_model_discrepancy(wavelengths)

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# Load coefficients and apply SMAC</span>

</div>

<div class="line">

coef = smac.coeff(<span class="stringliteral">'COEFS/CONTINENTAL/coef_550nm_CONTINENTAL.dat'</span>)

</div>

<div class="line">

surface_refl = smac.smac_inv(toa_refl, theta_s, phi_s, theta_v, phi_v,

</div>

<div class="line">

pressure, taup550, uo3, uh2o, coef)

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# Estimate AOD (Dark Target with fallback chain)</span>

</div>

<div class="line">

aod_map, aod = estimate_aod(

</div>

<div class="line">

input_raster, dem, method=<span class="stringliteral">'auto'</span>,

</div>

<div class="line">

solar_zenith=30.0, view_zenith=0.0,

</div>

<div class="line">

solar_azimuth=180.0, view_azimuth=0.0,

</div>

<div class="line">

pressure=1013.25

</div>

<div class="line">

)

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# Estimate WVC (air mass-corrected, multi-band, weighted)</span>

</div>

<div class="line">

wvc_map, wvc = estimate_wvc(

</div>

<div class="line">

input_raster, dem, method=<span class="stringliteral">'average'</span>,

</div>

<div class="line">

solar_zenith=30.0, view_zenith=0.0

</div>

<div class="line">

)

</div>

</div>

# <span id="autotoc_md280" class="anchor"></span> Testing

<div class="fragment">

<div class="line">

\# Run all tests

</div>

<div class="line">

python -m pytest tests/ -v

</div>

<div class="line">

</div>

<div class="line">

\# Run specific test module

</div>

<div class="line">

python -m pytest tests/test_smac.py -v

</div>

</div>

Current test coverage: 23 tests covering:

- SMAC forward/inverse transforms
- Pressure altitude correction
- Round-trip accuracy
- Utility functions
- Atmospheric parameter estimation bounds

# <span id="autotoc_md281" class="anchor"></span> Algorithm Details

## <span id="autotoc_md282" class="anchor"></span> SMAC Equation

Surface reflectance rho is computed from TOA reflectance rho\* using:

<div class="fragment">

<div class="line">

rho = (rho\* - rho_atm) / (T_gas \* T_scat \* (1 + s\*rho))

</div>

</div>

Where:

- rho_atm = atmospheric path reflectance
- T_gas = gaseous transmission (H2O, O3, etc.)
- T_scat = scattering transmission (Rayleigh + aerosol)
- s = spherical albedo of atmosphere

## <span id="autotoc_md283" class="anchor"></span> LUT Inversion (6S-style)

The LUT method decomposes the atmosphere using two-albedo simulations:

<div class="fragment">

<div class="line">

R_atm = pi \* L_toa(albedo=0) / E0 \# path reflectance

</div>

<div class="line">

T_down = (E_dir + E_dif) / E0_toa \# downward transmittance

</div>

<div class="line">

s = (E_global(rho1) / E_global(0) - 1) / (rho1 \* E_global(rho1) / E_global(0))

</div>

<div class="line">

T_up = pi \* (L(rho1) - L(0)) \* (1 - s\*rho1) / (E0 \* rho1 \* T_down)

</div>

</div>

The inversion solves:

<div class="fragment">

<div class="line">

y = (rho_toa - R_atm) / (T_down \* T_up)

</div>

<div class="line">

rho_boa = y / (1 + s \* y)

</div>

</div>

## <span id="autotoc_md284" class="anchor"></span> Adjacency Effect Correction

Following Vermote et al. (1997), the total transmittance is decomposed into direct (Beer-Lambert) and diffuse components. The diffuse component picks up signal from the environmental reflectance (spatial average) rather than the pixel reflectance:

<div class="fragment">

<div class="line">

T_diff = clip(T_down\*T_up - T_dir, 0)

</div>

<div class="line">

r_env = spatial_average(r_boa, PSF_radius)

</div>

<div class="line">

correction = T_diff \* s \* (r_boa - r_env) / (1 - s\*r_env)

</div>

<div class="line">

r_adj = r_boa + correction

</div>

</div>

## <span id="autotoc_md285" class="anchor"></span> Aerosol Spectral Calibration

Three techniques reduce systematic NIR/SWIR reflectance bias:

1.  **Native Shettle/Fenn spectral shape**: Aerosol models use their internally consistent spectral properties from libRadtran's `aerosol_haze` directive, preserving the physically-based spectral variation of AOD.
2.  **Scene-retrieved Angstrom exponent**: The Dark Target algorithm derives the Angstrom exponent from the blue/red AOD ratio. This is used as the LUT parameter when no explicit override is provided.
3.  **NIR transmittance correction**: Dark vegetation targets at 860nm (known surface reflectance ~ 3.5 x rho_SWIR) provide an empirical transmittance correction applied to all bands \>= 700nm:
    <div class="fragment">

    <div class="line">

    t_corr = rho_retrieved(860nm) / rho_expected(860nm)

    </div>

    <div class="line">

    T_eff = T_down \* T_up \* t_corr

    </div>

    </div>

## <span id="autotoc_md286" class="anchor"></span> SWIR H2O Continuum Accuracy

The 7-point H2O grid with log-space transmittance interpolation addresses the nonlinear absorption in SWIR bands. Since T = exp(-tau) and tau is roughly proportional to H2O column, interpolating ln(T) rather than T eliminates the convexity bias that linear interpolation introduces. Testing shows this reduces transmittance interpolation error from up to 54% (old 3-point linear) to \<0.01% at strong SWIR absorption bands.

## <span id="autotoc_md287" class="anchor"></span> Surface Prior and MAP Estimate

The surface prior is a 3-component Gaussian mixture (vegetation, soil, water) with per-band diagonal covariance. The MAP estimate blends the observation with the prior:

<div class="fragment">

<div class="line">

r_map = (r_obs/sigma_obs^2 + r_prior/sigma_prior^2) / (1/sigma_obs^2 + 1/sigma_prior^2)

</div>

</div>

The measurement variance sigma_obs^2 includes instrument noise, AOD uncertainty, and model discrepancy. In bands with high uncertainty (e.g., gas absorption edges), the prior dominates; in clean bands, the observation dominates.

## <span id="autotoc_md288" class="anchor"></span> Uncertainty Propagation

Per-band reflectance uncertainty combines three sources in quadrature:

1.  **Instrument noise**: NEDL estimated from dark pixels, propagated as sigma_rfl = pi \* NEDL \* d^2 / (E0 \* cos(SZA) \* T_down \* T_up)
2.  **AOD uncertainty**: +/-0.04 AOD perturbation through the LUT inversion
3.  **Model discrepancy**: Per-band systematic RT error floor, empirically characterized (0.5% baseline, up to 2.5% at gas band edges)

## <span id="autotoc_md289" class="anchor"></span> AOD Estimation (Dark Target Algorithm)

Implements the MODIS Dark Target algorithm (Kaufman 1997, Levy 2007):

1.  **Band selection**: Blue (470nm), Red (660nm), NIR (860nm), SWIR (2130nm)
2.  **Dark Target pixel selection**: NDVI \> 0.1, SWIR in 0.01-0.25, 20th-50th percentile
3.  **Surface reflectance prediction**: rho_blue = 0.25 x rho_SWIR, rho_red = 0.50 x rho_SWIR
4.  **Single-scattering AOD inversion** with Henyey-Greenstein phase function
5.  **Angstrom exponent** from blue/red AOD ratio, scaled to 550nm. The retrieved exponent is used by the LUT method when no explicit override is provided.

Fallback chain: Dark Target -\> Dark Pixel -\> Constant (0.15)

## <span id="autotoc_md290" class="anchor"></span> WVC Estimation (Continuum-Removal Band Depth)

Uses continuum-removal band depth at the 940nm and 1130nm absorption features:

1.  **Widened absorption windows**: Shoulders in clean spectral regions
2.  **Multi-band averaging**: 3 bands per reference point for improved SNR
3.  **Air mass normalization**: Band depth / (1/cos(SZA) + 1/cos(VZA))
4.  **Physically-calibrated**: scale ~28 g/cm² (940nm), ~42 g/cm² (1130nm)
5.  **Weighted combination**: 940nm x0.7 normally; 1130nm x0.7 at high WVC

# <span id="autotoc_md291" class="anchor"></span> References

1.  Rahman, H., & Dedieu, G. (1994). SMAC: a simplified method for the atmospheric correction of satellite measurements in the solar spectrum. *International Journal of Remote Sensing*, 15(1), 123-143.
2.  Hagolle, O. SMAC Python implementation. <https://github.com/olivierhagolle/SMAC>
3.  libRadtran radiative transfer package. <https://www.libradtran.org/>
4.  Kaufman, Y.J., et al. (1997). Operational remote sensing of tropospheric aerosol over land from EOS moderate resolution imaging spectroradiometer. *Journal of Geophysical Research*, 102(D14), 17051-17067.
5.  Levy, R.C., et al. (2007). Second-generation operational algorithm: Retrieval of aerosol properties over land from inversion of Moderate Resolution Imaging Spectroradiometer spectral reflectance. *Journal of Geophysical Research*, 112, D13211.
6.  Gao, B.-C. & Goetz, A.F.H. (1990). Column atmospheric water vapor and vegetation liquid water retrievals from airborne imaging spectrometer data. *Journal of Geophysical Research*, 95(D4), 3549-3564.
7.  Thompson, D.R., et al. (2018). Optimal estimation for imaging spectrometer atmospheric correction. *Remote Sensing of Environment*, 216, 355-373. <https://doi.org/10.1016/j.rse.2018.07.003>
8.  Vermote, E.F., et al. (1997). Second simulation of the satellite signal in the solar spectrum, 6S: An overview. *IEEE Transactions on Geoscience and Remote Sensing*, 35(3), 675-686.

# <span id="autotoc_md292" class="anchor"></span> Authors

- **Original SMAC Algorithm**: H. Rahman and G. Dedieu (CESBIO)
- **GRASS GIS Implementation**: Yann Chemin <a href="#" onclick="location.href=&#39;mai&#39;+&#39;lto:&#39;+&#39;dr.&#39;+&#39;ya&#39;+&#39;nn.&#39;+&#39;ch&#39;+&#39;emi&#39;+&#39;n@&#39;+&#39;gma&#39;+&#39;il&#39;+&#39;.co&#39;+&#39;m&#39;; return false;">dr.ya<span class="obfuscator">.nosp@m.</span>nn.c<span class="obfuscator">.nosp@m.</span>hemin<span class="obfuscator">.nosp@m.</span>@gma<span class="obfuscator">.nosp@m.</span>il.co<span class="obfuscator">.nosp@m.</span>m</a>

# <span id="autotoc_md293" class="anchor"></span> License

This is free and unencumbered software released into the public domain.

Copyright (C) 2025 GRASS Development Team

Anyone is free to copy, modify, publish, use, compile, sell, or distribute this software, either in source code form or as a compiled binary, for any purpose, commercial or non-commercial, and by any means.

In jurisdictions that recognize copyright laws, the author or authors of this software dedicate any and all copyright interest in the software to the public domain. We make this dedication for the benefit of the public at large and to the detriment of our heirs and successors. We intend this dedication to be an overt act of relinquishment in perpetuity of all present and future rights to this software under copyright law.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

For more information, please refer to <https://unlicense.org/>

# <span id="autotoc_md294" class="anchor"></span> See Also

- [i.hyper.atcorr](https://github.com/yannforget/i.hyper.atcorr) - Companion GRASS add-on: full 6SV2.1 C port with BRDF surface models, custom Mie aerosol, and ISOFIT improvements. Use as a self-contained alternative to the libRadtran LUT backend.
- [i.atcorr](https://grass.osgeo.org/grass-stable/manuals/i.atcorr.html) - GRASS 6S-based atmospheric correction (multispectral)
- [i.vi](https://grass.osgeo.org/grass-stable/manuals/i.vi.html) - Vegetation indices
- [r3.in.xyz](https://grass.osgeo.org/grass-stable/manuals/r3.in.xyz.html) - Import 3D raster data
- [ISOFIT](https://github.com/isofit/isofit) - Imaging Spectrometer Optimal FITting

</div>

</div>

</div>

------------------------------------------------------------------------

<span class="small">Generated by [<img src="doxygen.svg" class="footer" width="104" height="31" alt="doxygen" />](https://www.doxygen.org/index.html) 1.9.8</span>
