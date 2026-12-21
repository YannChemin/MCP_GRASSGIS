<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## GRASS 8.6.0dev Reference Manual

**Geographic Resources Analysis Support System**, commonly referred to as [GRASS](https://grass.osgeo.org), is a [Geographic Information System](https://en.wikipedia.org/wiki/Geographic_information_system) (GIS) used for geospatial data management and analysis, image processing, graphics/maps production, spatial modeling, and visualization. GRASS is currently used in academic and commercial settings around the world, as well as by many governmental agencies and environmental consulting companies.

This reference manual details the use of modules distributed with Geographic Resources Analysis Support System (GRASS), an open source ([GNU GPLed](https://www.gnu.org/licenses/gpl.html)), image processing and geographic information system (GIS).

Go to [Temporal introduction](temporalintro.html) \| [topics](topics.html)

Go [back to help overview](index.html)

### Temporal commands:

|                                                   |                                                                                                                                |
|---------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| [t.connect](t.connect.html)                       | Prints/sets general temporal GIS database connection for current mapset.                                                       |
| [t.copy](t.copy.html)                             | Creates a copy of a space time raster dataset.                                                                                 |
| [t.create](t.create.html)                         | Creates a space time dataset.                                                                                                  |
| [t.info](t.info.html)                             | Lists information about space time datasets and maps.                                                                          |
| [t.list](t.list.html)                             | Lists space time datasets and maps registered in the temporal database.                                                        |
| [t.merge](t.merge.html)                           | Merges several space time datasets into a single space time dataset.                                                           |
| [t.rast.accdetect](t.rast.accdetect.html)         | Detects accumulation patterns in temporally accumulated space time raster datasets created by t.rast.accumulate.               |
| [t.rast.accumulate](t.rast.accumulate.html)       | Computes cyclic accumulations of a space time raster dataset.                                                                  |
| [t.rast.aggregate.ds](t.rast.aggregate.ds.html)   | Aggregates data of an existing space time raster dataset using the time intervals of a second space time dataset.              |
| [t.rast.aggregate](t.rast.aggregate.html)         | Aggregates temporally the maps of a space time raster dataset by a user defined granularity.                                   |
| [t.rast.algebra](t.rast.algebra.html)             | Apply temporal and spatial operations on space time raster datasets using temporal raster algebra.                             |
| [t.rast.colors](t.rast.colors.html)               | Creates/modifies the color table associated with each raster map of the space time raster dataset.                             |
| [t.rast.contour](t.rast.contour.html)             | Produces a space time vector dataset of specified contours from a space time raster dataset.                                   |
| [t.rast.export](t.rast.export.html)               | Exports space time raster dataset.                                                                                             |
| [t.rast.extract](t.rast.extract.html)             | Extracts a subset of a space time raster datasets.                                                                             |
| [t.rast.gapfill](t.rast.gapfill.html)             | Replaces gaps in a space time raster dataset with interpolated raster maps.                                                    |
| [t.rast.import](t.rast.import.html)               | Imports space time raster dataset.                                                                                             |
| [t.rast.list](t.rast.list.html)                   | Lists registered maps of a space time raster dataset.                                                                          |
| [t.rast.mapcalc](t.rast.mapcalc.html)             | Performs spatio-temporal mapcalc expressions on temporally sampled maps of space time raster datasets.                         |
| [t.rast.neighbors](t.rast.neighbors.html)         | Performs a neighborhood analysis for each map in a space time raster dataset.                                                  |
| [t.rast.out.vtk](t.rast.out.vtk.html)             | Exports space time raster dataset as VTK time series.                                                                          |
| [t.rast.series](t.rast.series.html)               | Performs different aggregation algorithms from r.series on all or a subset of raster maps in a space time raster dataset.      |
| [t.rast.to.rast3](t.rast.to.rast3.html)           | Converts a space time raster dataset into a 3D raster map.                                                                     |
| [t.rast.to.vect](t.rast.to.vect.html)             | Converts a space time raster dataset into a space time vector dataset                                                          |
| [t.rast.univar](t.rast.univar.html)               | Calculates univariate statistics from the non-null cells for each registered raster map of a space time raster dataset.        |
| [t.rast.what](t.rast.what.html)                   | Sample a space time raster dataset at specific vector point coordinates and write the output to stdout using different layouts |
| [t.rast3d.algebra](t.rast3d.algebra.html)         | Apply temporal and spatial operations on space time 3D raster datasets using temporal 3D raster algebra.                       |
| [t.rast3d.extract](t.rast3d.extract.html)         | Extracts a subset of a space time 3D raster dataset.                                                                           |
| [t.rast3d.list](t.rast3d.list.html)               | Lists registered maps of a space time raster3d dataset.                                                                        |
| [t.rast3d.mapcalc](t.rast3d.mapcalc.html)         | Performs r3.mapcalc expressions on maps of sampled space time 3D raster datasets.                                              |
| [t.rast3d.univar](t.rast3d.univar.html)           | Calculates univariate statistics from the non-null cells for each registered 3D raster map of a space time 3D raster dataset.  |
| [t.register](t.register.html)                     | Assigns timestamps and registers raster, vector and raster3d maps in a space time dataset.                                     |
| [t.remove](t.remove.html)                         | Removes space time datasets from temporal database.                                                                            |
| [t.rename](t.rename.html)                         | Renames a space time dataset                                                                                                   |
| [t.sample](t.sample.html)                         | Samples the input space time dataset(s) with a sample space time dataset and print the result to stdout.                       |
| [t.select](t.select.html)                         | Select maps from space time datasets by topological relationships to other space time datasets using temporal algebra.         |
| [t.shift](t.shift.html)                           | Shifts temporally the maps of a space time dataset.                                                                            |
| [t.snap](t.snap.html)                             | Snaps temporally the maps of a space time dataset.                                                                             |
| [t.support](t.support.html)                       | Modifies the metadata of a space time dataset.                                                                                 |
| [t.topology](t.topology.html)                     | Lists temporal topology of a space time dataset.                                                                               |
| [t.unregister](t.unregister.html)                 | Unregisters raster, vector and raster3d maps from the temporal database or a specific space time dataset.                      |
| [t.upgrade](t.upgrade.html)                       | Upgrades the version of the temporal database.                                                                                 |
| [t.vect.algebra](t.vect.algebra.html)             | Apply temporal and spatial operations on space time vector datasets using temporal vector algebra.                             |
| [t.vect.db.select](t.vect.db.select.html)         | Prints attributes of vector maps registered in a space time vector dataset.                                                    |
| [t.vect.export](t.vect.export.html)               | Exports a space time vector dataset as GRASS specific archive file.                                                            |
| [t.vect.extract](t.vect.extract.html)             | Extracts a subset of a space time vector dataset.                                                                              |
| [t.vect.import](t.vect.import.html)               | Imports a space time vector dataset from a GRASS specific archive file.                                                        |
| [t.vect.list](t.vect.list.html)                   | Lists registered maps of a space time vector dataset.                                                                          |
| [t.vect.observe.strds](t.vect.observe.strds.html) | Observes specific locations in a space time raster dataset over a period of time using vector points.                          |
| [t.vect.univar](t.vect.univar.html)               | Calculates univariate statistics of attributes for each registered vector map of a space time vector dataset                   |
| [t.vect.what.strds](t.vect.what.strds.html)       | Stores raster map values at spatial and temporal positions of vector points as vector attributes.                              |

------------------------------------------------------------------------

[Main index](index.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
