<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.hazard.flood*** - Fast procedure to detect flood prone areas.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html)

## SYNOPSIS

<div id="name">

**r.hazard.flood**  

</div>

**r.hazard.flood --help**  

<div id="synopsis">

**r.hazard.flood** **map**=*elevation* **flood**=*flood* **mti**=*MTI* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**map**=*elevation* **\[required\]**  
Name of elevation raster map

**flood**=*flood* **\[required\]**  
Name of output flood raster map

**mti**=*MTI* **\[required\]**  
Name of output MTI raster map

Name of the output Modified Topographic Index (MTI) raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#important:" class="toc">Important:</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#dependencies" class="toc">Dependencies</a>
- <a href="#cite-as" class="toc">CITE AS</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.hazard.flood* is an implementation of a fast procedure to detect flood prone areas. It is based on a simple procedure that exploits the correlation between flood exposure and a Modified Topographic Index (MTI), calculated on the basis of the DTM and strongly influenced by the resolution of this latter.

### <span id="important:">Important:</span>

Before running the program, the region should be aligned perfectly with the input map. The cell size taken in consideration is the one specified in the region settings. If it doesn't match with the elevation map, the result is nonsense. Note that this program only supports projected coordinate systems, LatLong is not supported.

## <span id="notes">NOTES</span>

The availability of new technologies for the measurement of surface elevation has addressed the lack of high resolution elevation data, and this has led to an increase in the attraction of DEM-based automated procedures for hydrological applications including the delineation of floodplains. In particular, the exposure to flooding may be delineated quite well by adopting a modified topographic index (TIm) computed from a DEM. The comparison between TIm and flood inundation maps (obtained from hydraulic simulations) shows that the portion of a basin exposed to flood inundation is generally characterized by a TIm higher than a given threshold, tau. This allows the development of a simple procedure for the identification of flood prone areas that requires only two parameters for the calibration: the threshold tau and the exponent of TIm. Because the topographic index is sensitive to the spatial resolution of the digital elevation model, the threshold is automatically determinated from the cellsize.

The proposed procedure may help in the delineation of flood prone areas especially in basins with marked topography. The method is sensitive to the DEM resolution, but a cell size of ~100m is sufficient to reach good performances for the catchments investigated here. The procedure is also tested adopting DEMs from different sources, such as the shuttle radar topography mission (SRTM) DEM, ASTER GDEM, and national elevation data. This experiment highlights the reliability with the SRTM DEM for the delineation of flood prone areas. A useful relationship between model parameters and the reference scale of the DEM was also obtained providing a strategy for the application of this method in different contexts.

The use of the modified topographic index should not be considered as an alternative to standard hydrological-hydraulic simulations for flood mapping, but it may represent a useful and rapid tool for a preliminary delineation of flooding areas in ungauged basins and in areas where expensive and time consuming hydrological-hydraulic simulations are not affordable or economically convenient.

## <span id="example">EXAMPLE</span>

<div class="code">

    g.region raster=elevation -ap
    r.hazard.flood map=elevation flood=flood mti=mti

</div>

### <span id="dependencies">Dependencies</span>

*[r.area](https://grass.osgeo.org/grass-stable/manuals/r.area.html)*

## <span id="cite-as">CITE AS</span>

*Di Leo M., Manfreda S., Fiorentino M., An automated procedure for the detection of flood prone areas: r.hazard.flood, Geomatics Workbooks n.10, 2011. ([PDF](https://geomatica.como.polimi.it/workbooks/n10/GW10-FOSS4Git_2011.pdf))*

## <span id="references">REFERENCES</span>

*Manfreda S., Di Leo M., Sole A., Detection of Flood Prone Areas using Digital Elevation Models, Journal of Hydrologic Engineering, (10.1061/(ASCE)HE.1943-5584.0000367), 2011.*

## <span id="author">AUTHOR</span>

Margherita Di Leo (dileomargherita AT gmail DOT com)

## SOURCE CODE

Available at: [r.hazard.flood source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.hazard.flood) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.hazard.flood))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
