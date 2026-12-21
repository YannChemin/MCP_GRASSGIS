<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.richdem.resolveflats*** - Resolve flat areas in a DEM by imposing a local gradient using RichDEM

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [flat areas](keywords.html#flat%20areas)

## SYNOPSIS

<div id="name">

**r.richdem.resolveflats**  

</div>

**r.richdem.resolveflats --help**  

<div id="synopsis">

**r.richdem.resolveflats** **input**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
Input (filled or breached) elevation raster

**output**=*name* **\[required\]**  
Output elevation raster with resolved flats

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

***r.richdem.resolveflats*** imposes a small epsilon gradient on flat areas of a DEM so that every cell has a unique downhill neighbor and a well-defined flow direction. Flat areas—regions in which all cells share the same elevation—commonly arise after depression filling or in gently sloping terrain and prevent the computation of meaningful flow directions.

The algorithm of Barnes et al. (2014) constructs two auxiliary gradient fields and combines them to produce a gradient that drains away from higher terrain and toward lower terrain, ensuring that flow traverses flats in a physically plausible way without crossing drainage divides. The elevation adjustments are on the order of the floating-point epsilon, so they do not meaningfully alter the DEM's topographic properties.

## <span id="notes">NOTES</span>

***r.richdem.resolveflats*** is typically applied after *[r.richdem.filldepressions](r.richdem.filldepressions.html)* or *[r.richdem.breachdepressions](r.richdem.breachdepressions.html)* to handle any flat areas created by the conditioning step.

An alternative approach is to use the **-e** flag in *[r.richdem.filldepressions](r.richdem.filldepressions.html)* directly, which combines filling and epsilon-gradient imposition in one step.

This module is not needed before running *[r.richdem.dephier](r.richdem.dephier.html)*, which handles flat areas internally.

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

Resolve flat areas after depression filling:

<div class="code">

    r.richdem.filldepressions input=dem output=dem_filled
    r.richdem.resolveflats input=dem_filled output=dem_conditioned

</div>

Resolve flats on a raw DEM before computing flow accumulation:

<div class="code">

    r.richdem.resolveflats input=dem output=dem_noflats
    r.richdem.flowaccumulation input=dem_noflats output=flow_accum

</div>

## <span id="references">REFERENCES</span>

- Barnes, R., Lehman, C., Mulla, D. (2014). An efficient assignment of drainage direction over flat surfaces in raster digital elevation models. *Computers & Geosciences* Vol 62, pp 128–135. DOI: [10.1016/j.cageo.2013.01.009](https://doi.org/10.1016/j.cageo.2013.01.009)
- Barnes, R. (2016). RichDEM: Terrain Analysis Software. URL: <http://github.com/r-barnes/richdem>

## <span id="see-also">SEE ALSO</span>

*[r.richdem.filldepressions](r.richdem.filldepressions.html), [r.richdem.breachdepressions](r.richdem.breachdepressions.html), [r.richdem.flowaccumulation](r.richdem.flowaccumulation.html), [r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir.html), [r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html)*

## <span id="authors">AUTHORS</span>

Richard Barnes (RichDEM library)

GRASS GIS bindings: Andrew D. Wickert, with assistance from Claude Sonnet 4.6

## SOURCE CODE

Available at: [r.richdem.resolveflats source code](https://github.com/OSGeo/grass-addons/tree/raster/r.richdem/r.richdem.resolveflats) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.richdem/r.richdem.resolveflats))

Latest change: Sunday May 31 20:21:19 2026 in commit: 2163cf63360e0ce5bfae95f4815c63ffbb9dda5c

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
