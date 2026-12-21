<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1b.glt*** - Builds the geographic lookup table (GLT) of an image from its input geometry map: the sensor pixel seen in every map cell.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [geometry](keywords.html#geometry), [orthorectification](keywords.html#orthorectification), [L1b](keywords.html#L1b)

## SYNOPSIS

<div id="name">

**i.hypro.L1b.glt**  

</div>

**i.hypro.L1b.glt --help**  

<div id="synopsis">

**i.hypro.L1b.glt** \[-**l**\] **igm**=*string* **sensor_project**=*string* \[**sensor_mapset**=*string*\] \[**res**=*float*\] \[**radius**=*float*\] **output**=*basename* \[**device**=*string*\] \[**platform**=*string*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List OpenCL platforms and devices and exit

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

**igm**=*string* **\[required\]**  
Base name of the IGM rasters \<igm\>\_x, \_y in the sensor project (i.hypro.L1a.igm)

**sensor_project**=*string* **\[required\]**  
XY project (in the current database) holding the IGM

**sensor_mapset**=*string*  
Mapset of the sensor project

Default: *PERMANENT*

**res**=*float*  
Cell size of the GLT, with an extent snapped around the image as in hypro (default: the current region)

**radius**=*float*  
Largest distance from a cell centre to its pixel's ground point (default: 4 times the typical pixel radius)

**output**=*basename* **\[required\]**  
Base name of the GLT rasters \<name\>\_row (sensor line) and \<name\>\_col (sample)

**device**=*string*  
Compute device

Options: *auto, opencl_gpu, opencl_cpu, openmp*

Default: *auto*

**auto**: OpenCL GPU if available, else OpenCL CPU, else OpenMP

**opencl_gpu**: OpenCL GPU only (fails if none)

**opencl_cpu**: OpenCL CPU only (fails if none)

**openmp**: OpenMP on the host CPU

**platform**=*string*  
OpenCL platform name filter

Only consider OpenCL platforms whose name contains this text (case-insensitive), e.g. rusticl or Portable

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L1b.glt* builds the geographic lookup table (GLT) of an image: for every cell of a map grid, the sensor pixel (scan line and sample) seen there. It reads the input geometry map (IGM, from *i.hypro.L1a.igm*) from the XY sensor project, and writes two integer rasters in the current map project:

- `<output>_row`: scan line of the pixel;
- `<output>_col`: sample of the pixel.

Cells that no pixel covers are null. *i.hypro.L1b.ortho* uses the GLT to resample any sensor-geometry product onto the map grid.

Each cell gets the pixel whose ground point is nearest to the cell centre, among the pixels within reach. The reach of a pixel is half the diagonal of its own ground spacing, with a 10% margin:

- along track, the spacing to the farther neighbouring line, since attitude oscillations bunch and spread the lines while the pixel footprint spans the gap;
- across track, the spacing to the nearer neighbouring sample, so that a pixel next to an occlusion (a jump in ground position to the next sample) does not stretch over the hidden ground.

**radius** caps the reach of every pixel (default: four times the typical pixel reach).

With **res**, the grid covers the IGM with square cells of that size, its edges snapped to multiples of **res** and one cell wider on each side, as in HyPro. Without it, the grid is the current region, whose cells must be square.

The OpenCL and OpenMP backends give the same GLT.

## <span id="notes">NOTES</span>

HyPro `GeoReferencing.build_glt` warps an index image with GDAL, using the IGM as geolocation arrays and nearest neighbour resampling. Differences:

GDAL reads geolocation arrays as the positions of pixel corners, while the IGM holds pixel centres. HyPro's GLT was therefore shifted by half a pixel along and across track: on Hourtin VNIR, the chosen pixel is either the nearest or one of its three neighbours towards the first line and sample, 25% each. Taking the IGM as corners, this module gives HyPro's pixel in 88.6% of the cells; the rest come from GDAL's approximate inverse mapping. Fixed in HyPro on 2026-09-28 (`GEOREFERENCING_CONVENTION=PIXEL_CENTER`): the fixed GLT gives the nearest pixel in 89.3% of the cells, with no bias.

HyPro fills every cell inside the swath, stretching pixels over the ground that no pixel sees. This module leaves those cells null (0.8% of the Hourtin VNIR swath, 7 cm or more from any pixel at 3.4 x 4.1 cm sampling).

HyPro's GLT index was read through a 16-bit VRT, which clipped lines beyond 32767 (fixed on 2026-09-28). This module writes 32-bit integers.

## SOURCE CODE

Available at: [i.hypro.L1b.glt source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1b.glt) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1b.glt))

Latest change: Tuesday Sep 29 07:07:38 2026 in commit: a4cf1ca92701dcb4b448bf5b7b795b633d08846a

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
