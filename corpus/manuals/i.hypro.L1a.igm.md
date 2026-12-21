<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1a.igm*** - Computes the map coordinates of every pixel of an L0 HySpex cube by ray tracing onto a DEM (input geometry map).

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [geometry](keywords.html#geometry), [ray tracing](keywords.html#ray%20tracing), [L1a](keywords.html#L1a)

## SYNOPSIS

<div id="name">

**i.hypro.L1a.igm**  

</div>

**i.hypro.L1a.igm --help**  

<div id="synopsis">

**i.hypro.L1a.igm** \[-**l**\] **input**=*name* **sensormodel**=*name* **navigation**=*name* **dem**=*name* **map_project**=*string* \[**map_mapset**=*string*\] \[**boresight**=*roll,pitch,heading*\] **dem_datum**=*string* **output**=*basename* \[**device**=*string*\] \[**platform**=*string*\] \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
L0 cube (sets the number of lines and samples)

**sensormodel**=*name* **\[required\]**  
Sensor model of the cube (from i.hypro.L1a.sensormodel)

**navigation**=*name* **\[required\]**  
Name of input vector map

Navigation in the map project (from i.hypro.L0.navigation)

**dem**=*name* **\[required\]**  
DEM in the map project

**map_project**=*string* **\[required\]**  
Project (in the current database) holding the DEM and navigation

**map_mapset**=*string*  
Mapset of the map project

Default: *PERMANENT*

**boresight**=*roll,pitch,heading*  
Boresight angles added to the navigation attitude (degrees; default: from the cube's metadata, see i.hypro.L1a.boresight)

**dem_datum**=*string* **\[required\]**  
Vertical datum of the DEM heights

Options: *ellipsoidal, orthometric*

**ellipsoidal**: Heights above the WGS84 ellipsoid (navigation height used as is)

**orthometric**: Heights above the geoid (navigation height minus its geoid undulation)

**output**=*basename* **\[required\]**  
Base name of the IGM rasters \<name\>\_x, \<name\>\_y, \<name\>\_z in sensor geometry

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
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L1a.igm* computes the input geometry map (IGM) of an L0 HySpex cube: the map coordinates and height of the ground seen by every pixel. It traces the view ray of every pixel from the camera onto a DEM. The output is three rasters in sensor geometry, like the cube (one row per scan line, one column per sample):

- `<output>_x`: map easting of the ground point,
- `<output>_y`: map northing,
- `<output>_z`: height of the ground point.

The module runs in the XY project of the cube. The DEM (**dem**) and the navigation (**navigation**, from *i.hypro.L0.navigation*) are read from the map project named by **map_project** and **map_mapset**; the IGM coordinates are in that project's coordinate reference system.

The view vector of each pixel is built from the sensor model (**sensormodel**, from *i.hypro.L1a.sensormodel*) rotated by the roll, pitch and heading of its scan line, plus the **boresight** angles, with the heading referred to grid north through the navigation's grid convergence. The ray starts where it crosses the highest DEM cell the rays can reach and is traced cell by cell (Amanatides & Woo 1987) until it reaches the terrain (Meyer 1994), as in HyPro `GeoReferencing.calculate_igm`.

The **boresight** angles (degrees) default to the ones stored with the cube by *i.hypro.L1a.boresight* from the camera's PARGE calibration file. Without either, the module stops: a missing boresight is never taken as zero (give `boresight=0,0,0` to mean it).

**dem_datum** states the vertical datum of the DEM. With `orthometric`, the camera height is the navigation's ellipsoidal height minus its geoid undulation (run *i.hypro.L0.navigation* with **geoid**); with `ellipsoidal`, it is used as is.

## <span id="notes">NOTES</span>

The model and the navigation must fit the cube: one sensor model angle per sample and one navigation point per line, or the module stops.

Differences from HyPro:

- A ray entering a DEM cell below its height hits the side of the cell (a wall of trees or buildings in a surface model) at the entry point. HyPro only tests the flat top of each cell: such rays went through the wall, either to the ground behind it or out of the DEM. On the Hourtin VNIR strip (0.5 m surface model) this affects 2 % of the pixels.
- Pixels whose ray does not reach the terrain inside the DEM, or goes under the terrain through null DEM cells, are null. HyPro filled them by interpolation along the line and copied whole lines from their neighbours.
- Null DEM cells are crossed, not hit; HyPro's height range ignored all heights not above zero.

Otherwise the result is the same as HyPro's: on the Hourtin VNIR strip, with the same DEM, navigation and sensor model, the median difference is below a micrometre and 98 % of the pixels are within 1 cm. The few other differences come from HyPro's 1 % hit tolerance, which can pick a neighbouring cell where the height changes sharply, depending on the height the ray starts from.

The OpenCL path works in single precision relative to the corner of the DEM window, the OpenMP path in double precision; they agree to about a millimetre except for a few pixels at sharp height changes.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # In the XY project of the L0 cube; DEM and navigation in project lambert93.
    # The boresight comes from the cube, stored by i.hypro.L1a.boresight.
    i.hypro.L1a.boresight input=hourtin_d2f4_02_vnir_L0 \
        gcs=Boresight_VNIR_to_GEO_SN5106_20250704.gcs
    i.hypro.L1a.igm input=hourtin_d2f4_02_vnir_L0 \
        sensormodel=hourtin_vnir_sensormodel.txt \
        navigation=hourtin_d2f4_02_vnir_nav dem=dsm map_project=lambert93 \
        dem_datum=orthometric \
        output=hourtin_d2f4_02_vnir_igm

</div>

## <span id="references">REFERENCES</span>

- Amanatides J & Woo A (1987). A fast voxel traversal algorithm for ray tracing. Eurographics 1987: 3–10.
- Meyer P (1994). A parametric approach for the geocoding of airborne visible/infrared imaging spectrometer (AVIRIS) data in rugged terrain. Remote Sensing of Environment 49(2): 118–130.

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L0.navigation](i.hypro.L0.navigation.html), [i.hypro.L1a.boresight](i.hypro.L1a.boresight.html), [i.hypro.L1a.sensormodel](i.hypro.L1a.sensormodel.html), [i.rectify](i.rectify.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1a.igm source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1a.igm) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1a.igm))

Latest change: Tuesday Sep 29 05:18:47 2026 in commit: b6316f104463354ee4757a5a18321deb856137c8

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
