<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## Topic: hyperspectral

|                                                           |                                                                                                                                                                                   |
|-----------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [i.hyper.composite](i.hyper.composite.html)               | Create RGB/CIR/SWIR and custom false color composites from a hyperspectral 3D raster map.                                                                                         |
| [i.hyper.explore](i.hyper.explore.html)                   | Visualize spectra from hyperspectral 3D raster maps.                                                                                                                              |
| [i.hyper.metadata](i.hyper.metadata.html)                 | View and manage hyperspectral metadata for 3D raster maps.                                                                                                                        |
| [i.hyper.preproc](i.hyper.preproc.html)                   | General hyperspectral data preprocessing                                                                                                                                          |
| [i.hyper.smac](i.hyper.smac.html)                         | Calculate average natural discharge and minimum flow following regional law an                                                                                                    |
| [i.hyper.specresamp](i.hyper.specresamp.html)             | Spectral resampling of hyperspectral imagery.                                                                                                                                     |
| [i.hyper.vegcamopaint](i.hyper.vegcamopaint.html)         | Detects vegetation, vehicle-paint and plastic camouflage-net endmembers in a hyperspectral cube and maps their abundance to an RGB raster composite.                              |
| [i.hypro.L0.import](i.hypro.L0.import.html)               | Imports a raw HySpex image as an L0 hypercube of digital numbers in sensor geometry.                                                                                              |
| [i.hypro.L0.navigation](i.hypro.L0.navigation.html)       | Builds the per-scan-line navigation of a HySpex image from the trajectory and camera event files.                                                                                 |
| [i.hypro.L1a.angles](i.hypro.L1a.angles.html)             | Computes the view and sun angles of every pixel of an L0 HySpex cube in sensor geometry.                                                                                          |
| [i.hypro.L1a.atmlut](i.hypro.L1a.atmlut.html)             | Builds the atmospheric lookup table of a flight with libRadtran.                                                                                                                  |
| [i.hypro.L1a.boresight](i.hypro.L1a.boresight.html)       | Reads the boresight angles of a HySpex camera from its PARGE .gcs calibration file.                                                                                               |
| [i.hypro.L1a.desmile](i.hypro.L1a.desmile.html)           | Corrects the smile of a radiance cube: resamples every detector column onto the nominal wavelengths.                                                                              |
| [i.hypro.L1a.igm](i.hypro.L1a.igm.html)                   | Computes the map coordinates of every pixel of an L0 HySpex cube by ray tracing onto a DEM (input geometry map).                                                                  |
| [i.hypro.L1a.merge](i.hypro.L1a.merge.html)               | Merges the radiance of a VNIR and a SWIR camera into one cube in the VNIR sensor geometry.                                                                                        |
| [i.hypro.L1a.preclass](i.hypro.L1a.preclass.html)         | Pre-classifies a radiance cube in sensor geometry: shadow, land, snow/ice, water (and clouds for airborne flights).                                                               |
| [i.hypro.L1a.radiance](i.hypro.L1a.radiance.html)         | Converts an L0 HySpex cube of digital numbers to at-sensor radiance.                                                                                                              |
| [i.hypro.L1a.registration](i.hypro.L1a.registration.html) | Registers two cameras in sensor geometry: for every pixel of one, the pixel of the other that sees the same ground.                                                               |
| [i.hypro.L1a.sensormodel](i.hypro.L1a.sensormodel.html)   | Writes the view angle of every sample of an L0 HySpex cube (sensor model).                                                                                                        |
| [i.hypro.L1a.smile](i.hypro.L1a.smile.html)               | Writes the smile table of a pushbroom camera: from its settings file, or detected from its radiance and the atmospheric lookup table.                                             |
| [i.hypro.L1b.glt](i.hypro.L1b.glt.html)                   | Builds the geographic lookup table (GLT) of an image from its input geometry map: the sensor pixel seen in every map cell.                                                        |
| [i.hypro.L1b.ortho](i.hypro.L1b.ortho.html)               | Orthorectifies sensor-geometry cubes and rasters through a geographic lookup table.                                                                                               |
| [i.hypro.L2a.lutresample](i.hypro.L2a.lutresample.html)   | Resamples an atmospheric lookup table onto the bands of a cube.                                                                                                                   |
| [i.hypro.L2a.reflectance](i.hypro.L2a.reflectance.html)   | Corrects an L1a cube for the atmosphere: surface reflectance, the L2a product.                                                                                                    |
| [i.hypro.L2a.watervapour](i.hypro.L2a.watervapour.html)   | Estimates the water vapour column of every pixel of an L1a cube by spectral fitting.                                                                                              |
| [i.hypro.L2b.ortho](i.hypro.L2b.ortho.html)               | Orthorectifies an L2a reflectance cube and its atmosphere maps: the L2b product.                                                                                                  |
| [p.iirs.correct](p.iirs.correct.html)                     | Thermal emission correction for Chandrayaan-2 IIRS Level-2 radiance (Verma et al. 2022).                                                                                          |
| [r.in.emit](r.in.emit.html)                               | Downloads NASA EMIT L2A Surface Reflectance or L2B methane/carbon dioxide granules via NASA CMR/LP DAAC and optionally imports them, into the current GRASS project or a new one. |
| [test.hypro.lib](test.hypro.lib.html)                     | Unit tests of the i.hypro library.                                                                                                                                                |

*See also the corresponding keyword [hyperspectral](keywords.html#hyperspectral) for additional references.*

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
