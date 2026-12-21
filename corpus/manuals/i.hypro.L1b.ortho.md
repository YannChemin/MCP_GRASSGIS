<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1b.ortho*** - Orthorectifies sensor-geometry cubes and rasters through a geographic lookup table.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [orthorectification](keywords.html#orthorectification), [geometry](keywords.html#geometry), [L1b](keywords.html#L1b)

## SYNOPSIS

<div id="name">

**i.hypro.L1b.ortho**  

</div>

**i.hypro.L1b.ortho --help**  

<div id="synopsis">

**i.hypro.L1b.ortho** **input**=*string*\[,*string*,...\] **sensor_project**=*string* \[**sensor_mapset**=*string*\] **glt**=*string* **output**=*string*\[,*string*,...\] \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[**precision**=*bits*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*string\[,*string*,...\]* **\[required\]**  
3D raster (cube) or raster maps in the sensor project, in the geometry of the GLT's image

**sensor_project**=*string* **\[required\]**  
XY project (in the current database) holding the input

**sensor_mapset**=*string*  
Mapset of the sensor project

Default: *PERMANENT*

**glt**=*string* **\[required\]**  
Base name of the GLT rasters \<glt\>\_row, \_col (i.hypro.L1b.glt)

**output**=*string\[,*string*,...\]* **\[required\]**  
Output map for each input, of the input's type, on the GLT grid

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**precision**=*bits*  
Mantissa bits kept in the output cube (0-23, or max for lossless)

Default: *14*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L1b.ortho* orthorectifies sensor-geometry maps through a geographic lookup table (GLT, from *i.hypro.L1b.glt*): every map cell takes the value of the sensor pixel its GLT points to. It runs in the map project of the GLT and reads its inputs from the XY sensor project.

Each **input** is either a 3D raster (a hypercube, one depth per band) or a raster (angles, class map, mask, IGM height as an orthorectified DEM), in the geometry of the image the GLT was built for. Each gives the **output** at the same position in the list, of the same kind and data type, on the grid of the GLT (not the current region). Cells without a GLT pixel, and cells whose pixel is null, are null.

Run on the L1a cube, it gives the L1b cube. The hyperspectral metadata (hyper.json) of a cube is derived from its sensor cube: same bands and acquisition, product level L1b, map geometry, and a history entry linking back to the sensor cube. A cube without metadata is orthorectified with a warning.

Cubes are processed in blocks of bands that fit in **memory**.

The output cube keeps **precision** mantissa bits of each value (14 by default; **precision**=max for lossless): the other bits are zeroed, a change of less than 2\<sup\>-14\</sup\> (6.1e-5) of the value, far below the sensor noise, and the lossless tile compression then stores the cube in about two thirds of the space (Hourtin SWIR radiance: 1.9 instead of 2.8 GB). Fewer bits save a little more (12 bits: 2.4e-4, 1.8 GB). Nulls are unchanged.

## <span id="notes">NOTES</span>

A gather through the GLT moves every value once and computes nothing, so the time is spent reading and writing the maps. The module uses OpenMP only: copying a cube to a GPU would take longer than the gather.

With the same GLT, the output equals HyPro `GeoRectification.orthorectify_rdn`, value for value. Differences:

- HyPro writes -1000 where the radiance is -0.5 or less, e.g. dark noise after background subtraction. This module keeps every value, and writes null only where there is no data.
- HyPro's GLT itself differs; see *i.hypro.L1b.glt*.

On Hourtin VNIR, 488 bands of 6121 x 1392 pixels onto 1123 x 3399 cells take 100 s with 4 GB of memory.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # In the map project; the L0 cube is in the XY project hourtin_sensor.
    i.hypro.L1b.ortho input=hourtin_d2f4_02_vnir_L0 \
        sensor_project=hourtin_sensor glt=hourtin_d2f4_02_vnir_glt \
        output=hourtin_d2f4_02_vnir_L1b memory=4000

    # Angles and the IGM height, in one run.
    i.hypro.L1b.ortho input=vnir_vza,vnir_vaa,vnir_igm_z \
        sensor_project=hourtin_sensor glt=hourtin_d2f4_02_vnir_glt \
        output=vnir_vza_ortho,vnir_vaa_ortho,vnir_dem_ortho

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1a.angles](i.hypro.L1a.angles.html), [i.hypro.L1b.glt](i.hypro.L1b.glt.html), [i.rectify](i.rectify.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1b.ortho source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1b.ortho) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1b.ortho))

Latest change: Tuesday Sep 29 20:06:23 2026 in commit: d65d1ec098649a443c0dddf9bc6c5c5461e30fe5

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
