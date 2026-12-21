<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.richdem.breachdepressions*** - Breach depressions in a DEM using RichDEM

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [depression breaching](keywords.html#depression%20breaching)

## SYNOPSIS

<div id="name">

**r.richdem.breachdepressions**  

</div>

**r.richdem.breachdepressions --help**  

<div id="synopsis">

**r.richdem.breachdepressions** \[-**e**\] **input**=*name* **output**=*name* \[**topology**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-e**  
Use Lindsay2016 epsilon-gradient shallowing (pit raised to just below lowest neighbour rather than exactly to it)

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
Output depression-breached elevation raster

**topology**=*string*  
Flow topology

Options: *D8, D4*

Default: *D8*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#algorithm" class="toc">Algorithm</a>
  - <a href="#when-to-breach-versus-fill" class="toc">When to breach versus fill</a>
  - <a href="#flow-topology" class="toc">Flow topology</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

***r.richdem.breachdepressions*** removes topographic depressions from a digital elevation model (DEM) by carving a channel from each pit cell to the nearest drainage outlet, following the complete-breaching mode of the priority-flood algorithm of Lindsay (2016) as implemented in RichDEM by Richard Barnes. Unlike depression filling, which raises interior cells to the pour-point elevation, breaching lowers the cells along the breach channel, leaving the surrounding terrain unmodified.

### <span id="algorithm">Algorithm</span>

The algorithm proceeds in three phases:

1.  **Initialization.** Each pit cell is *shallowed*: its elevation is raised to just below that of its lowest neighbor. This removes isolated single-cell pits cheaply and reduces the depth and length of breach channels required for larger depressions, thereby limiting the algorithm's impact on the DEM.
2.  **Priority-flood traversal.** DEM edge cells are inserted into a min-heap priority queue. The priority of each cell combines its elevation and insertion order, which correctly handles flat areas without a separate preprocessing step. Cells are removed from the queue in priority order; their unvisited neighbors are added, and a back-link is recorded for each newly encountered cell. When a pit cell is dequeued, the back-link chain is traced downslope to find the path to the nearest cell that is lower or on the DEM edge. Elevations along that path are lowered to form a monotonically descending breach channel.
3.  **Output.** In complete-breaching mode all depressions are resolved by breaching. (Lindsay (2016) also describes selective and constrained hybrid modes that fall back to filling for depressions whose breach channel would exceed specified depth or length thresholds; those modes are not exposed by this module.)

Complete-breaching processes DEMs in approximately 87% of the time required by an equivalent depression-filling algorithm (Lindsay, 2016).

### <span id="when-to-breach-versus-fill">When to breach versus fill</span>

Breaching is preferred for high-relief landscapes dominated by fluvial processes, where most depressions are artifacts (erroneous damming along convergent topography from grid resolution or InSAR noise). It reinforces natural drainage pathways and modifies fewer cells than filling.

Filling is preferable for:

- Very deep real depressions — lakes, wetlands, sinkholes, open-pit mines — where a breach channel would be unrealistically long and deeply incised.
- Landscapes where the modelling goal is topographic depression mapping rather than surface flow routing.

For landscapes that genuinely contain both artifact and real depressions, consider the Fill–Spill–Merge workflow (*[r.richdem.dephier](r.richdem.dephier.html)* + *[r.richdem.fsm](r.richdem.fsm.html)*), which retains real depressions and routes water through them explicitly.

### <span id="flow-topology">Flow topology</span>

- **D8** (default) — breach channels connect cells through any of the 8 neighbors (including diagonals).
- **D4** — breach channels connect cells through the 4 cardinal neighbors only, producing orthogonal channel paths.

## <span id="notes">NOTES</span>

The priority metric used during traversal combines cell elevation and insertion order using fixed-precision concatenation. This ensures correct handling of flat areas — no separate flat-resolution step is needed after breaching, unlike after *[r.richdem.filldepressions](r.richdem.filldepressions.html)* (without the **-e** flag). If flat areas do persist, apply *[r.richdem.resolveflats](r.richdem.resolveflats.html)* before computing flow directions or accumulation.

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

Breach depressions using D8 topology:

<div class="code">

    r.richdem.breachdepressions input=dem output=dem_breached

</div>

Breach using D4 topology (cardinal neighbors only):

<div class="code">

    r.richdem.breachdepressions input=dem output=dem_breached_d4 topology=D4

</div>

Compare filling versus breaching on the same DEM:

<div class="code">

    r.richdem.filldepressions input=dem output=dem_filled
    r.richdem.breachdepressions input=dem output=dem_breached
    r.mapcalc "diff = dem_filled - dem_breached"

</div>

## <span id="references">REFERENCES</span>

- Lindsay, J.B. (2016). Efficient hybrid breaching-filling sink removal methods for flow path enforcement in digital elevation models. *Hydrological Processes* Vol 30(6), pp 846–857. DOI: [10.1002/hyp.10648](https://doi.org/10.1002/hyp.10648)
- Barnes, R. (2016). RichDEM: Terrain Analysis Software. URL: <http://github.com/r-barnes/richdem>

## <span id="see-also">SEE ALSO</span>

*[r.richdem.filldepressions](r.richdem.filldepressions.html), [r.richdem.resolveflats](r.richdem.resolveflats.html), [r.richdem.flowaccumulation](r.richdem.flowaccumulation.html), [r.richdem.dephier](r.richdem.dephier.html), [r.fill.dir](https://grass.osgeo.org/grass-stable/manuals/r.fill.dir.html), [r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html)*

## <span id="authors">AUTHORS</span>

John B. Lindsay (algorithm, Lindsay 2016); Richard Barnes (RichDEM implementation)

GRASS GIS bindings: Andrew D. Wickert, with assistance from Claude Sonnet 4.6

## SOURCE CODE

Available at: [r.richdem.breachdepressions source code](https://github.com/OSGeo/grass-addons/tree/raster/r.richdem/r.richdem.breachdepressions) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.richdem/r.richdem.breachdepressions))

Latest change: Saturday May 30 11:40:25 2026 in commit: 6b92b3683d38e4bda357b11ae56563b8ba60d0ce

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
