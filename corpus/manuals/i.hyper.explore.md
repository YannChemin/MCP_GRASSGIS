<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hyper.explore*** - Visualize spectra from hyperspectral 3D raster maps.

## KEYWORDS

[visualization](visualization.html), [hyperspectral](topic_hyperspectral.html), [3D raster](keywords.html#3D%20raster)

## SYNOPSIS

<div id="name">

**i.hyper.explore**  

</div>

**i.hyper.explore --help**  

<div id="synopsis">

**i.hyper.explore** \[-**p**\] **map**=*name*\[,*name*,...\] \[**coordinates**=*east,north*\[,*east,north*,...\]\] \[**points**=*name*\] \[**uncertainty**=*name*\] \[**output**=*name*\] \[**dpi**=*integer*\] \[**style_scale**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Print JSON to stdout instead of plotting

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

**map**=*name\[,*name*,...\]* **\[required\]**  
Input 3D raster map(s) with hyperspectral data (comma-separated)

**coordinates**=*east,north\[,*east,north*,...\]*  
Comma separated list of coordinates

**points**=*name*  
Name of input vector map

Point vector map with query locations

**uncertainty**=*name*  
Optional standard uncertainty 3D raster map for a single input map

**output**=*name*  
Output plot file (.png, .pdf, .svg). If not set, opens an interactive window

Name for output file

**dpi**=*integer*  
DPI value for output image (used only with output=)

Default: *300*

**style_scale**=*float*  
Scale factor for fonts and line widths when exporting (e.g., 1.8)

Default: *1.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#functionality" class="toc">FUNCTIONALITY</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#dependencies" class="toc">DEPENDENCIES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hyper.explore* visualizes spectra extracted from hyperspectral 3D raster maps (`raster_3d`). It allows users to interactively inspect spectral signatures at given map coordinates or from point vector maps. The module supports multiple 3D raster maps simultaneously for comparison (e.g., original data, preprocessed data, or reduced components).

Each queried location is sampled across all spectral bands using `r3.what`. The resulting spectral curves are plotted or printed in JSON format (with the **-p** flag). If an output file is specified (`output=`), the figure is exported instead of being shown interactively.

*i.hyper.explore* automatically reads wavelength metadata, measurement type (e.g., *reflectance*, *radiance*), and units from `hyper.json` produced by [i.hyper.import](i.hyper.import.html) or [i.hyper.preproc](i.hyper.preproc.html). If the map contains principal components or other dimensionally reduced features, the module detects this and adjusts the X-axis to component indices.

## <span id="functionality">FUNCTIONALITY</span>

- Query spectra from one or more 3D raster maps at arbitrary locations.
- Plot spectral curves for all queried points, automatically handling units and wavelength axes.
- Detects whether the data represent reflectance, radiance, or dimensional components from metadata.
- Export plots to `.png`, `.pdf`, or `.svg` via `output=`.
- Optionally output structured JSON data for external analysis with the **-p** flag.
- Automatically labels plots based on measurement type, units, and number of components.
- Supports coordinate pairs (`coordinates=`) and vector point maps (`points=`).
- Displays a `+/- 1 sigma` buffer for a matching uncertainty 3D raster map; use `uncertainty=` to select the 3D raster map explicitly.

## <span id="notes">NOTES</span>

- Wavelength metadata must be available in `hyper.json`.
- The module uses `r3.what` to extract band values at each 2D location.
- If the raster represents dimensional components (e.g., PCA, NMF), the plot’s X-axis switches to “Components”.
- The output plot resolution can be set with `dpi=`.
- Line width and font size can be scaled with `style_scale=` (default: 1.0).
- Line colors correspond to query points; linestyles correspond to input maps.
- Interactive plots support renaming legends and saving figures directly from the viewer.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Example 1: Compare spectra from EnMAP 3D raster map at two locations
    i.hyper.explore map=enmap@PERMANENT \
                    coordinates=4718536.78125,2587471.78125,4718504.625,2587623.375

</div>

<div align="center" style="margin: 10px">

<img src="explore_example1.jpg" data-border="0" width="640" height="480" alt="Reflectance spectra" />  
*Figure: Reflectance spectra plots generated with i.hyper.explore*  
<span class="small">*Data source: Copyright © 2012–2025 EnMAP at Earth Observation Center EOC of DLR.*</span>

</div>

<div class="code">

    # Example 2: Explore multiple spectra from Tanager 3D raster map
    i.hyper.explore map=tanager@PERMANENT \
                    coordinates=481043.478,8184411.261,483979.826,8180452.435,472444.174,8181841.957

</div>

<div align="center" style="margin: 10px">

<img src="explore_example2.jpg" data-border="0" width="640" height="480" alt="Radiance spectra" />  
*Figure: Radiance spectra plots generated with i.hyper.explore*  
<span class="small">*Data source: Planet Labs – Open Data, CC-BY-4.0.*</span>

</div>

## <span id="dependencies">DEPENDENCIES</span>

- **GRASS** module: `r3.what`

## <span id="authors">AUTHORS</span>

Tomaž Žagar and Alen Mangafić, Geodetic Institute of Slovenia

## SOURCE CODE

Available at: [i.hyper.explore source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.hyper/i.hyper.explore) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.hyper/i.hyper.explore))

Latest change: Wednesday Sep 16 14:49:52 2026 in commit: 9b0a4cb558447a91cfe9f598fe6f0f1a20013b93

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
