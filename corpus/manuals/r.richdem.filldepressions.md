<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.richdem.filldepressions*** - Fill depressions in a DEM using RichDEM

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [depression filling](keywords.html#depression%20filling)

## SYNOPSIS

<div id="name">

**r.richdem.filldepressions**  

</div>

**r.richdem.filldepressions --help**  

<div id="synopsis">

**r.richdem.filldepressions** \[-**e**\] **input**=*name* **output**=*name* \[**topology**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Apply epsilon gradient to flat areas after filling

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
Input elevation raster

**output**=*name* **\[required\]**  
Output depression-filled elevation raster

**topology**=*string*  
Flow topology

Options: *D8, D4*

Default: *D8*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

***r.richdem.filldepressions*** fills all topographic depressions (pits, sinks) in a digital elevation model (DEM) so that every cell drains to the map boundary. Depression filling is a common pre-processing step before computing flow directions or flow accumulation.

Depressions are raised to the elevation of their lowest outlet (the pour point), producing a hydrologically conditioned DEM in which no interior drainage exists. The algorithm is based on the Priority-Flood approach of Barnes et al. (2014), which runs in optimal O(N log N) time.

When the **-e** flag is set, an epsilon (ε) gradient is imposed on the filled flat areas. This ensures that a unique steepest-descent flow direction exists for every cell, including those within large flat regions created by the fill. Without this flag, filled areas may contain cells with no unique downhill neighbor.

Two flow topologies are supported:

- **D8** (default) — each cell drains to one of its 8 neighbors.
- **D4** — each cell drains to one of its 4 cardinal neighbors only.

## <span id="notes">NOTES</span>

Depression filling removes all interior basins by raising their elevations. This is appropriate when depressions are considered artifacts (e.g., errors in lidar or SRTM data). When depressions represent real landscape features (lakes, prairie potholes, endorheic basins), consider using *[r.richdem.breachdepressions](r.richdem.breachdepressions.html)* or the *[r.richdem.dephier](r.richdem.dephier.html)* / *[r.richdem.fsm](r.richdem.fsm.html)* workflow instead.

After filling, flat regions may be created where the fill raised cells to the same elevation as the pour point. Use the **-e** flag or *[r.richdem.resolveflats](r.richdem.resolveflats.html)* to impose drainage gradients on such areas.

## <span id="requirements">REQUIREMENTS</span>

This module requires the [RichDEM](https://github.com/r-barnes/richdem) Python package, which is not a standard GRASS GIS dependency and must be installed separately:

<div class="code">

    pip install richdem

</div>

If `pip install richdem` fails (the package requires a C++ compiler), build from source:

<div class="code">

    git clone https://github.com/r-barnes/richdem.git
    cd richdem/wrappers/pyrichdem
    pip install -e .

</div>

Ensure that RichDEM is installed into the same Python environment used by GRASS GIS.

## <span id="examples">EXAMPLES</span>

Fill depressions using D8 topology:

<div class="code">

    r.richdem.filldepressions input=dem output=dem_filled

</div>

Fill depressions and impose an epsilon gradient on flat areas:

<div class="code">

    r.richdem.filldepressions -e input=dem output=dem_filled_eps

</div>

Fill using D4 topology:

<div class="code">

    r.richdem.filldepressions input=dem output=dem_filled_d4 topology=D4

</div>

## <span id="references">REFERENCES</span>

- Barnes, R., Lehman, C., Mulla, D. (2014). Priority-flood: An optimal depression-filling and watershed-labeling algorithm for digital elevation models. *Computers & Geosciences* Vol 62, pp 117–127. DOI: [10.1016/j.cageo.2013.04.024](https://doi.org/10.1016/j.cageo.2013.04.024)
- Barnes, R. (2016). RichDEM: Terrain Analysis Software. URL: <http://github.com/r-barnes/richdem>

## <span id="see-also">SEE ALSO</span>

*[r.richdem.breachdepressions](r.richdem.breachdepressions.html), [r.richdem.resolveflats](r.richdem.resolveflats.html), [r.richdem.flowaccumulation](r.richdem.flowaccumulation.html), [r.richdem.dephier](r.richdem.dephier.html), [r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir.html), [r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html)*

## <span id="authors">AUTHORS</span>

Richard Barnes (RichDEM library)

GRASS GIS bindings: Andrew D. Wickert, with assistance from Claude Sonnet 4.6

## SOURCE CODE

Available at: [r.richdem.filldepressions source code](https://github.com/OSGeo/grass-addons/tree/raster/r.richdem/r.richdem.filldepressions) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.richdem/r.richdem.filldepressions))

Latest change: Saturday May 30 11:40:25 2026 in commit: 6b92b3683d38e4bda357b11ae56563b8ba60d0ce

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
