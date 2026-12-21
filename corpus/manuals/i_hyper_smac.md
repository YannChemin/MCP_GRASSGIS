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

i.hyper.smac: Hyperspectral Atmospheric Correction Module

</div>

</div>

</div>

<div class="contents">

<div class="textblock">

# <span id="i_hyper_smac_overview" class="anchor"></span> Overview

The i.hyper.smac module provides advanced atmospheric correction capabilities for hyperspectral imagery using the Simplified Method for Atmospheric Correction (SMAC) enhanced with libRadtran DISORT calculations. This module implements state-of-the-art atmospheric correction algorithms including automatic aerosol and water vapor estimation, parallel processing, and OpenCL acceleration.

# <span id="i_hyper_smac_features" class="anchor"></span> Key Features

- **Full libRadtran DISORT Integration**: Multiple scattering atmospheric correction
- **Automatic AOD Estimation**: Dark Target retrieval algorithm
- **Water Vapor Retrieval**: Joint optimal estimation and band ratio methods
- **Smart LUT System**: Scene-specific Look-Up Table optimization (77% speedup)
- **Parallel Processing**: Multi-core LUT generation with automatic resource detection
- **OpenCL Acceleration**: GPU/CPU acceleration for atmospheric correction
- **Uncertainty Quantification**: Per-band uncertainty propagation
- **Adjacency Correction**: Point Spread Function based correction
- **Spectral Polishing**: ISOFIT-inspired spectral smoothing

# <span id="i_hyper_smac_architecture" class="anchor"></span> Architecture

## <span id="i_hyper_smac_arch_overview" class="anchor"></span> System Architecture

The module follows a modular architecture with clear separation of concerns:

<div class="fragment">

<div class="line">

i.hyper.smac (main module)

</div>

<div class="line">

├── Atmospheric Parameter Estimation

</div>

<div class="line">

│ ├── Dark Target AOD Retrieval

</div>

<div class="line">

│ ├── Water Vapor Content Retrieval

</div>

<div class="line">

│ └── Pressure Estimation from DEM

</div>

<div class="line">

├── LUT Generation and Management

</div>

<div class="line">

│ ├── Smart LUT System (smart_lut.py)

</div>

<div class="line">

│ ├── Parallel LUT Generator (parallel_lut.py)

</div>

<div class="line">

│ └── Standard LUT (lut.py)

</div>

<div class="line">

├── Atmospheric Correction Engine

</div>

<div class="line">

│ ├── OpenCL Accelerator (opencl_accelerator.py)

</div>

<div class="line">

│ ├── Spectral Polishing

</div>

<div class="line">

│ └── Adjacency Correction

</div>

<div class="line">

└── Uncertainty Quantification

</div>

<div class="line">

├── Error Propagation

</div>

<div class="line">

└── MAP Inversion

</div>

</div>

## <span id="i_hyper_smac_data_flow" class="anchor"></span> Data Flow

1.  **Input Processing**: Read hyperspectral 3D raster and metadata
2.  **Atmospheric Estimation**: Estimate AOD, water vapor, and pressure
3.  **LUT Generation**: Create or load optimized Look-Up Tables
4.  **Atmospheric Correction**: Apply correction using OpenCL acceleration
5.  **Post-Processing**: Apply spectral polishing and adjacency correction
6.  **Output Generation**: Write corrected data and uncertainty maps

# <span id="i_hyper_smac_algorithms" class="anchor"></span> Algorithms

## <span id="i_hyper_smac_aod_estimation" class="anchor"></span> Aerosol Optical Depth Estimation

The Dark Target algorithm implements the MODIS Dark Target approach:

<div class="fragment">

<div class="line">

<span class="keyword">def </span>estimate_aod_dark_target(blue_reflectance, red_reflectance,

</div>

<div class="line">

nir_reflectance, swir_reflectance,

</div>

<div class="line">

geometry, aerosol_model):

</div>

<div class="line">

<span class="stringliteral">"""</span>

</div>

<div class="line">

<span class="stringliteral"> Estimate AOD using Dark Target retrieval algorithm</span>

</div>

<div class="line">

<span class="stringliteral"> </span>

</div>

<div class="line">

<span class="stringliteral"> Algorithm steps:</span>

</div>

<div class="line">

<span class="stringliteral"> 1. Identify dark pixels using SWIR threshold</span>

</div>

<div class="line">

<span class="stringliteral"> 2. Filter by NDVI and reflectance ranges</span>

</div>

<div class="line">

<span class="stringliteral"> 3. Apply lookup table relationship</span>

</div>

<div class="line">

<span class="stringliteral"> 4. Estimate Angstrom exponent</span>

</div>

<div class="line">

<span class="stringliteral"> 5. Quality assessment</span>

</div>

<div class="line">

<span class="stringliteral"> """</span>

</div>

</div>

Key parameters:

- **SWIR threshold**: 0.01-0.25 reflectance for dark pixel selection
- **NDVI range**: 0.7-1.0 for vegetation masking
- **Blue/Red ratio**: Used for aerosol model selection

## <span id="i_hyper_smac_wv_retrieval" class="anchor"></span> Water Vapor Retrieval

Multiple retrieval methods are implemented:

1.  **Joint Optimal Estimation**: \[ \hat{w} =
    - \min_w \left\[ \|L\_{obs} - L\_{model}(w)\|^2\_{{\Sigma}^{-1}} + \|w - w\_{prior}\|^2\_{{\Sigma_w}^{-1}} \right\] \]
2.  **940nm Band Ratio**: \[ WVC = k \cdot \ln\left(\frac{\rho\_{ref}}{\rho\_{940}}\right) \]
3.  **1130nm Band Ratio**: Similar to 940nm method

## <span id="i_hyper_smac_smart_lut" class="anchor"></span> Smart LUT System

The Smart LUT system optimizes LUT generation based on scene characteristics:

<div class="fragment">

<div class="line">

<span class="keyword">def </span>get_smart_lut_config(scene_aod, precision_threshold=0.1):

</div>

<div class="line">

<span class="stringliteral">"""</span>

</div>

<div class="line">

<span class="stringliteral"> Generate scene-specific AOD grid</span>

</div>

<div class="line">

<span class="stringliteral"> </span>

</div>

<div class="line">

<span class="stringliteral"> Algorithm:</span>

</div>

<div class="line">

<span class="stringliteral"> 1. Determine AOD range based on scene value ± uncertainty</span>

</div>

<div class="line">

<span class="stringliteral"> 2. Calculate optimal grid points (3-5 points vs 13 standard)</span>

</div>

<div class="line">

<span class="stringliteral"> 3. Ensure scene AOD is included in grid</span>

</div>

<div class="line">

<span class="stringliteral"> 4. Optimize for coverage vs computational cost</span>

</div>

<div class="line">

<span class="stringliteral"> """</span>

</div>

</div>

Performance improvement:

- **Standard LUT**: 96 runs (13 AOD × 8 H2O × 2 albedo)
- **Smart LUT**: 36 runs (3-5 AOD × 6 H2O × 2 albedo)
- **Speedup**: ~77% reduction in computation time

## <span id="i_hyper_smac_opencl" class="anchor"></span> OpenCL Acceleration

The OpenCL accelerator implements atmospheric correction on GPU/CPU:

<div class="fragment">

<div class="line">

<span class="keyword">class </span>OpenCLAtmosphericCorrection:

</div>

<div class="line">

<span class="stringliteral">"""</span>

</div>

<div class="line">

<span class="stringliteral"> OpenCL kernel for atmospheric correction</span>

</div>

<div class="line">

<span class="stringliteral"> </span>

</div>

<div class="line">

<span class="stringliteral"> Kernel operations:</span>

</div>

<div class="line">

<span class="stringliteral"> 1. Load atmospheric coefficients from LUT</span>

</div>

<div class="line">

<span class="stringliteral"> 2. Interpolate for each pixel and wavelength</span>

</div>

<div class="line">

<span class="stringliteral"> 3. Apply atmospheric correction equation</span>

</div>

<div class="line">

<span class="stringliteral"> 4. Account for adjacency effects</span>

</div>

<div class="line">

<span class="stringliteral"> 5. Compute uncertainty propagation</span>

</div>

<div class="line">

<span class="stringliteral"> """</span>

</div>

</div>

Supported devices:

- **GPU**: NVIDIA, AMD, Intel GPUs
- **CPU**: Multi-core CPU acceleration
- **Memory management**: Automatic memory optimization

# <span id="i_hyper_smac_api" class="anchor"></span> API Reference

## <span id="i_hyper_smac_main_functions" class="anchor"></span> Main Functions

<div class="fragment">

<div class="line">

<span class="keyword">def </span>apply_lut_correction(input_raster, output_raster, bands,

</div>

<div class="line">

aod, water_vapor, ozone, pressure,

</div>

<div class="line">

solar_zenith, solar_azimuth,

</div>

<div class="line">

view_zenith, view_azimuth,

</div>

<div class="line">

aerosol_model='continental',

</div>

<div class="line">

smart_lut='auto',

</div>

<div class="line">

parallel_lut='auto',

</div>

<div class="line">

opencl_device='auto',

</div>

<div class="line">

\*kwargs):

</div>

<div class="line">

<span class="stringliteral">"""</span>

</div>

<div class="line">

<span class="stringliteral"> Main atmospheric correction function</span>

</div>

<div class="line">

<span class="stringliteral"> </span>

</div>

<div class="line">

<span class="stringliteral"> Parameters:</span>

</div>

<div class="line">

<span class="stringliteral"> -----------</span>

</div>

<div class="line">

<span class="stringliteral"> input_raster : str</span>

</div>

<div class="line">

<span class="stringliteral"> Input hyperspectral 3D raster name</span>

</div>

<div class="line">

<span class="stringliteral"> output_raster : str </span>

</div>

<div class="line">

<span class="stringliteral"> Output corrected 3D raster name</span>

</div>

<div class="line">

<span class="stringliteral"> bands : list</span>

</div>

<div class="line">

<span class="stringliteral"> List of band wavelength dictionaries</span>

</div>

<div class="line">

<span class="stringliteral"> aod : float</span>

</div>

<div class="line">

<span class="stringliteral"> Aerosol Optical Depth at 550nm</span>

</div>

<div class="line">

<span class="stringliteral"> water_vapor : float or str</span>

</div>

<div class="line">

<span class="stringliteral"> Water vapor content (g/cm²) or retrieval method</span>

</div>

<div class="line">

<span class="stringliteral"> ozone : float</span>

</div>

<div class="line">

<span class="stringliteral"> Ozone content (cm-atm)</span>

</div>

<div class="line">

<span class="stringliteral"> pressure : float</span>

</div>

<div class="line">

<span class="stringliteral"> Atmospheric pressure (hPa)</span>

</div>

<div class="line">

<span class="stringliteral"> solar_zenith : float</span>

</div>

<div class="line">

<span class="stringliteral"> Solar zenith angle (degrees)</span>

</div>

<div class="line">

<span class="stringliteral"> solar_azimuth : float</span>

</div>

<div class="line">

<span class="stringliteral"> Solar azimuth angle (degrees)</span>

</div>

<div class="line">

<span class="stringliteral"> view_zenith : float</span>

</div>

<div class="line">

<span class="stringliteral"> View zenith angle (degrees)</span>

</div>

<div class="line">

<span class="stringliteral"> view_azimuth : float</span>

</div>

<div class="line">

<span class="stringliteral"> View azimuth angle (degrees)</span>

</div>

<div class="line">

<span class="stringliteral"> aerosol_model : str</span>

</div>

<div class="line">

<span class="stringliteral"> Aerosol model type</span>

</div>

<div class="line">

<span class="stringliteral"> smart_lut : str</span>

</div>

<div class="line">

<span class="stringliteral"> Smart LUT mode ('auto', 'yes', 'no')</span>

</div>

<div class="line">

<span class="stringliteral"> parallel_lut : str</span>

</div>

<div class="line">

<span class="stringliteral"> Parallel LUT mode ('auto', 'enabled', 'disabled')</span>

</div>

<div class="line">

<span class="stringliteral"> opencl_device : str</span>

</div>

<div class="line">

<span class="stringliteral"> OpenCL device type ('auto', 'gpu', 'cpu')</span>

</div>

<div class="line">

<span class="stringliteral"> </span>

</div>

<div class="line">

<span class="stringliteral"> Returns:</span>

</div>

<div class="line">

<span class="stringliteral"> --------</span>

</div>

<div class="line">

<span class="stringliteral"> AtmosphericLUT object</span>

</div>

<div class="line">

<span class="stringliteral"> Generated or loaded atmospheric LUT</span>

</div>

<div class="line">

<span class="stringliteral"> """</span>

</div>

</div>

## <span id="i_hyper_smac_lut_classes" class="anchor"></span> LUT Classes

<div class="fragment">

<div class="line">

<span class="keyword">class </span>AtmosphericLUT:

</div>

<div class="line">

<span class="stringliteral">"""</span>

</div>

<div class="line">

<span class="stringliteral"> Atmospheric Look-Up Table for hyperspectral correction</span>

</div>

<div class="line">

<span class="stringliteral"> </span>

</div>

<div class="line">

<span class="stringliteral"> Attributes:</span>

</div>

<div class="line">

<span class="stringliteral"> -----------</span>

</div>

<div class="line">

<span class="stringliteral"> wavelengths : array</span>

</div>

<div class="line">

<span class="stringliteral"> Wavelength array (nm)</span>

</div>

<div class="line">

<span class="stringliteral"> aod_grid : array</span>

</div>

<div class="line">

<span class="stringliteral"> Aerosol Optical Depth grid</span>

</div>

<div class="line">

<span class="stringliteral"> h2o_grid : array</span>

</div>

<div class="line">

<span class="stringliteral"> Water vapor grid (g/cm²)</span>

</div>

<div class="line">

<span class="stringliteral"> r_atm : array</span>

</div>

<div class="line">

<span class="stringliteral"> Atmospheric reflectance (wavelength × AOD × H2O)</span>

</div>

<div class="line">

<span class="stringliteral"> t_down : array</span>

</div>

<div class="line">

<span class="stringliteral"> Downward transmittance</span>

</div>

<div class="line">

<span class="stringliteral"> t_up : array</span>

</div>

<div class="line">

<span class="stringliteral"> Upward transmittance</span>

</div>

<div class="line">

<span class="stringliteral"> s : array</span>

</div>

<div class="line">

<span class="stringliteral"> Spherical albedo</span>

</div>

<div class="line">

<span class="stringliteral"> """</span>

</div>

<div class="line">

</div>

<div class="line">

<span class="preprocessor">@classmethod</span>

</div>

<div class="line">

<span class="keyword">def </span>get_or_generate(cls, sza, vza, phi, pressure, aerosol_model,

</div>

<div class="line">

wl_min, wl_max, wl_step, h2o=None, o3=None,

</div>

<div class="line">

\*kwargs):

</div>

<div class="line">

<span class="stringliteral">"""</span>

</div>

<div class="line">

<span class="stringliteral"> Get cached LUT or generate new one</span>

</div>

<div class="line">

<span class="stringliteral"> </span>

</div>

<div class="line">

<span class="stringliteral"> Implements intelligent caching with scene-aware keys</span>

</div>

<div class="line">

<span class="stringliteral"> """</span>

</div>

</div>

## <span id="i_hyper_smac_smart_lut_classes" class="anchor"></span> Smart LUT Classes

<div class="fragment">

<div class="line">

<span class="keyword">class </span>SmartLUTManager:

</div>

<div class="line">

<span class="stringliteral">"""</span>

</div>

<div class="line">

<span class="stringliteral"> Smart LUT management system</span>

</div>

<div class="line">

<span class="stringliteral"> </span>

</div>

<div class="line">

<span class="stringliteral"> Methods:</span>

</div>

<div class="line">

<span class="stringliteral"> --------</span>

</div>

<div class="line">

<span class="stringliteral"> get_smart_lut_config(scene_aod, precision_threshold)</span>

</div>

<div class="line">

<span class="stringliteral"> Generate scene-specific AOD grid configuration</span>

</div>

<div class="line">

<span class="stringliteral"> </span>

</div>

<div class="line">

<span class="stringliteral"> should_regenerate_lut(scene_aod, cache_path, precision_threshold)</span>

</div>

<div class="line">

<span class="stringliteral"> Check if LUT regeneration is needed</span>

</div>

<div class="line">

<span class="stringliteral"> </span>

</div>

<div class="line">

<span class="stringliteral"> generate_cache_key(scene_parameters)</span>

</div>

<div class="line">

<span class="stringliteral"> Generate cache key for LUT storage</span>

</div>

<div class="line">

<span class="stringliteral"> """</span>

</div>

</div>

# <span id="i_hyper_smac_configuration" class="anchor"></span> Configuration

## <span id="i_hyper_smac_environment" class="anchor"></span> Environment Variables

- **GRASS_VERBOSE**: Control verbosity level (0-3)
- **LIBRADTRAN_PATH**: Path to libRadtran installation
- **OPENCL_DEVICE_TYPE**: Preferred OpenCL device type
- **SMART_LUT_CACHE_DIR**: Custom cache directory for smart LUTs

## <span id="i_hyper_smac_performance" class="anchor"></span> Performance Tuning

<div class="fragment">

<div class="line">

<span class="comment">\# Optimize for performance</span>

</div>

<div class="line">

performance_config = {

</div>

<div class="line">

<span class="stringliteral">'opencl_device'</span>: <span class="stringliteral">'gpu'</span>, <span class="comment">\# Use GPU acceleration</span>

</div>

<div class="line">

<span class="stringliteral">'opencl_memory'</span>: 2048, <span class="comment">\# 2GB GPU memory</span>

</div>

<div class="line">

<span class="stringliteral">'parallel_lut'</span>: <span class="stringliteral">'enabled'</span>, <span class="comment">\# Enable parallel LUT</span>

</div>

<div class="line">

<span class="stringliteral">'smart_lut'</span>: <span class="stringliteral">'yes'</span>, <span class="comment">\# Use smart LUT</span>

</div>

<div class="line">

<span class="stringliteral">'max_workers'</span>: <span class="stringliteral">'auto'</span>, <span class="comment">\# Auto-detect CPU cores</span>

</div>

<div class="line">

<span class="stringliteral">'resource_usage'</span>: 0.75 <span class="comment">\# Use 75% of resources</span>

</div>

<div class="line">

}

</div>

</div>

## <span id="i_hyper_smac_quality" class="anchor"></span> Quality Control

<div class="fragment">

<div class="line">

<span class="comment">\# Quality assessment parameters</span>

</div>

<div class="line">

quality_config = {

</div>

<div class="line">

<span class="stringliteral">'aod_uncertainty_threshold'</span>: 0.1, <span class="comment">\# AOD uncertainty threshold</span>

</div>

<div class="line">

<span class="stringliteral">'wvc_uncertainty_threshold'</span>: 0.2, <span class="comment">\# Water vapor uncertainty</span>

</div>

<div class="line">

<span class="stringliteral">'min_dark_pixels'</span>: 1000, <span class="comment">\# Minimum dark pixels for AOD</span>

</div>

<div class="line">

<span class="stringliteral">'spectral_polishing'</span>: <span class="keyword">True</span>, <span class="comment">\# Enable spectral polishing</span>

</div>

<div class="line">

<span class="stringliteral">'uncertainty_propagation'</span>: <span class="keyword">True</span> <span class="comment">\# Enable uncertainty estimation</span>

</div>

<div class="line">

}

</div>

</div>

# <span id="i_hyper_smac_examples" class="anchor"></span> Usage Examples

## <span id="i_hyper_smac_basic_example" class="anchor"></span> Basic Usage

<div class="fragment">

<div class="line">

<span class="comment">\# Basic atmospheric correction</span>

</div>

<div class="line">

gs.run_command(<span class="stringliteral">'i.hyper.smac'</span>,

</div>

<div class="line">

input=<span class="stringliteral">'hyperspectral_raw'</span>,

</div>

<div class="line">

output=<span class="stringliteral">'hyperspectral_corrected'</span>,

</div>

<div class="line">

dem=<span class="stringliteral">'elevation'</span>,

</div>

<div class="line">

solar_zenith=45.0,

</div>

<div class="line">

solar_azimuth=180.0,

</div>

<div class="line">

view_zenith=0.0,

</div>

<div class="line">

view_azimuth=0.0)

</div>

</div>

## <span id="i_hyper_smac_advanced_example" class="anchor"></span> Advanced Usage

<div class="fragment">

<div class="line">

<span class="comment">\# Advanced usage with all options</span>

</div>

<div class="line">

gs.run_command(<span class="stringliteral">'i.hyper.smac'</span>,

</div>

<div class="line">

input=<span class="stringliteral">'hyperspectral_raw'</span>,

</div>

<div class="line">

output=<span class="stringliteral">'hyperspectral_corrected'</span>,

</div>

<div class="line">

dem=<span class="stringliteral">'elevation'</span>,

</div>

<div class="line">

solar_zenith=45.0,

</div>

<div class="line">

solar_azimuth=180.0,

</div>

<div class="line">

view_zenith=0.0,

</div>

<div class="line">

view_azimuth=0.0,

</div>

<div class="line">

aod=0.2, <span class="comment">\# Manual AOD</span>

</div>

<div class="line">

water_vapor=<span class="stringliteral">'joint'</span>, <span class="comment">\# Auto water vapor</span>

</div>

<div class="line">

ozone=0.3, <span class="comment">\# Ozone content</span>

</div>

<div class="line">

aerosol_model=<span class="stringliteral">'continental'</span>, <span class="comment">\# Aerosol model</span>

</div>

<div class="line">

smart_lut=<span class="stringliteral">'yes'</span>, <span class="comment">\# Smart LUT</span>

</div>

<div class="line">

parallel_lut=<span class="stringliteral">'enabled'</span>, <span class="comment">\# Parallel processing</span>

</div>

<div class="line">

opencl_device=<span class="stringliteral">'gpu'</span>, <span class="comment">\# GPU acceleration</span>

</div>

<div class="line">

opencl_memory=2048, <span class="comment">\# GPU memory limit</span>

</div>

<div class="line">

adjacency_psf=1.0, <span class="comment">\# Adjacency correction</span>

</div>

<div class="line">

compute_uncertainty=<span class="keyword">True</span>, <span class="comment">\# Uncertainty estimation</span>

</div>

<div class="line">

output_uncertainty=<span class="stringliteral">'uncertainty_map'</span>,

</div>

<div class="line">

clear_lut_cache=<span class="keyword">False</span>) <span class="comment">\# Keep cache</span>

</div>

</div>

## <span id="i_hyper_smac_programmatic_example" class="anchor"></span> Programmatic Usage

<div class="fragment">

<div class="line">

<span class="keyword">import</span> grass.script <span class="keyword">as</span> gs

</div>

<div class="line">

<span class="keyword">from</span> i_hyper_lib <span class="keyword">import</span> lut, smart_lut

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# Direct API usage</span>

</div>

<div class="line">

atm_lut = smart_lut.get_smart_lut_or_generate(

</div>

<div class="line">

scene_aod=0.15,

</div>

<div class="line">

precision_threshold=0.05,

</div>

<div class="line">

sza=45.0, vza=0.0, phi=180.0,

</div>

<div class="line">

pressure=1013.25,

</div>

<div class="line">

aerosol_model=<span class="stringliteral">'continental'</span>,

</div>

<div class="line">

wl_min=400, wl_max=2500, wl_step=2,

</div>

<div class="line">

h2o=1.5, o3=0.3,

</div>

<div class="line">

parallel=<span class="keyword">True</span>,

</div>

<div class="line">

max_workers=8

</div>

<div class="line">

)

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# Apply correction manually</span>

</div>

<div class="line">

corrected_data = apply_atmospheric_correction(

</div>

<div class="line">

radiance_data, atm_lut, geometry

</div>

<div class="line">

)

</div>

</div>

# <span id="i_hyper_smac_troubleshooting" class="anchor"></span> Troubleshooting

## <span id="i_hyper_smac_common_issues" class="anchor"></span> Common Issues

1.  **libRadtran not found**:
    - Install libRadtran: `sudo apt-get install libradtran-dev`
    - Set LIBRADTRAN_PATH environment variable
2.  **OpenCL initialization fails**:
    - Install OpenCL drivers for GPU
    - Fall back to CPU: `opencl_device=cpu`
3.  **Memory errors**:
    - Reduce OpenCL memory: `opencl_memory=512`
    - Use smaller LUT: `smart_lut=yes`
4.  **Slow performance**:
    - Enable smart LUT: `smart_lut=yes`
    - Enable parallel processing: `parallel_lut=enabled`
    - Use GPU acceleration: `opencl_device=gpu`

## <span id="i_hyper_smac_debug_mode" class="anchor"></span> Debug Mode

<div class="fragment">

<div class="line">

<span class="comment">\# Enable verbose output</span>

</div>

<div class="line">

gs.run_command(<span class="stringliteral">'i.hyper.smac'</span>,

</div>

<div class="line">

input=<span class="stringliteral">'hyperspectral'</span>,

</div>

<div class="line">

output=<span class="stringliteral">'corrected'</span>,

</div>

<div class="line">

dem=<span class="stringliteral">'elevation'</span>,

</div>

<div class="line">

solar_zenith=45,

</div>

<div class="line">

flags=<span class="stringliteral">'v'</span>) <span class="comment">\# Verbose mode</span>

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# Set environment variable for debugging</span>

</div>

<div class="line">

os.environ\[<span class="stringliteral">'GRASS_VERBOSE'</span>\] = <span class="stringliteral">'3'</span> <span class="comment">\# Maximum verbosity</span>

</div>

</div>

# <span id="i_hyper_smac_references" class="anchor"></span> References

- Vermote, E., Tanre, D., Deuze, J.L., Herman, M., & Morcrette, J.J. (1997). Second simulation of the satellite signal in the solar spectrum (6S). IEEE Transactions on Geoscience and Remote Sensing, 35(3), 675-686.
- Levy, R.C., Remer, L.A., & Dubovik, O. (2007). Global aerosol optical properties and application to MODIS aerosol retrieval over land. Journal of Geophysical Research, 112(D13).
- Thompson, D.R., Cawse-Nicholson, K., Erickson, Z., Fichot, C., Frankenberg, C., Gao, B.C., et al. (2018). ISOFIT: A full-physics, optimal estimation retrieval package for remote sensing. Journal of Quantitative Spectroscopy and Radiative Transfer, 213, 1-14.
- Mayer, B., & Kylling, A. (2005). Technical note: The libRadtran software package for radiative transfer calculations - description and examples of use. Atmospheric Chemistry and Physics, 5, 1855-1877.

# <span id="i_hyper_smac_credits" class="anchor"></span> Credits

- **Yann Chemin**: Module development and maintenance
- **GRASS Development Team**: Framework and testing infrastructure
- **libRadtran Team**: Radiative transfer modeling
- **ISOFIT Team**: Algorithm inspiration and validation

# <span id="i_hyper_smac_license" class="anchor"></span> License

This program is free software under the GNU General Public License (\>=v2). Read the file COPYING that comes with GRASS for details.

</div>

</div>

</div>

------------------------------------------------------------------------

<span class="small">Generated by [<img src="doxygen.svg" class="footer" width="104" height="31" alt="doxygen" />](https://www.doxygen.org/index.html) 1.9.8</span>
