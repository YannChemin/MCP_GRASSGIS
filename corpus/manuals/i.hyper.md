<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

## NAME

***i.hyper*** - i.hyper family modules

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#possible-road-map" class="toc">POSSIBLE ROAD MAP</a>
- <a href="#dependencies" class="toc">DEPENDENCIES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The purpose of *i.hyper* is to provide a complete toolset for hyperspectral data processing in GRASS. It enables importing, preprocessing, visualization and exporting of hyperspectral datasets (`raster_3d`).

## <span id="notes">NOTES</span>

Modules in the *i.hyper* suite operate together to handle hyperspectral workflows. They include tools for data import, spectral preprocessing, visualization, and export, fully integrated with the GRASS 3D raster environment.

The *i.hyper* toolset requires GRASS 8.5 or newer.

## <span id="possible-road-map">POSSIBLE ROAD MAP</span>

- Integration of field spectrometry data
- Support for regression and classification tasks
- Improved read and write performance, including faster 3D `garray` access
- Hyperspectral 3D raster map visualization
- Importers for additional data (OCI, HySIS, DESIS, Hyperion)
- Additional preprocessing modules (for example wavelet transform)
- Aerial imagery modules with multi-sensor harmonization
- Refactoring Python components to native GRASS where possible
- Tutorial and example workflows

## <span id="dependencies">DEPENDENCIES</span>

Core Python dependency:

- NumPy

Optional dependencies by module or format:

- SciPy: preprocessing utilities and optional Tanager BASIC gap filling
- scikit-learn: dimensionality reduction in `i.hyper.preproc`
- Matplotlib: plotting in `i.hyper.explore`
- rasterio: EnMAP import
- pyproj: PRISMA and Tanager georeferencing helpers
- h5py: PRISMA and Tanager import, and HDF5 export
- zarr: Zarr export
- GDAL Python bindings (`osgeo.gdal`): GeoTIFF metadata writing in `i.hyper.export`
- GDAL Python bindings (`osgeo.osr`): EPSG identification of generic ENVI headers in `i.hyper.import product=envi`
- GDAL command line tools (`gdalwarp`): EnMAP L1B import

Additional GRASS addon:

- `r3.what`: required by `i.hyper.explore`

After dependencies are installed, the toolset can be added to GRASS using:

<div class="code">

    g.extension extension=i.hyper

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hyper.import](i.hyper.import.html), [i.hyper.preproc](i.hyper.preproc.html), [i.hyper.metadata](i.hyper.metadata.html), [i.hyper.explore](i.hyper.explore.html), [i.hyper.composite](i.hyper.composite.html), [i.hyper.export](i.hyper.export.html), [i.hyper.specresamp](i.hyper.specresamp.html), [r3.what](https://grass.osgeo.org/grass-stable/manuals/addons/r3.what.html)*

## <span id="authors">AUTHORS</span>

Alen Mangafić and Tomaž Žagar, Geodetic Institute of Slovenia

## SOURCE CODE

Available at: [i.hyper source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.hyper) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.hyper))

Latest change: Tuesday Dec 01 11:39:12 2026 in commit: 4583e67ab84d9e8955362b7d2135aa79418aef21

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
