<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.dem.screen*** - Regional screening: fuse topographic and spectral change

## KEYWORDS

[raster](raster.html), [change detection](topic_change_detection.html), [DEM](keywords.html#DEM), [NDVI](keywords.html#NDVI), [disaster response](keywords.html#disaster%20response), [triage](keywords.html#triage)

## SYNOPSIS

<div id="name">

**r.dem.screen**  

</div>

**r.dem.screen --help**  

<div id="synopsis">

**r.dem.screen** **dod**=*name* \[**spectral_change**=*name*\] **output**=*name* \[**topo_threshold**=*float*\] \[**spectral_threshold**=*float*\] \[**infrastructure**=*name*\] \[**hazard_output**=*name*\] \[**infra_buffer_m**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**dod**=*name* **\[required\]**  
DEM of Difference raster (significant change only, 10 m)

**spectral_change**=*name*  
Spectral change raster (NDVI or VARI; negative = vegetation loss)

**output**=*name* **\[required\]**  
Output triage raster (0-3 priority classes)

**topo_threshold**=*float*  
\|DoD\| threshold (m) above which topographic change is flagged

Default: *1.0*

**spectral_threshold**=*float*  
Spectral change threshold below which vegetation loss is flagged

Default: *-0.15*

**infrastructure**=*name*  
Infrastructure vector (roads, rail, utilities) for hazard overlay

Or data source for direct OGR access

**hazard_output**=*name*  
Output hazard priority raster (requires infrastructure input)

**infra_buffer_m**=*float*  
Buffer distance (m) around infrastructure for hazard intersection

Default: *30.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#triage" class="toc">Triage</a>
  - <a href="#hazard-overlay" class="toc">Hazard overlay</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#adding-spectral-change" class="toc">Adding spectral change</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.dem.screen* performs a rapid regional triage that fuses topographic change (from a DEM of Difference) with optional spectral change (NDVI or VARI), and can overlay the result with infrastructure to flag hazard hotspots. It is intended as a coarse-resolution first pass that directs detailed analysis toward the highest-priority areas.

### <span id="triage">Triage</span>

The **output** raster classifies each cell into a priority class. With a **spectral_change** raster supplied:

| Class | Meaning                                            |
|-------|----------------------------------------------------|
| 0     | No significant change                              |
| 1     | Spectral change only (vegetation damage)           |
| 2     | Topographic change only (geomorphic)               |
| 3     | Topographic and spectral change (highest priority) |

A cell is flagged for topographic change when `|dod| >= topo_threshold`, and for spectral change when `spectral_change <= spectral_threshold` (negative values indicate vegetation loss). Without a spectral input only topographic change is classified (classes 0 and 2).

### <span id="hazard-overlay">Hazard overlay</span>

When both an **infrastructure** vector and a **hazard_output** name are given, the infrastructure is buffered by **infra_buffer_m** and intersected with the triage result:

| Class | Meaning                                    |
|-------|--------------------------------------------|
| 0     | No change and no infrastructure            |
| 1     | Infrastructure, no change detected         |
| 2     | Change detected, no infrastructure         |
| 3     | CRITICAL: change intersects infrastructure |

## <span id="notes">NOTES</span>

The tool reports per-class cell counts and areas. Both outputs carry category labels. Run the tool at the regional screening resolution (for example 10 m); the **dod** input is expected to be a significant-change raster, such as the significant DoD from *r.dem.change*.

## <span id="examples">EXAMPLES</span>

The commands below use the example scene built in the *[r.dem](r.dem.html)* toolset manual, which is derived from the North Carolina sample dataset. Build it there first.

Screening runs on a coarser grid than the change analysis: the point is to find where to look, not to measure what happened. At 10 m this tile is only 70 by 75 cells, which is why the triage map looks blocky next to the 1 m products. In practice the screening pass covers a whole flight corridor, where that cell size is far below map scale.

<div class="code">

    g.region raster=elev_lid792_1m res=10 -a
    r.resamp.stats input=dod_significant output=dod_10m_masked method=average

    # Blocks holding no significant cell come back NULL, which for screening
    # means no change rather than no data.
    r.mapcalc "dod_10m = if(isnull(dod_10m_masked), 0, dod_10m_masked)"

    r.dem.screen dod=dod_10m output=triage topo_threshold=1.0

</div>

Add the road network to flag change that reaches infrastructure:

<div class="code">

    r.dem.screen dod=dod_10m output=triage \
        infrastructure=pgcp_roads hazard_output=hazard \
        infra_buffer_m=30 topo_threshold=1.0

</div>

### <span id="adding-spectral-change">Adding spectral change</span>

**spectral_change** fuses vegetation loss with the topographic signal, so that scour under stripped canopy ranks above either signal alone. It expects a bitemporal difference (e.g., NDVI or VARI), negative where vegetation was lost.

However, the North Carolina sample dataset carries only one date of imagery, so a real bitemporal difference cannot be built from it. The raster below is a stand-in: a genuine pre-event NDVI from the Landsat bands, reduced along the flood corridor and perturbed with noise. It illustrates the option, it does not demonstrate that the fusion works, because the vegetation loss is imposed rather than observed. With real imagery, difference the two dates instead.

<div class="code">

    r.mapcalc "ndvi_pre = float(lsat7_2002_40 - lsat7_2002_30) \
        / float(lsat7_2002_40 + lsat7_2002_30)"

    r.surf.gauss output=ndvi_noise mean=0 sigma=0.05 seed=7
    r.mapcalc "ndvi_post = ndvi_pre \
        - if(abs(change_truth) > 0.3, 0.30, 0) + ndvi_noise"
    r.mapcalc "ndvi_change = ndvi_post - ndvi_pre"

    r.dem.screen dod=dod_10m spectral_change=ndvi_change \
        output=triage_fused topo_threshold=1.0 spectral_threshold=-0.15

</div>

Reset the region afterwards, since the screening step coarsened it:

<div class="code">

    g.region raster=elev_lid792_1m

</div>

<div align="center" style="margin: 10px">

[<img src="r_dem_screen_triage.png" data-border="0" width="600" alt="r.dem.screen example" />](r_dem_screen_triage.png)  
*Figure: Topographic triage and the infrastructure hazard overlay, from the topographic signal alone. The screening grid is deliberately coarse: 10 m cells, so only 70 by 75 of them cover this tile.*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.dem](r.dem.html)*, *[r.dem.change](r.dem.change.html)*, *[r.dem.errprop](r.dem.errprop.html)*, *[v.buffer](v.buffer.html)*, *[v.to.rast](v.to.rast.html)*

## <span id="authors">AUTHORS</span>

Corey T. White, Center for Geospatial Analytics, NC State University

## SOURCE CODE

Available at: [r.dem.screen source code](https://github.com/OSGeo/grass-addons/tree/raster/r.dem/r.dem.screen) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.dem/r.dem.screen))

Latest change: Thursday Aug 20 19:32:37 2026 in commit: d08d3855fee677cee756453b391ad877fbafbb53

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
