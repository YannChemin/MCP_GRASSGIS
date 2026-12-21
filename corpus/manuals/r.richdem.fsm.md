<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.richdem.fsm*** - Apply one Fill-Spill-Merge step to redistribute surface water using RichDEM

## KEYWORDS

[raster](raster.html), [vector](topic_vector.html), [hydrology](keywords.html#hydrology), [fill-spill-merge](keywords.html#fill-spill-merge), [depression](keywords.html#depression), [water table](keywords.html#water%20table)

## SYNOPSIS

<div id="name">

**r.richdem.fsm**  

</div>

**r.richdem.fsm --help**  

<div id="synopsis">

**r.richdem.fsm** **input**=*name* **labels**=*name* **flowdirs**=*name* **hierarchy**=*name* **water_depth**=*string* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Input elevation raster

**labels**=*name* **\[required\]**  
Depression labels raster (from r.richdem.dephier)

**flowdirs**=*name* **\[required\]**  
Flow directions raster (from r.richdem.dephier)

**hierarchy**=*name* **\[required\]**  
Depression hierarchy vector map (from r.richdem.dephier)

Or data source for direct OGR access

**water_depth**=*string* **\[required\]**  
Depth of water to add (float value or raster map name)

Uniform depth as a float (e.g. 0.5) or a raster map name. Negative values mean water table is below the surface; positive values mean surface inundation.

**output**=*name* **\[required\]**  
Output water table depth raster after redistribution

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#water-table-depth-convention" class="toc">Water table depth convention</a>
  - <a href="#equilibrium-solution" class="toc">Equilibrium solution</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

***r.richdem.fsm*** applies the Fill–Spill–Merge algorithm (Barnes et al., 2021) to redistribute surface water across a landscape, respecting the topographic depression hierarchy computed by *[r.richdem.dephier](r.richdem.dephier.html)*. Unlike conventional flow-accumulation approaches that require depressions to be pre-filled, Fill–Spill–Merge retains real depressions and routes water through them explicitly.

The algorithm operates in three stages:

1.  **Downslope routing** — surface water (positive water-table depth values) is routed downslope to pit cells using the precomputed flow directions, accumulating in the bottoms of depressions.
2.  **Hierarchy traversal** — the depression hierarchy is traversed depth-first. When a depression fills to its pour-point elevation, excess water spills into the adjacent depression identified by the geolink. If both depressions are full they merge into their parent meta-depression, and water is redistributed across the combined volume. This continues until all water is accounted for or reaches the ocean.
3.  **Water surface mapping** — the equilibrium water surface elevation in each depression is computed from the total water volume and the depression's hypsometry, then written back to the output raster as water-table depth.

<img src="esurf-9-105-2021-f04.png" style="max-width:100%" alt="Ten-panel overview of the three Fill-Spill-Merge stages: move water downhill to pits (a-b), overflow and merge depressions (c-f), flood the landscape (g-j)" />  
<span class="small">The three stages of the Fill–Spill–Merge algorithm illustrated on a synthetic landscape. (a–b) Downslope routing moves surface water to pit cells. (c–f) Hierarchy traversal: depressions fill, overflow at pour points, and merge into meta-depressions. (g–j) Water surface mapping back-calculates the equilibrium water-table depth in each depression from the accumulated volume. Figure 4 from Barnes, Callaghan & Wickert (2021), CC-BY 4.0.</span>

### <span id="water-table-depth-convention">Water table depth convention</span>

The **water_depth** and **output** maps use a signed depth convention:

- Values \< 0: water table is below the land surface by that magnitude (e.g., −0.5 means 0.5 m below surface).
- Value = 0: water table is exactly at the land surface (saturated).
- Values \> 0: standing surface water of that depth above the land surface (the cell is inundated).

### <span id="equilibrium-solution">Equilibrium solution</span>

Fill–Spill–Merge produces an equilibrium (steady-state) solution for a given water input. The result is path-independent: applying a uniform water depth all at once gives the same equilibrium as applying it incrementally. Multiple time steps are therefore only needed when water inputs or topography change between steps.

## <span id="notes">NOTES</span>

All three raster inputs (**input**, **labels**, **flowdirs**) and the vector **hierarchy** must have been produced by *[r.richdem.dephier](r.richdem.dephier.html)* from the same DEM without any modification to the DEM or computational region in between.

In addition to writing the output raster, this module updates the **water_vol** column of the depression hierarchy vector map's attribute table to reflect the volume of water in each depression after redistribution. This keeps the hierarchy consistent with the output raster for subsequent analysis or additional FSM steps.

Fill–Spill–Merge runs approximately 90–2600× faster than iterative (Jacobi-style) approaches because it solves the redistribution problem algebraically using the hierarchy structure rather than by iterative relaxation (Barnes et al., 2021).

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

Full Fill–Spill–Merge workflow starting from a raw DEM:

<div class="code">

    # Step 1: build the depression hierarchy
    r.richdem.dephier input=dem \
        output_labels=dep_labels \
        output_flowdirs=dep_flowdirs \
        output_hierarchy=dep_hierarchy

    # Step 2: create an initial water table depth map
    # (here: uniformly 0.5 m below the surface)
    r.mapcalc "wtd_initial = -0.5"

    # Step 3: run Fill-Spill-Merge
    r.richdem.fsm input=dem \
        labels=dep_labels \
        flowdirs=dep_flowdirs \
        hierarchy=dep_hierarchy \
        water_depth=wtd_initial \
        output=wtd_after

</div>

Inspect where surface water accumulated after redistribution:

<div class="code">

    r.mapcalc "surface_water = if(wtd_after > 0, wtd_after, null())"
    r.colors map=surface_water color=water

</div>

Check updated water volumes in each depression:

<div class="code">

    v.db.select map=dep_hierarchy layer=1 columns=dep_label,water_vol where="water_vol > 0"

</div>

## <span id="references">REFERENCES</span>

- Barnes, R., Callaghan, K.L., Wickert, A.D. (2021). Computing water flow through complex landscapes – Part 3: Fill–Spill–Merge: flow routing in depression hierarchies. *Earth Surface Dynamics* Vol 9(1), pp 105–121. DOI: [10.5194/esurf-9-105-2021](https://doi.org/10.5194/esurf-9-105-2021)
- Barnes, R., Callaghan, K.L., Wickert, A.D. (2020). Computing water flow through complex landscapes – Part 2: Finding hierarchies in depressions and morphological segmentations. *Earth Surface Dynamics* Vol 8(2), pp 431–445. DOI: [10.5194/esurf-8-431-2020](https://doi.org/10.5194/esurf-8-431-2020)
- Barnes, R. (2016). RichDEM: Terrain Analysis Software. URL: <http://github.com/r-barnes/richdem>

## <span id="see-also">SEE ALSO</span>

*[r.richdem.dephier](r.richdem.dephier.html), [r.richdem.filldepressions](r.richdem.filldepressions.html), [r.richdem.flowaccumulation](r.richdem.flowaccumulation.html), [r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html), [r.lake](https://grass.osgeo.org/grass-stable/manuals/r.lake.html)*

## <span id="authors">AUTHORS</span>

Richard Barnes, Kerry L. Callaghan, Andrew D. Wickert (Barnes et al., 2021)

GRASS GIS bindings: Andrew D. Wickert, with assistance from Claude Sonnet 4.6

## SOURCE CODE

Available at: [r.richdem.fsm source code](https://github.com/OSGeo/grass-addons/tree/raster/r.richdem/r.richdem.fsm) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.richdem/r.richdem.fsm))

Latest change: Sunday May 31 20:21:19 2026 in commit: 2163cf63360e0ce5bfae95f4815c63ffbb9dda5c

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
