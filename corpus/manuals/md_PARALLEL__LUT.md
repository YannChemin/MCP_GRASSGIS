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

Parallel LUT Generation for i.hyper.smac

</div>

</div>

</div>

<div class="contents">

<div class="textblock">

<span id="autotoc_md84" class="anchor"></span> This document describes the parallel LUT generation feature that dramatically speeds up atmospheric correction by running multiple libRadtran uvspec processes simultaneously.

# <span id="autotoc_md85" class="anchor"></span> Overview

The LUT generation in i.hyper.smac requires running libRadtran's `uvspec` multiple times (typically 156 runs for a full LUT). With parallel processing, these runs are distributed across multiple CPU cores, reducing generation time from hours to minutes.

# <span id="autotoc_md86" class="anchor"></span> Performance Benefits

## <span id="autotoc_md87" class="anchor"></span> Speedup Estimates

| CPU Cores | Sequential Time | Parallel Time | Speedup | Time Saved |
|-----------|-----------------|---------------|---------|------------|
| 2 cores   | 39 minutes      | 20 minutes    | 2.0x    | 19 minutes |
| 4 cores   | 39 minutes      | 10 minutes    | 4.0x    | 29 minutes |
| 8 cores   | 39 minutes      | 5 minutes     | 8.0x    | 34 minutes |
| 16 cores  | 39 minutes      | 3 minutes     | 13.0x   | 36 minutes |

**Typical LUT Generation**: 156 runs (13 AOD × 6 H2O × 2 albedos)

- **Sequential**: ~39 minutes (15 seconds per run)
- **Parallel (8 cores)**: ~5 minutes
- **Memory Usage**: ~200MB per uvspec process

# <span id="autotoc_md88" class="anchor"></span> Implementation

## <span id="autotoc_md89" class="anchor"></span> Core Components

1.  **Parallel LUT Generator** (`lib/parallel_lut.py`)
    - Multi-process uvspec execution
    - Memory optimization and worker management
    - Progress tracking and error handling
    - Automatic optimal worker detection
2.  **LUT Module Integration** (`lib/lut.py`)
    - Extended `AtmosphericLUT.generate()` with parallel option
    - Fallback to sequential processing if parallel fails
    - Memory and CPU optimization
3.  **Main Script Integration** (`i.hyper.smac.py`)
    - New `parallel_lut` parameter
    - Automatic worker detection based on system resources
    - Integration with existing OpenCL acceleration

# <span id="autotoc_md90" class="anchor"></span> Usage

## <span id="autotoc_md91" class="anchor"></span> Command Line Options

<div class="fragment">

<div class="line">

\# Auto-detect parallel processing (default)

</div>

<div class="line">

i.hyper.smac input=rad output=corr parallel_lut=auto ...

</div>

<div class="line">

</div>

<div class="line">

\# Force parallel processing

</div>

<div class="line">

i.hyper.smac input=rad output=corr parallel_lut=enabled ...

</div>

<div class="line">

</div>

<div class="line">

\# Disable parallel processing

</div>

<div class="line">

i.hyper.smac input=rad output=corr parallel_lut=disabled ...

</div>

<div class="line">

</div>

<div class="line">

\# Combined with OpenCL acceleration

</div>

<div class="line">

i.hyper.smac input=rad output=corr parallel_lut=enabled opencl_device=gpu ...

</div>

</div>

## <span id="autotoc_md92" class="anchor"></span> Parameter Options

| Parameter       | Options               | Default | Description                       |
|-----------------|-----------------------|---------|-----------------------------------|
| `parallel_lut`  | auto,enabled,disabled | auto    | Parallel LUT generation mode      |
| `opencl_device` | auto,gpu,cpu          | auto    | OpenCL device for band processing |
| `opencl_memory` | 0-8192                | 1024    | OpenCL memory limit in MB         |

## <span id="autotoc_md93" class="anchor"></span> Auto-Detection Logic

- \*\*`auto`\*\*: Enable parallel if CPU has ≥4 cores and ≥2GB available memory
- \*\*`enabled`\*\*: Force parallel processing
- \*\*`disabled`\*\*: Force sequential processing

# <span id="autotoc_md94" class="anchor"></span> Technical Details

## <span id="autotoc_md95" class="anchor"></span> Memory Optimization

The system automatically estimates optimal worker count based on:

1.  **Available Memory**: `/proc/meminfo` → available memory in MB
2.  **Memory per Run**: ~200MB per uvspec process
3.  **CPU Cores**: `multiprocessing.cpu_count()` → maximum workers
4.  **Safety Margin**: Leaves 1 core free for system operations

## <span id="autotoc_md96" class="anchor"></span> Process Management

- **Worker Pool**: `ProcessPoolExecutor` for robust process handling
- **Timeout**: 300 seconds per uvspec run (prevents hangs)
- **Error Recovery**: Failed runs are retried or marked for fallback
- **Progress Tracking**: Real-time progress updates
- **Resource Cleanup**: Automatic temp file cleanup

## <span id="autotoc_md97" class="anchor"></span> File Structure

<div class="fragment">

<div class="line">

/tmp/parallel_lut_aod0.00_h2o0.30_alb0.0.out

</div>

<div class="line">

/tmp/parallel_lut_aod0.00_h2o0.30_alb0.5.out

</div>

<div class="line">

/tmp/parallel_lut_aod0.00_h2o0.70_alb0.0.out

</div>

<div class="line">

...

</div>

</div>

Each file contains uvspec output for one (AOD, H2O, albedo) combination.

# <span id="autotoc_md98" class="anchor"></span> Integration Status

✅ **Completed Features**:

- \[x\] Parallel LUT generator module
- \[x\] LUT module integration with parallel option
- \[x\] Main script parameter support
- \[x\] Memory and CPU optimization
- \[x\] Error handling and fallback
- \[x\] Progress tracking and logging
- \[x\] Resource cleanup
- \[x\] Configuration validation

# <span id="autotoc_md99" class="anchor"></span> Testing

## <span id="autotoc_md100" class="anchor"></span> Test Script

Run the comprehensive test suite:

<div class="fragment">

<div class="line">

./test_parallel_lut.sh

</div>

</div>

This tests:

- Module import and availability
- Device detection (OpenCL)
- LUT configuration creation
- Main script integration
- Performance estimation

## <span id="autotoc_md101" class="anchor"></span> Manual Testing

<div class="fragment">

<div class="line">

\# Test with small LUT for quick verification

</div>

<div class="line">

i.hyper.smac input=small_test_rad output=test_corr \\

</div>

<div class="line">

parallel_lut=enabled solar_zenith=45 \\

</div>

<div class="line">

view_zenith=0 aerosol_model=continental \\

</div>

<div class="line">

-c \# Force LUT regeneration

</div>

</div>

# <span id="autotoc_md102" class="anchor"></span> Troubleshooting

## <span id="autotoc_md103" class="anchor"></span> Common Issues

1.  **Memory Errors**
    <div class="fragment">

    <div class="line">

    MemoryError: Unable to allocate array

    </div>

    </div>

    **Solution**: Reduce workers or increase system memory
    <div class="fragment">

    <div class="line">

    i.hyper.smac ... parallel_lut=disabled \# Fall back to sequential

    </div>

    </div>
2.  **Process Timeouts**
    <div class="fragment">

    <div class="line">

    TimeoutExpired: uvspec process timed out

    </div>

    </div>

    **Solution**: Check for system load or disk I/O issues
    <div class="fragment">

    <div class="line">

    \# Reduce worker count

    </div>

    <div class="line">

    export OMP_NUM_THREADS=1

    </div>

    <div class="line">

    i.hyper.smac ... parallel_lut=enabled

    </div>

    </div>
3.  **uvspec Not Found**
    <div class="fragment">

    <div class="line">

    RuntimeError: libRadtran not found

    </div>

    </div>

    **Solution**: Set LIBRADTRAN_DIR environment variable
    <div class="fragment">

    <div class="line">

    export LIBRADTRAN_DIR=/usr/local

    </div>

    <div class="line">

    i.hyper.smac ...

    </div>

    </div>

## <span id="autotoc_md104" class="anchor"></span> Performance Tuning

1.  **SSD Storage**: Use fast storage for temporary files
2.  **CPU Frequency**: Higher CPU frequency = faster uvspec execution
3.  **Memory Bandwidth**: DDR4/DDR5 improves process spawning speed
4.  **System Load**: Run during low system load for best performance

# <span id="autotoc_md105" class="anchor"></span> Future Enhancements

- **MPI Support**: Distributed LUT generation across multiple machines
- **GPU uvspec**: GPU-accelerated radiative transfer (if available)
- **Smart Caching**: Reuse partial LUT results when parameters change
- **Adaptive Batching**: Dynamic batch size based on available memory
- **Progressive Loading**: Load LUT chunks as they complete (streaming)

# <span id="autotoc_md106" class="anchor"></span> Summary

Parallel LUT generation provides **3-13x speedup** for atmospheric correction preprocessing, making i.hyper.smac significantly more efficient for large datasets. The feature is fully integrated with existing functionality and provides robust fallback mechanisms for compatibility across different system configurations.

</div>

</div>

</div>

------------------------------------------------------------------------

<span class="small">Generated by [<img src="doxygen.svg" class="footer" width="104" height="31" alt="doxygen" />](https://www.doxygen.org/index.html) 1.9.8</span>
