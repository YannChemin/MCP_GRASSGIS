<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.hydro.flatten*** - Derive elevation of water bodies for hydro-flattening

## KEYWORDS

[raster](raster.html), [elevation](topic_elevation.html), [hydrology](keywords.html#hydrology), [lidar](keywords.html#lidar), [LIDAR](keywords.html#LIDAR)

## SYNOPSIS

<div id="name">

**r.hydro.flatten**  

</div>

**r.hydro.flatten --help**  

<div id="synopsis">

**r.hydro.flatten** \[-**k**\] **input**=*name* \[**breaklines**=*name*\] **water_elevation**=*name* **water_elevation_stddev**=*name* \[**filled_elevation**=*name*\] **percentile**=*float* \[**max_stddev**=*float*\] \[**min_size**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-k**  
Keep intermediate results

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
Raster map of binned lidar point elevation

**breaklines**=*name*  
Name of input vector map

Vector map of breaklines

**water_elevation**=*name* **\[required\]**  
Raster map of derived water elevation

Represents single elevation value for each water body

**water_elevation_stddev**=*name* **\[required\]**  
Raster map of derived water elevation standard deviation

**filled_elevation**=*name*  
Raster map representing filled digital elevation model

**percentile**=*float* **\[required\]**  
Percentile of elevation to determine water level

Default: *5*

**max_stddev**=*float*  
Maximum value of standard deviation to fill the DEM

**min_size**=*integer*  
Minimum size of areas in map units

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#reference" class="toc">REFERENCE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

The tool derives single elevation value for water bodies based on lidar data. These values are used for hydro-flattening a digital elevation model. The **input** raster is expected to represent ground surface created by binning lidar data (e.g., using *[r.in.pdal](r.in.pdal.html)*) with averaged ground elevation. Small gaps in the input are expected. Large gaps are interpreted as water bodies. The minimum size of a water body can be set with **min_size** option in map units.

The output **water_elevation** is a raster map of water bodies where each water body has a single value representing the water level elevation derived from the lidar data at the edge of a water body. Since the elevation varies along the edge, option **percentile** is used to determine a single value. The variation along the edge can be examined with the **water_elevation_stddev** output representing the standard deviation of the lidar elevation values along the water body's edge. Higher deviation suggests problematic areas that need to be further inspected. The optional output **filled_elevation** is a raster map of the input ground surface filled with the computed **water_elevation** raster map.

The **breaklines** parameter is an optional input that specifies a vector map of lines that represent e.g., a break between an impoundment and downstream river, allowing correct elevation computation.

To keep the intermediate results for inspection, use flag **-k**.

## <span id="notes">NOTES</span>

While this tool was designed for water bodies, it can be used for other purposes, e.g., for filling a gap in digital elevation models caused by excluding buildings.

This tool does not interpolate gaps in data, rather it derives a single value for each gap. The result can be used to fill gaps and the tool can be run on large areas. For actual gap interpolation, which is typically more computationally intensive, see *[r.fillnulls](https://grass.osgeo.org/grass-stable/manuals/r.fillnuls.html)*.

## <span id="example">EXAMPLE</span>

We will download a lidar tile with *[r.in.usgs](r.in.usgs.html)* addon, use *[r.in.pdal](https://grass.osgeo.org/grass-stable/manuals/r.in.pdal.html)* to bin the elevation points at 1 meter resolution, and derive elevation levels for lakes with minimum size of 4000 m^2.

<div class="code">

    # select study area and resolution
    g.region n=213300 s=211900 w=653900 e=655300 res=1
    # download lidar tile into /tmp
    r.in.usgs product=lidar output_directory=/tmp title_filter=Phase2 -d
    # bin point elevation using ground and road points with reprojection
    r.in.pdal input=/tmp/USGS_LPC_NC_Phase2_2014_LA_37_20164902_.laz output=ground -w class_filter=2,13
    # convert elevation from feet to meters
    r.mapcalc "ground_m = ground * 0.304800609601219"
    # derive elevation of water bodies and standard deviation
    r.hydro.flatten input=ground_m water_elevation=water_elevation water_elevation_stddev=water_elevation_stddev filled_elevation=filled percentile=10 misize=4000

</div>

<div align="center" style="margin: 10px">

<img src="r_hydro_flatten_input.png" data-border="0" alt="input for r.hydro.flatten" /> <img src="r_hydro_flatten_output_elevation.png" data-border="0" alt="output elevation from r.hydro.flatten" /> <img src="r_hydro_flatten_output_stddev.png" data-border="0" alt="output stddev from r.hydro.flatten" />  
*Figure: Input binned elevation representing ground with gaps (left), input overlayed with elevation values estimated for gaps and highlighted with an outline (middle), input overlayed with standard deviation of the elevation along the edge of the gaps (right).*

</div>

## <span id="reference">REFERENCE</span>

Method based on workflow [presented](https://www.youtube.com/watch?v=p9KCfufNYgE) at NC GIS Conference 2021 by Doug Newcomb.

## <span id="see-also">SEE ALSO</span>

*[r.in.pdal](https://grass.osgeo.org/grass-stable/manuals/r.in.pdal.html), [r.in.usgs](r.in.usgs.html), [r.fillnulls](https://grass.osgeo.org/grass-stable/manuals/r.fillnulls.html)*

## <span id="author">AUTHOR</span>

Anna Petrasova, [NCSU GeoForAll Lab](https://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [r.hydro.flatten source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.hydro.flatten) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.hydro.flatten))

Latest change: Wednesday Jun 17 14:05:16 2026 in commit: 2b69c1e5403d2a3377c287af027fcbad020a088c

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
