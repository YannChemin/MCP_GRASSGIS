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

i.hyper.smac - Apply SMAC atmospheric correction to hyperspectral imagery

</div>

</div>

</div>

<div class="contents">

<div class="textblock">

<span id="autotoc_md0" class="anchor"></span>

# <span id="autotoc_md1" class="anchor"></span> DESCRIPTION

`i.hyper.smac` applies atmospheric correction to hyperspectral imagery using the SMAC (Simplified Method for Atmospheric Correction) algorithm enhanced with libRadtran-based Look-Up Tables (LUTs). The module supports:

- **Full multiple-scattering** atmospheric correction via libRadtran DISORT
- **Parallel LUT generation** using 75% of available CPU resources
- **OpenCL acceleration** for atmospheric correction pixel processing
- **Spectral polishing** to remove outlier bands
- **Uncertainty quantification** for atmospheric correction results
- **Multiple sensor support** with pre-configured parameters

# <span id="autotoc_md2" class="anchor"></span> KEY FEATURES

## <span id="autotoc_md3" class="anchor"></span> Parallel LUT Generation (NEW)

- **75% Resource Usage**: Automatically uses 75% of available CPU resources
- **Smart Detection**: Auto-detects optimal worker count based on CPU cores and RAM
- **Memory Aware**: Considers system RAM constraints for uvspec processes
- **Performance**: 6x speedup on 8-core systems vs sequential
- **CPU-only**: uvspec runs on CPU with multiple parallel processes

## <span id="autotoc_md4" class="anchor"></span> OpenCL Acceleration for Atmospheric Correction

- **Two-Stage Process**: LUT generation (CPU) + Atmospheric correction (OpenCL)
- **Device Selection**: Auto, GPU, or CPU OpenCL devices for correction stage
- **Memory Management**: Configurable memory limits for OpenCL kernels
- **Fallback**: Automatic CPU OpenCL fallback if GPU unavailable
- **Note**: uvspec itself is CPU-only; OpenCL accelerates pixel processing

# <span id="autotoc_md5" class="anchor"></span> ARCHITECTURE

## <span id="autotoc_md6" class="anchor"></span> Two-Stage Atmospheric Correction Process

**Stage 1: LUT Generation (CPU-only)**

<div class="fragment">

<div class="line">

\# Multiple uvspec processes run in parallel on CPU

</div>

<div class="line">

uvspec \< input_1.inp \# Process 1: AOD=0.0, H2O=0.3, Albedo=0.0

</div>

<div class="line">

uvspec \< input_2.inp \# Process 2: AOD=0.1, H2O=0.3, Albedo=0.0

</div>

<div class="line">

uvspec \< input_3.inp \# Process 3: AOD=0.3, H2O=0.3, Albedo=0.0

</div>

<div class="line">

\# ... (96 total combinations)

</div>

</div>

- **libRadtran uvspec** calculates radiative transfer
- **Multiple CPU cores** run different parameter combinations
- **Generates complete lookup table** for all atmospheric conditions

**Stage 2: Atmospheric Correction (OpenCL)**

<div class="fragment">

<div class="line">

\# OpenCL kernels apply LUT to hyperspectral data

</div>

<div class="line">

opencl_kernel_process_pixels(lut_data, hyperspectral_image)

</div>

</div>

- **OpenCL kernels** process millions of pixels in parallel
- **GPU or CPU OpenCL** devices can be used
- **Applies pre-computed LUT** to actual scene data

# <span id="autotoc_md7" class="anchor"></span> USAGE

## <span id="autotoc_md8" class="anchor"></span> Basic Atmospheric Correction

<div class="fragment">

<div class="line">

i.hyper.smac input=hyperspectral output=corrected dem=elevation

</div>

</div>

## <span id="autotoc_md9" class="anchor"></span> Advanced Configuration with Parallel Processing

<div class="fragment">

<div class="line">

i.hyper.smac input=hyperspectral output=corrected dem=elevation \\

</div>

<div class="line">

solar_zenith=40 solar_azimuth=130 view_zenith=50 view_azimuth=100 \\

</div>

<div class="line">

sensor=TANAGER aerosol_model=urban water_vapor=joint \\

</div>

<div class="line">

parallel_lut=auto -c

</div>

</div>

## <span id="autotoc_md10" class="anchor"></span> GPU Acceleration

<div class="fragment">

<div class="line">

i.hyper.smac input=hyperspectral output=corrected dem=elevation \\

</div>

<div class="line">

opencl_device=gpu opencl_memory=2048

</div>

</div>

# <span id="autotoc_md11" class="anchor"></span> PARAMETERS

## <span id="autotoc_md12" class="anchor"></span> Required Parameters

- **input** - Input hyperspectral 3D raster map
- **output** - Output atmospherically corrected 3D raster map  
- **dem** - Digital Elevation Model in meters

## <span id="autotoc_md13" class="anchor"></span> Atmospheric Parameters

- **aod** - Aerosol Optical Depth at 550nm (auto-estimated if not provided)
- **water_vapor** - Water vapor content (g/cm²) or estimation method
- **aerosol_model** - Aerosol type (continental, maritime, urban, desert)
- **pressure** - Atmospheric pressure (hPa)
- **ozone** - Ozone content (cm-atm, default: 0.3)

## <span id="autotoc_md14" class="anchor"></span> Geometric Parameters

- **solar_zenith** - Solar zenith angle in degrees
- **solar_azimuth** - Solar azimuth angle in degrees (default: 0)
- **view_zenith** - View zenith angle in degrees (default: 0)
- **view_azimuth** - View azimuth angle in degrees (default: 0)

## <span id="autotoc_md15" class="anchor"></span> Performance Parameters

- **parallel_lut** - Parallel LUT generation (auto, enabled, disabled)
  - **auto**: Use 75% of resources, auto-detect GPU/CPU (default)
  - **enabled**: Force parallel processing with 75% resources
  - **disabled**: Sequential processing (single core)
- **opencl_device** - OpenCL device type (auto, gpu, cpu)
- **opencl_memory** - OpenCL memory limit in MB (default: 1024)

## <span id="autotoc_md16" class="anchor"></span> Sensor Configuration

- **sensor** - Pre-configured sensor parameters:
  - PRISMA, AVIRIS, AVIRIS_NG, HYPERION, ENMAP
  - OSK_GHOST, PIXXEL, ESPER, IPERLITE
  - KUVASPACE_23, KUVASPACE_32
  - WYVERN_23, WYVERN_32, HYP4U, TANAGER

## <span id="autotoc_md17" class="anchor"></span> Advanced Options

- **adjacency_psf** - Adjacency effect PSF radius in km (default: 0)
- **output_uncertainty** - Uncertainty output raster (requires -u flag)

# <span id="autotoc_md18" class="anchor"></span> FLAGS

- **-k** - Keep temporary bands
- **-p** - Apply spectral polishing to remove outlier bands
- **-c** - Clear cached LUT and regenerate from libRadtran
- **-u** - Compute per-band reflectance uncertainty
- **–overwrite** - Overwrite existing output files

# <span id="autotoc_md19" class="anchor"></span> PERFORMANCE OPTIMIZATION

## <span id="autotoc_md20" class="anchor"></span> Parallel LUT Generation

The module automatically uses 75% of available resources:

| System Cores | Workers Used | Speedup |
|--------------|--------------|---------|
| 4 cores      | 3 workers    | 3x      |
| 8 cores      | 6 workers    | 6x      |
| 16 cores     | 12 workers   | 12x     |

## <span id="autotoc_md21" class="anchor"></span> Resource Usage Examples

<div class="fragment">

<div class="line">

\# Default: 75% resources, auto-detect

</div>

<div class="line">

i.hyper.smac input=rad output=smac dem=DEM parallel_lut=auto

</div>

<div class="line">

</div>

<div class="line">

\# Force enable parallel processing

</div>

<div class="line">

i.hyper.smac input=rad output=smac dem=DEM parallel_lut=enabled

</div>

<div class="line">

</div>

<div class="line">

\# Disable for debugging

</div>

<div class="line">

i.hyper.smac input=rad output=smac dem=DEM parallel_lut=disabled

</div>

</div>

## <span id="autotoc_md22" class="anchor"></span> GPU Acceleration

<div class="fragment">

<div class="line">

\# Auto-detect GPU

</div>

<div class="line">

i.hyper.smac input=rad output=smac dem=DEM opencl_device=auto

</div>

<div class="line">

</div>

<div class="line">

\# Force GPU usage

</div>

<div class="line">

i.hyper.smac input=rad output=smac dem=DEM opencl_device=gpu

</div>

<div class="line">

</div>

<div class="line">

\# Increase GPU memory

</div>

<div class="line">

i.hyper.smac input=rad output=smac dem=DEM opencl_memory=2048

</div>

</div>

# <span id="autotoc_md23" class="anchor"></span> EXAMPLES

## <span id="autotoc_md24" class="anchor"></span> Basic Usage with Auto-Detection

<div class="fragment">

<div class="line">

\# Automatic atmospheric correction with 75% parallel resources

</div>

<div class="line">

i.hyper.smac input=PRISMA_L1C output=PRISMA_L2A dem=SRTM \\

</div>

<div class="line">

sensor=PRISMA water_vapor=joint -c

</div>

</div>

## <span id="autotoc_md25" class="anchor"></span> Advanced Configuration

<div class="fragment">

<div class="line">

\# Full configuration with parallel processing and GPU acceleration

</div>

<div class="line">

i.hyper.smac input=AVIRIS_NG output=AVIRIS_NG_corrected dem=DEM \\

</div>

<div class="line">

solar_zenith=35.2 solar_azimuth=145.8 \\

</div>

<div class="line">

view_zenith=15.5 view_azimuth=90.3 \\

</div>

<div class="line">

aerosol_model=maritime water_vapor=1.2 \\

</div>

<div class="line">

parallel_lut=enabled opencl_device=gpu \\

</div>

<div class="line">

opencl_memory=2048 -p -u

</div>

</div>

## <span id="autotoc_md26" class="anchor"></span> Batch Processing

<div class="fragment">

<div class="line">

\# Process multiple scenes with optimal settings

</div>

<div class="line">

for scene in scene1 scene2 scene3; do

</div>

<div class="line">

i.hyper.smac input=\${scene}\_raw output=\${scene}\_corrected dem=DEM \\

</div>

<div class="line">

sensor=TANAGER parallel_lut=auto -c --overwrite

</div>

<div class="line">

done

</div>

</div>

# <span id="autotoc_md27" class="anchor"></span> NOTES

## <span id="autotoc_md28" class="anchor"></span> LUT Generation

- **First Run**: Requires libRadtran LUT generation (~10-20 minutes with 75% parallel)
- **Subsequent Runs**: Uses cached LUTs (~1-2 minutes)
- **Force Regenerate**: Use -c flag to regenerate LUTs
- **Parallel Speed**: 75% resource usage provides optimal balance

## <span id="autotoc_md29" class="anchor"></span> Memory Requirements

- **Sequential**: ~200MB per uvspec process
- **Parallel**: 75% of available RAM for LUT generation
- **GPU**: Additional 500MB-2GB for OpenCL processing

## <span id="autotoc_md30" class="anchor"></span> Compatibility

- **GRASS GIS**: Version 8.0+
- **Python**: 3.8+
- **libRadtran**: 2.0+
- **OpenCL**: Optional for GPU acceleration

# <span id="autotoc_md31" class="anchor"></span> AUTHORS

`i.hyper.smac` was developed by the GRASS GIS hyperspectral team with contributions from the atmospheric correction and parallel computing communities.

# <span id="autotoc_md32" class="anchor"></span> SEE ALSO

- `i.hyper.import` - Import hyperspectral data
- `i.hyper.spectral` - Spectral analysis tools
- `r.in.gdal` - Import raster data
- libRadtran documentation for atmospheric modeling

# <span id="autotoc_md33" class="anchor"></span> COPYRIGHT

\(C\) 2024-2026 GRASS GIS Development Team

This program is free software under the GNU General Public License (\>=v2). Read the file COPYING that comes with GRASS for details.

</div>

</div>

</div>

------------------------------------------------------------------------

<span class="small">Generated by [<img src="doxygen.svg" class="footer" width="104" height="31" alt="doxygen" />](https://www.doxygen.org/index.html) 1.9.8</span>
