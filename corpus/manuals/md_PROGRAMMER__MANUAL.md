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

i.hyper.smac Programmer Manual

</div>

</div>

</div>

<div class="contents">

<div class="textblock">

<span id="autotoc_md199" class="anchor"></span>

# <span id="autotoc_md200" class="anchor"></span> Table of Contents

1.  Overview
2.  Installation
3.  Architecture
4.  API Reference
5.  Testing
6.  Performance Optimization
7.  Troubleshooting
8.  Contributing

# <span id="autotoc_md201" class="anchor"></span> Overview

The `i.hyper.smac` module provides advanced atmospheric correction capabilities for hyperspectral imagery using the Simplified Method for Atmospheric Correction (SMAC) enhanced with libRadtran DISORT calculations. This module implements state-of-the-art atmospheric correction algorithms including automatic aerosol and water vapor estimation, parallel processing, and OpenCL acceleration.

## <span id="autotoc_md202" class="anchor"></span> Key Features

- **Full libRadtran DISORT Integration**: Multiple scattering atmospheric correction
- **Automatic AOD Estimation**: Dark Target retrieval algorithm
- **Water Vapor Retrieval**: Joint optimal estimation and band ratio methods
- **Smart LUT System**: Scene-specific Look-Up Table optimization (77% speedup)
- **Parallel Processing**: Multi-core LUT generation with automatic resource detection
- **OpenCL Acceleration**: GPU/CPU acceleration for atmospheric correction
- **Uncertainty Quantification**: Per-band uncertainty propagation
- **Adjacency Correction**: Point Spread Function based correction
- **Spectral Polishing**: ISOFIT-inspired spectral smoothing

# <span id="autotoc_md203" class="anchor"></span> Installation

## <span id="autotoc_md204" class="anchor"></span> System Requirements

- **GRASS GIS**: Version 8.0 or higher
- **Python**: 3.7 or higher
- **libRadtran**: For atmospheric modeling
- **OpenCL**: For GPU acceleration (optional)

## <span id="autotoc_md205" class="anchor"></span> Dependencies

<div class="fragment">

<div class="line">

\# Ubuntu/Debian

</div>

<div class="line">

sudo apt-get install grass grass-dev libradtran-dev libopencl-dev

</div>

<div class="line">

</div>

<div class="line">

\# Python dependencies

</div>

<div class="line">

pip install numpy scipy pyopencl netcdf4 h5py

</div>

</div>

## <span id="autotoc_md206" class="anchor"></span> Module Installation

<div class="fragment">

<div class="line">

\# Clone repository

</div>

<div class="line">

git clone https://github.com/YannChemin/i.hyper.smac.git

</div>

<div class="line">

cd i.hyper.smac

</div>

<div class="line">

</div>

<div class="line">

\# Install module

</div>

<div class="line">

make install

</div>

<div class="line">

</div>

<div class="line">

\# Test installation

</div>

<div class="line">

make test

</div>

</div>

# <span id="autotoc_md207" class="anchor"></span> Architecture

## <span id="autotoc_md208" class="anchor"></span> System Architecture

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

## <span id="autotoc_md209" class="anchor"></span> Data Flow

1.  **Input Processing**: Read hyperspectral 3D raster and metadata
2.  **Atmospheric Estimation**: Estimate AOD, water vapor, and pressure
3.  **LUT Generation**: Create or load optimized Look-Up Tables
4.  **Atmospheric Correction**: Apply correction using OpenCL acceleration
5.  **Post-Processing**: Apply spectral polishing and adjacency correction
6.  **Output Generation**: Write corrected data and uncertainty maps

# <span id="autotoc_md210" class="anchor"></span> API Reference

## <span id="autotoc_md211" class="anchor"></span> Main Functions

### <span id="autotoc_md212" class="anchor"></span> \<tt\>apply_lut_correction()\</tt\>

Main atmospheric correction function.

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

\*\*kwargs):

</div>

<div class="line">

<span class="stringliteral">"""</span>

</div>

<div class="line">

<span class="stringliteral"> Apply atmospheric correction to hyperspectral data</span>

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

## <span id="autotoc_md213" class="anchor"></span> LUT Classes

### <span id="autotoc_md214" class="anchor"></span> \<tt\>AtmosphericLUT\</tt\>

Atmospheric Look-Up Table for hyperspectral correction.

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

\*\*kwargs):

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

### <span id="autotoc_md215" class="anchor"></span> \<tt\>SmartLUTManager\</tt\>

Smart LUT management system.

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

# <span id="autotoc_md216" class="anchor"></span> Testing

## <span id="autotoc_md217" class="anchor"></span> Test Suite Structure

<div class="fragment">

<div class="line">

testsuite/

</div>

<div class="line">

├── test_i_hyper_smac.py \# Main unit test file

</div>

<div class="line">

├── run_tests.py \# Comprehensive test runner

</div>

<div class="line">

├── generate_test_data.py \# Test data generator

</div>

<div class="line">

├── Makefile \# GRASS make integration

</div>

<div class="line">

└── README.md \# Test documentation

</div>

</div>

## <span id="autotoc_md218" class="anchor"></span> Running Tests

<div class="fragment">

<div class="line">

\# Run all tests

</div>

<div class="line">

make test-all

</div>

<div class="line">

</div>

<div class="line">

\# Run specific test categories

</div>

<div class="line">

make test-unit \# Unit tests only

</div>

<div class="line">

make test-integration \# Integration tests only

</div>

<div class="line">

make test-performance \# Performance tests only

</div>

<div class="line">

</div>

<div class="line">

\# Generate test coverage

</div>

<div class="line">

make test-coverage

</div>

<div class="line">

</div>

<div class="line">

\# Run with custom test data

</div>

<div class="line">

cd testsuite

</div>

<div class="line">

python run_tests.py --test-data /path/to/test/data

</div>

</div>

## <span id="autotoc_md219" class="anchor"></span> Test Categories

### <span id="autotoc_md220" class="anchor"></span> Unit Tests

- **Basic Functionality**: Module existence and basic operations
- **Parameter Validation**: Input validation and error handling
- **AOD Estimation**: Dark Target algorithm testing
- **Water Vapor Retrieval**: Multiple retrieval methods
- **Smart LUT System**: Performance optimization validation
- **OpenCL Acceleration**: GPU/CPU acceleration testing

### <span id="autotoc_md221" class="anchor"></span> Integration Tests

- **End-to-End Workflows**: Complete atmospheric correction pipelines
- **Output Generation**: File creation and verification
- **Error Handling**: Graceful failure and recovery

### <span id="autotoc_md222" class="anchor"></span> Performance Tests

- **Smart LUT vs Standard LUT**: ~77% speedup validation
- **Parallel vs Serial Processing**: Multi-core acceleration
- **OpenCL vs CPU**: GPU acceleration benchmarks

# <span id="autotoc_md223" class="anchor"></span> Performance Optimization

## <span id="autotoc_md224" class="anchor"></span> Smart LUT System

The Smart LUT system optimizes LUT generation based on scene characteristics:

<div class="fragment">

<div class="line">

<span class="comment">\# Standard LUT: 96 runs (13 AOD × 8 H2O × 2 albedo)</span>

</div>

<div class="line">

<span class="comment">\# Smart LUT: 36 runs (3-5 AOD × 6 H2O × 2 albedo)</span>

</div>

<div class="line">

<span class="comment">\# Speedup: ~77% reduction in computation time</span>

</div>

</div>

## <span id="autotoc_md225" class="anchor"></span> Parallel Processing

Multi-core LUT generation with automatic resource detection:

<div class="fragment">

<div class="line">

<span class="comment">\# Enable parallel processing</span>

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

parallel_lut=<span class="stringliteral">'enabled'</span>,

</div>

<div class="line">

max_workers=<span class="stringliteral">'auto'</span>)

</div>

</div>

## <span id="autotoc_md226" class="anchor"></span> OpenCL Acceleration

GPU/CPU acceleration for atmospheric correction:

<div class="fragment">

<div class="line">

<span class="comment">\# GPU acceleration</span>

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

opencl_device=<span class="stringliteral">'gpu'</span>,

</div>

<div class="line">

opencl_memory=2048)

</div>

</div>

# <span id="autotoc_md227" class="anchor"></span> Troubleshooting

## <span id="autotoc_md228" class="anchor"></span> Common Issues

### <span id="autotoc_md229" class="anchor"></span> libRadtran not found

<div class="fragment">

<div class="line">

\# Install libRadtran

</div>

<div class="line">

sudo apt-get install libradtran-dev

</div>

<div class="line">

</div>

<div class="line">

\# Set environment variable

</div>

<div class="line">

export LIBRADTRAN_PATH=/usr/local/lib

</div>

</div>

### <span id="autotoc_md230" class="anchor"></span> OpenCL initialization fails

<div class="fragment">

<div class="line">

\# Install OpenCL drivers

</div>

<div class="line">

sudo apt-get install opencl-headers ocl-icd-opencl-dev

</div>

<div class="line">

</div>

<div class="line">

\# Use CPU fallback

</div>

<div class="line">

gs.run_command('i.hyper.smac', opencl_device='cpu')

</div>

</div>

### <span id="autotoc_md231" class="anchor"></span> Memory errors

<div class="fragment">

<div class="line">

\# Reduce memory usage

</div>

<div class="line">

gs.run_command('i.hyper.smac', opencl_memory=512)

</div>

</div>

## <span id="autotoc_md232" class="anchor"></span> Debug Mode

<div class="fragment">

<div class="line">

\# Enable verbose output

</div>

<div class="line">

export GRASS_VERBOSE=3

</div>

<div class="line">

</div>

<div class="line">

\# Run with debugging

</div>

<div class="line">

gs.run_command('i.hyper.smac', flags='v')

</div>

</div>

# <span id="autotoc_md233" class="anchor"></span> Contributing

## <span id="autotoc_md234" class="anchor"></span> Development Setup

<div class="fragment">

<div class="line">

\# Clone repository

</div>

<div class="line">

git clone https://github.com/YannChemin/i.hyper.smac.git

</div>

<div class="line">

cd i.hyper.smac

</div>

<div class="line">

</div>

<div class="line">

\# Install development dependencies

</div>

<div class="line">

pip install -r requirements-dev.txt

</div>

<div class="line">

</div>

<div class="line">

\# Run tests

</div>

<div class="line">

make test-all

</div>

</div>

## <span id="autotoc_md235" class="anchor"></span> Code Style

Follow GRASS GIS coding standards:

- **Python**: PEP 8 with 4-space indentation
- **Documentation**: Doxygen format for C/C++, docstrings for Python
- **Testing**: Comprehensive test coverage required

## <span id="autotoc_md236" class="anchor"></span> Submitting Changes

1.  Fork repository
2.  Create feature branch
3.  Add tests for new functionality
4.  Ensure all tests pass
5.  Submit pull request

## <span id="autotoc_md237" class="anchor"></span> Test Coverage

Maintain high test coverage:

<div class="fragment">

<div class="line">

\# Generate coverage report

</div>

<div class="line">

make test-coverage

</div>

<div class="line">

</div>

<div class="line">

\# View coverage report

</div>

<div class="line">

open testsuite/htmlcov/index.html

</div>

</div>

# <span id="autotoc_md238" class="anchor"></span> References

- Vermote, E., et al. (1997). Second simulation of the satellite signal in the solar spectrum (6S). IEEE TGRS.
- Levy, R.C., et al. (2007). Global aerosol optical properties and application to MODIS aerosol retrieval over land. JGR.
- Thompson, D.R., et al. (2018). ISOFIT: A full-physics, optimal estimation retrieval package for remote sensing. JQSRT.
- Mayer, B., & Kylling, A. (2005). Technical note: The libRadtran software package for radiative transfer calculations. ACP.

# <span id="autotoc_md239" class="anchor"></span> License

This program is free software under GNU General Public License (\>=v2). Read the file COPYING that comes with GRASS for details.

# <span id="autotoc_md240" class="anchor"></span> Support

- **GRASS GIS Website**: <https://grass.osgeo.org>
- **Documentation**: <https://grass.osgeo.org/documentation/>
- **Mailing List**: <a href="#" onclick="location.href=&#39;mai&#39;+&#39;lto:&#39;+&#39;gra&#39;+&#39;ss&#39;+&#39;-de&#39;+&#39;v@&#39;+&#39;lis&#39;+&#39;ts&#39;+&#39;.os&#39;+&#39;ge&#39;+&#39;o.o&#39;+&#39;rg&#39;; return false;">grass<span class="obfuscator">.nosp@m.</span>-dev<span class="obfuscator">.nosp@m.</span>@list<span class="obfuscator">.nosp@m.</span>s.os<span class="obfuscator">.nosp@m.</span>geo.o<span class="obfuscator">.nosp@m.</span>rg</a>
- **Issue Tracker**: <https://github.com/YannChemin/i.hyper.smac/issues>

</div>

</div>

</div>

------------------------------------------------------------------------

<span class="small">Generated by [<img src="doxygen.svg" class="footer" width="104" height="31" alt="doxygen" />](https://www.doxygen.org/index.html) 1.9.8</span>
