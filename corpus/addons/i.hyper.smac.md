# i.hyper.smac

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.smac`
> **Language**: c, javascript, make, python, shell. Entry point: `i.hyper.smac.py`.
> **Status**: local source; not necessarily published online.

Apply SMAC atmospheric correction to hyperspectral imagery

**Keywords**: imagery](topic_imagery.html), hyperspectral](topic_hyperspectral.html), atmospheric correction](topic_atmospheric.html), parallel processing](topic_parallel.html), OpenCL](topic_opencl.html), SMAC](topic_smac.html)

## Interface (from parser directives / C definitions)

Flags:

- `-k` Keep temporary bands
- `-p` Apply spectral polishing to remove outlier bands
- `-c` Clear cached LUT and regenerate from libRadtran
- `-u` Compute per-band reflectance uncertainty

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input hyperspectral 3D raster map (from i.hyper.import) |
| output |  | yes |  |  | Output atmospherically corrected 3D raster map |
| dem |  | yes |  |  | Digital Elevation Model (DEM) in meters |
| aod | double | no |  |  | Aerosol Optical Depth at 550nm (if not provided, will be estimated) |
| solar_zenith | double | no |  |  | Solar zenith angle in degrees |
| solar_azimuth | double | no |  | 0 | Solar azimuth angle in degrees |
| view_zenith | double | no |  | 0 | View zenith angle in degrees |
| view_azimuth | double | no |  | 0 | View azimuth angle in degrees |
| water_vapor | string | no |  |  | Water vapor content (g/cm²) or method (joint,940nm,1130nm,average) |
| sensor | string | no |  |  | Sensor type for pre-configured parameters |
| visibility | double | no |  |  | Visibility (km). If not provided, will be estimated from AOD. |
| aerosol_model | string | no |  | continental | Aerosol model type for atmospheric correction |
| angstrom | double | no |  |  | Angstrom exponent for aerosol wavelength dependence (default: auto from aerosol model) |
| ozone | double | no |  | 0.3 | Ozone content (cm-atm) |
| pressure | double | no |  |  | Atmospheric pressure (hPa) |
| opencl_device | string | no |  | auto | OpenCL device type for GPU acceleration |
| opencl_memory | integer | no |  | 1024 | OpenCL memory limit in MB (0 = unlimited) |
| parallel_lut | string | no |  | auto | Enable parallel LUT generation using multiple uvspec processes |
| smart_lut | string | no |  | auto | Use smart LUT generation with scene-specific AOD optimization |
| adjacency_psf | double | no |  | 0 | Adjacency effect PSF radius in km (0 = disabled, typical 1.0) |
| output_uncertainty |  | no |  |  | Output uncertainty 3D raster map (requires -u flag) |

## Source map

- `i.hyper.smac.py`: `_extract_r3d_band@268`, `get_raster3d_info@289`, `_load_hyper_json_bands@300`, `parse_wavelength_from_metadata@339`, `convert_wavelength_to_nm@403`, `get_all_band_wavelengths@417`, `estimate_pressure_from_dem@444`, `read_raster_as_array@455`, `compute_band_transmission@461`, `compute_gas_transmission@516`, `compute_blue_aod_taper@555`, `compute_coupling_correction@579`, `calibrate_path_radiance@607`, `estimate_h2o_from_940nm@864`, `apply_smac_correction_simple@1040`, `apply_smac_correction_libradtran@1260`, `apply_lut_correction@1633`, `_apply_spectral_polishing@2573`, `_apply_adjacency_correction@2666`, `main@2747`
- `lib/adjacency.py`: `compute_environmental_reflectance@17`, `compute_direct_transmittance@56`, `adjacency_correction@88`
- `lib/aod.py`: `estimate_aod@539`
- `lib/atcorr.py`: `version@84`, `compute_lut@133`, `invert@186`
- `lib/gas_absorption.py`: `calculate_gas_transmittance_hitran@12`, `calculate_gas_transmittance_simple@91`, `get_gas_absorption_bands@123`
- `lib/lut.py`: `_find_libradtran@55`, `_get_data_path@73`, `run_libradtran_spectrum@90`, `run_libradtran_spectrum_6s@234`, `extract_6s_coefficients@361`, `extract_three_albedo@405`
- `lib/o3.py`: `estimate_ozone_chappuis@29`, `estimate_ozone@121`
- `lib/opencl_accelerator.py`: `create_opencl_accelerator@694`, `detect_opencl_devices@708`
- `lib/parallel_lut.py`: `create_parallel_lut_config@582`, `create_optimal_parallel_generator@616`, `benchmark_sequential_vs_parallel@653`
- `lib/r3d_slice.py`: `map_dims@57`, `read_z_slice@73`
- `lib/radtran.py`: `earth_sun_distance@244`, `gaussian_rsp@259`, `E0@264`, `find_coef_file@413`, `get_smac_parameters@507`, `_generate_and_cache_coefficients@572`, `generate_smac_coefficients_from_libradtran@645`
- `lib/smac.py`: `PdeZ@21`, `smac_inv@113`, `smac_dir@280`
- `lib/smac_coef_generator.py`: `_band_integrate_result@461`, `generate_smac_coefficients@1069`, `generate_batch@1106`
- `lib/smart_lut.py`: `get_smart_lut_or_generate@193`
- `lib/spectral_polish.py`: `compute_quality_weights@13`, `spectral_polish@42`, `interpolate_flagged@119`
- `lib/superpixel.py`: `segment_image@14`, `superpixel_means@47`, `interpolate_superpixel_field@74`
- `lib/uncertainty.py`: `estimate_nedl@17`, `compute_reflectance_uncertainty@43`, `compute_model_discrepancy@122`
- `lib/utils.py`: `get_band_info@14`, `find_nearest_band@80`, `convert_wavelength_to_nm@98`, `extract_band_to_2d@121`, `get_raster3d_info@166`
- `lib/wvc.py`: `estimate_wvc@970`
- `scripts/generate_hyperspectral_coefs.py`: `generate_coefficients_for_wavelengths@84`, `create_analytical_coefficients@139`, `main@221`
- `tests/run_tests.py`: `run_tests@23`
- `tests/test_aod.py`: `compute_scatter_angle@31`, `henyey_greenstein@43`, `single_scattering_inversion@49`, `angstrom_exponent@54`, `scale_aod_to_550@61`, `radiance_to_reflectance@66`, `compute_E0_analytical@71`, `clamp_aod@86`
- `tests/test_corrections.py`: `compute_band_transmission@26`, `compute_blue_aod_taper@56`, `compute_coupling_correction@386`
- `tests/test_lut.py`: `_make_synthetic_lut@104`
- `tests/test_wvc.py`: `compute_airmass@40`, `continuum_removal_depth@46`, `interpolation_weight@58`, `band_depth_to_wvc@63`, `weighted_combination@68`, `select_nearest_bands@78`, `clamp_wvc@84`
- `testsuite/generate_test_data.py`: `main@437`
- `testsuite/run_tests.py`: `main@531`

## Documentation found in the project

<!-- source: i.hyper.smac.html -->

<div id="top">

## NAME

***i.hyper.smac*** – Apply SMAC atmospheric correction to hyperspectral imagery

## KEYWORDS

[imagery](topic_imagery.html), [hyperspectral](topic_hyperspectral.html), [atmospheric correction](topic_atmospheric.html), [parallel processing](topic_parallel.html), [OpenCL](topic_opencl.html), [SMAC](topic_smac.html)

## SYNOPSIS

<div id="synopsis">

**i.hyper.smac**  
**i.hyper.smac** **-k** **-p** **-c** **-u**  
**i.hyper.smac** **input**=*name* **output**=*name* **dem**=*name* \[**aod**=*value*\] \[**solar_zenith**=*value*\] \[**solar_azimuth**=*value*\] \[**view_zenith**=*value*\] \[**view_azimuth**=*value*\] \[**water_vapor**=*string*\] \[**sensor**=*string*\] \[**visibility**=*value*\] \[**aerosol_model**=*string*\] \[**angstrom**=*value*\] \[**ozone**=*value*\] \[**pressure**=*value*\] \[**opencl_device**=*string*\] \[**opencl_memory**=*value*\] \[**parallel_lut**=*string*\] \[**adjacency_psf**=*value*\] \[**output_uncertainty**=*name*\] \[**--overwrite**\] \[**--help**\] \[**--verbose**\] \[**--quiet**\] \[**--ui**\]

## TABLE OF CONTENTS

- [DESCRIPTION](#description)
- [KEY FEATURES](#keyfeatures)
- [PARAMETERS](#parameters)
- [FLAGS](#flags)
- [PERFORMANCE OPTIMIZATION](#performance)
- [EXAMPLES](#examples)
- [NOTES](#notes)
- [AUTHORS](#authors)
- [SEE ALSO](#seealso)

## DESCRIPTION

***i.hyper.smac*** applies atmospheric correction to hyperspectral imagery using the SMAC (Simplified Method for Atmospheric Correction) algorithm enhanced with libRadtran-based Look-Up Tables (LUTs). The module supports:

- **Full multiple-scattering** atmospheric correction via libRadtran DISORT
- **Parallel LUT generation** using 75% of available CPU resources
- **OpenCL acceleration** for atmospheric correction pixel processing
- **Spectral polishing** to remove outlier bands
- **Uncertainty quantification** for atmospheric correction results
- **Multiple sensor support** with pre-configured parameters

## KEY FEATURES

### Parallel LUT Generation (NEW)

- **75% Resource Usage**: Automatically uses 75% of available CPU resources
- **Smart Detection**: Auto-detects optimal worker count based on CPU cores and RAM
- **Memory Aware**: Considers system RAM constraints for uvspec processes
- **Performance**: 6x speedup on 8-core systems vs sequential
- **CPU-only**: uvspec runs on CPU with multiple parallel processes

### OpenCL Acceleration for Atmospheric Correction

- **Two-Stage Process**: LUT generation (CPU) + Atmospheric correction (OpenCL)
- **Device Selection**: Auto, GPU, or CPU OpenCL devices for correction stage
- **Memory Management**: Configurable memory limits for OpenCL kernels
- **Fallback**: Automatic CPU OpenCL fallback if GPU unavailable
- **Note**: uvspec itself is CPU-only; OpenCL accelerates pixel processing

## ARCHITECTURE

### Two-Stage Atmospheric Correction Process

#### Stage 1: LUT Generation (CPU-only)

    # Multiple uvspec processes run in parallel on CPU
    uvspec < input_1.inp  # Process 1: AOD=0.0, H2O=0.3, Albedo=0.0
    uvspec < input_2.inp  # Process 2: AOD=0.1, H2O=0.3, Albedo=0.0
    uvspec < input_3.inp  # Process 3: AOD=0.3, H2O=0.3, Albedo=0.0
    # ... (96 total combinations)

- **libRadtran uvspec** calculates radiative transfer
- **Multiple CPU cores** run different parameter combinations
- **Generates complete lookup table** for all atmospheric conditions

#### Stage 2: Atmospheric Correction (OpenCL)

    # OpenCL kernels apply LUT to hyperspectral data
    opencl_kernel_process_pixels(lut_data, hyperspectral_image)

- **OpenCL kernels** process millions of pixels in parallel
- **GPU or CPU OpenCL** devices can be used
- **Applies pre-computed LUT** to actual scene data

## PARAMETERS

**input**=*name*  
Input hyperspectral 3D raster map (from i.hyper.import)

**output**=*name*  
Output atmospherically corrected 3D raster map

**dem**=*name*  
Digital Elevation Model (DEM) in meters

**aod**=*value*  
Aerosol Optical Depth at 550nm (if not provided, will be estimated)

**solar_zenith**=*value*  
Solar zenith angle in degrees

**solar_azimuth**=*value*  
Solar azimuth angle in degrees  
**default:** 0

**view_zenith**=*value*  
View zenith angle in degrees  
**default:** 0

**view_azimuth**=*value*  
View azimuth angle in degrees  
**default:** 0

**water_vapor**=*string*  
Water vapor content (g/cm²) or method (joint,940nm,1130nm,average)

**sensor**=*string*  
Sensor type for pre-configured parameters  
**options:** *PRISMA,AVIRIS,AVIRIS_NG,HYPERION,ENMAP,OSK_GHOST,PIXXEL,ESPER,IPERLITE,KUVASPACE_23,KUVASPACE_32,WYVERN_23,WYVERN_32,HYP4U,TANAGER*

**visibility**=*value*  
Visibility (km). If not provided, will be estimated from AOD.

**aerosol_model**=*string*  
Aerosol model type for atmospheric correction  
**options:** *continental,maritime,urban,desert*  
**default:** continental

**angstrom**=*value*  
Angstrom exponent for aerosol wavelength dependence (default: auto from aerosol model)

**ozone**=*value*  
Ozone content (cm-atm)  
**default:** 0.3

**pressure**=*value*  
Atmospheric pressure (hPa)

**opencl_device**=*string*  
OpenCL device type for GPU acceleration  
**options:** *auto,gpu,cpu*  
**default:** auto

**opencl_memory**=*value*  
OpenCL memory limit in MB (0 = unlimited)  
**default:** 1024

**parallel_lut**=*string*  
Enable parallel LUT generation using multiple uvspec processes  
**options:** *auto,enabled,disabled*  
**default:** auto

**adjacency_psf**=*value*  
Adjacency effect PSF radius in km (0 = disabled, typical 1.0)  
**default:** 0

**output_uncertainty**=*name*  
Output uncertainty 3D raster map (requires -u flag)

## FLAGS

**-k**  
Keep temporary bands

**-p**  
Apply spectral polishing to remove outlier bands

**-c**  
Clear cached LUT and regenerate from libRadtran

**-u**  
Compute per-band reflectance uncertainty

**--overwrite**  
Overwrite existing output files

## PERFORMANCE OPTIMIZATION

### Parallel LUT Generation

The module automatically uses 75% of available resources:

| System Cores | Workers Used | Speedup |
|--------------|--------------|---------|
| 4 cores      | 3 workers    | 3x      |
| 8 cores      | 6 workers    | 6x      |
| 16 cores     | 12 workers   | 12x     |

#### Resource Usage Examples

    # Default: 75% resources, auto-detect
    i.hyper.smac input=rad output=smac dem=DEM parallel_lut=auto

    # Force enable parallel processing
    i.hyper.smac input=rad output=smac dem=DEM parallel_lut=enabled

    # Disable for debugging
    i.hyper.smac input=rad output=smac dem=DEM parallel_lut=disabled

### GPU Acceleration

    # Auto-detect GPU
    i.hyper.smac input=rad output=smac dem=DEM opencl_device=auto

    # Force GPU usage
    i.hyper.smac input=rad output=smac dem=DEM opencl_device=gpu

    # Increase GPU memory
    i.hyper.smac input=rad output=smac dem=DEM opencl_memory=2048

## EXAMPLES

### Basic Usage with Auto-Detection

    # Automatic atmospheric correction with 75% parallel resources
    i.hyper.smac input=PRISMA_L1C output=PRISMA_L2A dem=SRTM \
        sensor=PRISMA water_vapor=joint -c

### Advanced Configuration

    # Full configuration with parallel processing and GPU acceleration
    i.hyper.smac input=AVIRIS_NG output=AVIRIS_NG_corrected dem=DEM \
        solar_zenith=35.2 solar_azimuth=145.8 \
        view_zenith=15.5 view_azimuth=90.3 \
        aerosol_model=maritime water_vapor=1.2 \
        parallel_lut=enabled opencl_device=gpu \
        opencl_memory=2048 -p -u

### Batch Processing

    # Process multiple scenes with optimal settings
    for scene in scene1 scene2 scene3; do
        i.hyper.smac input=${scene}_raw output=${scene}_corrected dem=DEM \
            sensor=TANAGER parallel_lut=auto -c --overwrite
    done

## NOTES

### LUT Generation

- **First Run**: Requires libRadtran LUT generation (~10-20 minutes with 75% parallel)
- **Subsequent Runs**: Uses cached LUTs (~1-2 minutes)
- **Force Regenerate**: Use -c flag to regenerate LUTs
- **Parallel Speed**: 75% resource usage provides optimal balance

### Memory Requirements

- **Sequential**: ~200MB per uvspec process
- **Parallel**: 75% of available RAM for LUT generation
- **GPU**: Additional 500MB-2GB for OpenCL processing

### Compatibility

- **GRASS GIS**: Version 8.0+
- **Python**: 3.8+
- **libRadtran**: 2.0+
- **OpenCL**: Optional for GPU acceleration

## AUTHORS

***i.hyper.smac*** was developed by the GRASS GIS hyperspectral team with contributions from the atmospheric correction and parallel computing communities.

## SEE ALSO

*[i.hyper.import](i.hyper.import.html), [i.hyper.spectral](i.hyper.spectral.html), [r.in.gdal](r.in.gdal.html)*

See also the libRadtran documentation for atmospheric modeling.

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html)

</div>

</div>

<!-- source: i.hyper.smac.md -->

# i.hyper.smac - Apply SMAC atmospheric correction to hyperspectral imagery

## DESCRIPTION

`i.hyper.smac` applies atmospheric correction to hyperspectral imagery using the
SMAC (Simplified Method for Atmospheric Correction) algorithm enhanced with
libRadtran-based Look-Up Tables (LUTs). The module supports:

- **Full multiple-scattering** atmospheric correction via libRadtran DISORT
- **Parallel LUT generation** using 75% of available CPU resources
- **OpenCL acceleration** for atmospheric correction pixel processing
- **Spectral polishing** to remove outlier bands
- **Uncertainty quantification** for atmospheric correction results
- **Multiple sensor support** with pre-configured parameters

## KEY FEATURES

### Parallel LUT Generation (NEW)
- **75% Resource Usage**: Automatically uses 75% of available CPU resources
- **Smart Detection**: Auto-detects optimal worker count based on CPU cores and RAM
- **Memory Aware**: Considers system RAM constraints for uvspec processes
- **Performance**: 6x speedup on 8-core systems vs sequential
- **CPU-only**: uvspec runs on CPU with multiple parallel processes

### OpenCL Acceleration for Atmospheric Correction
- **Two-Stage Process**: LUT generation (CPU) + Atmospheric correction (OpenCL)
- **Device Selection**: Auto, GPU, or CPU OpenCL devices for correction stage
- **Memory Management**: Configurable memory limits for OpenCL kernels
- **Fallback**: Automatic CPU OpenCL fallback if GPU unavailable
- **Note**: uvspec itself is CPU-only; OpenCL accelerates pixel processing

## ARCHITECTURE

### Two-Stage Atmospheric Correction Process

**Stage 1: LUT Generation (CPU-only)**
```bash
# Multiple uvspec processes run in parallel on CPU
uvspec < input_1.inp  # Process 1: AOD=0.0, H2O=0.3, Albedo=0.0
uvspec < input_2.inp  # Process 2: AOD=0.1, H2O=0.3, Albedo=0.0
uvspec < input_3.inp  # Process 3: AOD=0.3, H2O=0.3, Albedo=0.0
# ... (96 total combinations)
```
- **libRadtran uvspec** calculates radiative transfer
- **Multiple CPU cores** run different parameter combinations
- **Generates complete lookup table** for all atmospheric conditions

**Stage 2: Atmospheric Correction (OpenCL)**
```bash
# OpenCL kernels apply LUT to hyperspectral data
opencl_kernel_process_pixels(lut_data, hyperspectral_image)
```
- **OpenCL kernels** process millions of pixels in parallel
- **GPU or CPU OpenCL** devices can be used
- **Applies pre-computed LUT** to actual scene data

## USAGE

### Basic Atmospheric Correction
```bash
i.hyper.smac input=hyperspectral output=corrected dem=elevation
```

### Advanced Configuration with Parallel Processing
```bash
i.hyper.smac input=hyperspectral output=corrected dem=elevation \
    solar_zenith=40 solar_azimuth=130 view_zenith=50 view_azimuth=100 \
    sensor=TANAGER aerosol_model=urban water_vapor=joint \
    parallel_lut=auto -c
```

### GPU Acceleration
```bash
i.hyper.smac input=hyperspectral output=corrected dem=elevation \
    opencl_device=gpu opencl_memory=2048
```

## PARAMETERS

### Required Parameters
- **input** - Input hyperspectral 3D raster map
- **output** - Output atmospherically corrected 3D raster map  
- **dem** - Digital Elevation Model in meters

### Atmospheric Parameters
- **aod** - Aerosol Optical Depth at 550nm (auto-estimated if not provided)
- **water_vapor** - Water vapor content (g/cm²) or estimation method
- **aerosol_model** - Aerosol type (continental, maritime, urban, desert)
- **pressure** - Atmospheric pressure (hPa)
- **ozone** - Ozone content (cm-atm, default: 0.3)

### Geometric Parameters
- **solar_zenith** - Solar zenith angle in degrees
- **solar_azimuth** - Solar azimuth angle in degrees (default: 0)
- **view_zenith** - View zenith angle in degrees (default: 0)
- **view_azimuth** - View azimuth angle in degrees (default: 0)

### Performance Parameters
- **parallel_lut** - Parallel LUT generation (auto, enabled, disabled)
  - **auto**: Use 75% of resources, auto-detect GPU/CPU (default)
  - **enabled**: Force parallel processing with 75% resources
  - **disabled**: Sequential processing (single core)
- **opencl_device** - OpenCL device type (auto, gpu, cpu)
- **opencl_memory** - OpenCL memory limit in MB (default: 1024)

### Sensor Configuration
- **sensor** - Pre-configured sensor parameters:
  - PRISMA, AVIRIS, AVIRIS_NG, HYPERION, ENMAP
  - OSK_GHOST, PIXXEL, ESPER, IPERLITE
  - KUVASPACE_23, KUVASPACE_32
  - WYVERN_23, WYVERN_32, HYP4U, TANAGER

### Advanced Options
- **adjacency_psf** - Adjacency effect PSF radius in km (default: 0)
- **output_uncertainty** - Uncertainty output raster (requires -u flag)

## FLAGS

- **-k** - Keep temporary bands
- **-p** - Apply spectral polishing to remove outlier bands
- **-c** - Clear cached LUT and regenerate from libRadtran
- **-u** - Compute per-band reflectance uncertainty
- **--overwrite** - Overwrite existing output files

## PERFORMANCE OPTIMIZATION

### Parallel LUT Generation
The module automatically uses 75% of available resources:

| System Cores | Workers Used | Speedup |
|--------------|--------------|---------|
| 4 cores      | 3 workers    | 3x      |
| 8 cores      | 6 workers    | 6x      |
| 16 cores     | 12 workers   | 12x     |

### Resource Usage Examples
```bash
# Default: 75% resources, auto-detect
i.hyper.smac input=rad output=smac dem=DEM parallel_lut=auto

# Force enable parallel processing
i.hyper.smac input=rad output=smac dem=DEM parallel_lut=enabled

# Disable for debugging
i.hyper.smac input=rad output=smac dem=DEM parallel_lut=disabled
```

### GPU Acceleration
```bash
# Auto-detect GPU
i.hyper.smac input=rad output=smac dem=DEM opencl_device=auto

# Force GPU usage
i.hyper.smac input=rad output=smac dem=DEM opencl_device=gpu

# Increase GPU memory
i.hyper.smac input=rad output=smac dem=DEM opencl_memory=2048
```

## EXAMPLES

### Basic Usage with Auto-Detection
```bash
# Automatic atmospheric correction with 75% parallel resources
i.hyper.smac input=PRISMA_L1C output=PRISMA_L2A dem=SRTM \
    sensor=PRISMA water_vapor=joint -c
```

### Advanced Configuration
```bash
# Full configuration with parallel processing and GPU acceleration
i.hyper.smac input=AVIRIS_NG output=AVIRIS_NG_corrected dem=DEM \
    solar_zenith=35.2 solar_azimuth=145.8 \
    view_zenith=15.5 view_azimuth=90.3 \
    aerosol_model=maritime water_vapor=1.2 \
    parallel_lut=enabled opencl_device=gpu \
    opencl_memory=2048 -p -u
```

### Batch Processing
```bash
# Process multiple scenes with optimal settings
for scene in scene1 scene2 scene3; do
    i.hyper.smac input=${scene}_raw output=${scene}_corrected dem=DEM \
        sensor=TANAGER parallel_lut=auto -c --overwrite
done
```

## NOTES

### LUT Generation
- **First Run**: Requires libRadtran LUT generation (~10-20 minutes with 75% parallel)
- **Subsequent Runs**: Uses cached LUTs (~1-2 minutes)
- **Force Regenerate**: Use -c flag to regenerate LUTs
- **Parallel Speed**: 75% resource usage provides optimal balance

### Memory Requirements
- **Sequential**: ~200MB per uvspec process
- **Parallel**: 75% of available RAM for LUT generation
- **GPU**: Additional 500MB-2GB for OpenCL processing

### Compatibility
- **GRASS GIS**: Version 8.0+
- **Python**: 3.8+
- **libRadtran**: 2.0+
- **OpenCL**: Optional for GPU acceleration

## AUTHORS

`i.hyper.smac` was developed by the GRASS GIS hyperspectral team with contributions
from the atmospheric correction and parallel computing communities.

## SEE ALSO

- `i.hyper.import` - Import hyperspectral data
- `i.hyper.spectral` - Spectral analysis tools
- `r.in.gdal` - Import raster data
- libRadtran documentation for atmospheric modeling

## COPYRIGHT

(C) 2024-2026 GRASS GIS Development Team

This program is free software under the GNU General Public License (>=v2).
Read the file COPYING that comes with GRASS for details.

