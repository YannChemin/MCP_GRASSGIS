<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***i.hypro*** - GRASS Reference Manual

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#dependencies" class="toc">DEPENDENCIES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The *i.hypro* modules process raw HySpex pushbroom hyperspectral data to surface reflectance. They are a C, OpenMP and OpenCL port of HyPro, split into small modules that each do one step. Module names follow the product levels of the ORUS processing chain:

| Level | Content                                                                            | Geometry |
|-------|------------------------------------------------------------------------------------|----------|
| L0    | Raw digital numbers and navigation                                                 | sensor   |
| L1a   | Top-of-atmosphere radiance, instrument defects corrected, VNIR and SWIR registered | sensor   |
| L1b   | Orthorectified L1a                                                                 | map      |
| L2a   | Bottom-of-atmosphere reflectance and environmental data (visibility, water vapour) | sensor   |
| L2b   | Orthorectified L2a                                                                 | map      |

Sensor-geometry data (L0, L1a, L2a, per-pixel geometry) are stored in an unprojected (XY) project, one row per scan line, one column per detector sample and one 3D raster depth per band. Map-geometry data (DEM, trajectory, L1b, L2b) are stored in the project of the DEM's coordinate reference system.

Hypercubes are 3D rasters with *hyper.json* metadata managed by *i.hyper.metadata*, so the *i.hyper* modules read every *i.hypro* product.

## <span id="notes">NOTES</span>

Compute modules share the options **device**, **platform**, **nprocs** and the **-l** flag. **device=auto** runs on an OpenCL GPU if one is available, otherwise on an OpenCL CPU device, otherwise with OpenMP on the host CPU. A device requested explicitly (**device=opencl_gpu** or **device=opencl_cpu**) that is missing is an error.

The modules are named *i.hypro.\<level\>.\<task\>*. They are being ported step by step. Currently available:

- *i.hypro.L0.import*: raw HySpex image to an L0 hypercube of digital numbers.
- *i.hypro.L0.navigation*: trajectory and camera events to one navigation point per scan line.
- *i.hypro.L1a.sensormodel*: view angle of every sample of a cube.
- *i.hypro.L1a.boresight*: boresight angles of a camera from its PARGE calibration file.
- *i.hypro.L1a.igm*: map coordinates of every pixel by ray tracing onto a DEM.
- *i.hypro.L1a.radiance*: digital numbers to at-sensor radiance.
- *i.hypro.L1a.registration*: pixel of the other camera that sees the same ground.
- *i.hypro.L1a.angles*: view and sun angles of every pixel.
- *i.hypro.L1a.atmlut*: atmospheric lookup table of a flight (libRadtran).
- *i.hypro.L1a.preclass*: pre-classification (shadow, land, snow, water).
- *i.hypro.L1a.desmile*: smile correction of a radiance cube.
- *i.hypro.L1a.merge*: VNIR and SWIR merged into the L1a cube.
- *i.hypro.L1a.smile*: smile detection (work in progress).
- *i.hypro.L1b.glt*: geographic lookup table, the sensor pixel of every map cell.
- *i.hypro.L1b.ortho*: orthorectification of cubes and rasters through the GLT.
- *test.hypro.lib*: unit tests of the shared library (compute backend, hypercube I/O, metadata).

`tools/i_hypro_figures.py` writes diagnostic figures of every step of a flight's chain, as HyPro's (quicklooks, image area, angle geometry, average radiance, smile effect, water vapour model and histogram), to a `figures` folder: maps drawn by GRASS (north arrow, scale bar, grid and legend for map-geometry products; grid in pixels and legend for sensor-geometry products), charts by matplotlib.

<div class="code">

    python3 tools/i_hypro_figures.py [config.json] [--output DIR] [--steps key,...]

</div>

## <span id="dependencies">DEPENDENCIES</span>

- GRASS 8.5 or newer, built with OpenMP; OpenCL is optional.
- The *i.hyper* suite, for *i.hyper.metadata*.
- *i.hyper.rgb* and matplotlib, for the figures.

## <span id="see-also">SEE ALSO</span>

*[i.hyper](i.hyper.html), [i.hyper.metadata](i.hyper.metadata.html), [i.hypro.L0.import](i.hypro.L0.import.html), [i.hypro.L0.navigation](i.hypro.L0.navigation.html), [i.hypro.L1a.angles](i.hypro.L1a.angles.html), [i.hypro.L1a.atmlut](i.hypro.L1a.atmlut.html), [i.hypro.L1a.boresight](i.hypro.L1a.boresight.html), [i.hypro.L1a.desmile](i.hypro.L1a.desmile.html), [i.hypro.L1a.igm](i.hypro.L1a.igm.html), [i.hypro.L1a.merge](i.hypro.L1a.merge.html), [i.hypro.L1a.preclass](i.hypro.L1a.preclass.html), [i.hypro.L1a.radiance](i.hypro.L1a.radiance.html), [i.hypro.L1a.registration](i.hypro.L1a.registration.html), [i.hypro.L1a.smile](i.hypro.L1a.smile.html), [i.hypro.L1a.sensormodel](i.hypro.L1a.sensormodel.html), [i.hypro.L1b.glt](i.hypro.L1b.glt.html), [i.hypro.L1b.ortho](i.hypro.L1b.ortho.html), [test.hypro.lib](test.hypro.lib.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.hypro) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.hypro))

Latest change: Thursday Oct 01 18:56:39 2026 in commit: b9164058167a321238f73fb60202c725e11027c4

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
