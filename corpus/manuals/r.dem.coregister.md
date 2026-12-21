<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.dem.coregister*** - Co-register post-event DSM to reference DEM using PGCPs

## KEYWORDS

[raster](raster.html), [terrain](topic_terrain.html), [coregistration](keywords.html#coregistration), [DEM](keywords.html#DEM), [photogrammetry](keywords.html#photogrammetry), [disaster response](keywords.html#disaster%20response)

## SYNOPSIS

<div id="name">

**r.dem.coregister**  

</div>

**r.dem.coregister --help**  

<div id="synopsis">

**r.dem.coregister** \[-**v**\] **dem**=*name* **reference**=*name* **pgcp**=*name* **output**=*name* \[**method**=*string*\] \[**buffer**=*float*\] \[**min_points**=*integer*\] \[**stable_mask**=*name*\] \[**bias_output**=*name*\] \[**transform_output**=*name*\] \[**apply_transform**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-v**  
Verbose: write per-PGCP residuals to bias_output CSV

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

**dem**=*name* **\[required\]**  
Post-event DSM to co-register

**reference**=*name* **\[required\]**  
Reference DEM (e.g., pre-event LiDAR DTM/DSM)

**pgcp**=*name* **\[required\]**  
Pseudo ground control points (PGCPs) (e.g. roads, buildings, fire hydrants) vector for PGCP extraction

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Co-registered DSM output name

**method**=*string*  
Co-registration method

Options: *pgcp_vertical, nk, nk_icp, icp*

Default: *pgcp_vertical*

**buffer**=*float*  
Buffer distance (m) around PGCP features for residual sampling

Default: *2.0*

**min_points**=*integer*  
Minimum number of PGCPs required to proceed

Default: *30*

**stable_mask**=*name*  
Stable-terrain mask (1=stable); required by method nk and nk_icp

**bias_output**=*name*  
CSV file path for per-PGCP residual statistics

**transform_output**=*name*  
Write the solved transform (PGCP, N&K, ICP components) to a file

**apply_transform**=*name*  
Replay a saved transform onto dem (shared horizontal, per-surface vertical) instead of solving

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#method=pgcp_vertical-(default)" class="toc">method=pgcp_vertical (default)</a>
  - <a href="#method=nk-and-method=nk_icp" class="toc">method=nk and method=nk_icp</a>
  - <a href="#method=icp" class="toc">method=icp</a>
  - <a href="#solving-once-and-replaying-onto-another-surface" class="toc">Solving once and replaying onto another surface</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.dem.coregister* co-registers a post-event DSM to a reference DEM using pseudo ground control points (PGCPs) sampled from stable features, terrain assumed unchanged between surveys. Roads are the typical source, but any stable feature works: buildings, parking lots, or fire hydrants. It removes a robust vertical bias and can optionally chain horizontal (Nuth and Kaab) and ICP refinement.

### <span id="method=pgcp_vertical-(default)">method=pgcp_vertical (default)</span>

The **pgcp** vector is buffered by **buffer** metres and rasterized, the elevation residual `dem - reference` is sampled within that PGCP mask, and a robust median vertical bias is estimated. The bias is removed with `output = dem - median_bias`. Robust statistics (median bias, NMAD, RMSE) are reported, and with the **-v** flag per-PGCP residuals are written to **bias_output** as CSV.

If fewer than **min_points** PGCP samples are found the tool warns and proceeds.

### <span id="method=nk-and-method=nk_icp">method=nk and method=nk_icp</span>

These chain additional alignment after the PGCP vertical step, operating on the PGCP-corrected DSM: `nk` adds a horizontal and vertical Nuth and Kaab correction (*r.dem.nk*), and `nk_icp` further adds a point-to-plane ICP refinement (*r.dem.icp*). The full chain is PGCP vertical, then N&K, then ICP.

Both methods require a **stable_mask** raster (1=stable). The Nuth and Kaab method regresses the elevation difference against slope and aspect, so the mask must cover **broad, sloped, unchanged terrain**. The flat PGCP features used for the PGCP step are unsuitable here (they are filtered out by the N&K slope limits), so a separate stable mask must be supplied. The same mask is passed to *r.dem.icp* to restrict ICP to stable terrain.

### <span id="method=icp">method=icp</span>

This chains a point-to-plane ICP refinement (*r.dem.icp*) directly onto the PGCP-corrected DSM, skipping the Nuth and Kaab step. The chain is PGCP vertical, then ICP. Unlike `nk` and `nk_icp`, **stable_mask** is **optional** for this method: when supplied it is passed to *r.dem.icp* to restrict the alignment to unchanged terrain (recommended in change-detection contexts); when omitted, ICP aligns over all valid terrain.

### <span id="solving-once-and-replaying-onto-another-surface">Solving once and replaying onto another surface</span>

**transform_output** writes the composed PGCP, N&K, and ICP transform to a file. **apply_transform** replays a saved transform onto another DEM, skipping the solve. This is intended for surfaces from the same acquisition (for example a DSM and a DTM): solve the alignment on the cleaner bare-earth DTM, then replay it onto the DSM so both share the same horizontal alignment. On replay the **horizontal** components (N&K dx, dy and ICP dx, dy, yaw) are shared, while the **vertical** bias is re-estimated per surface with the PGCP step, since the DSM and DTM vertical offsets differ. Replay therefore still needs **pgcp** but not a **stable_mask**.

## <span id="notes">NOTES</span>

The PGCP approach assumes the supplied features are stable reference surfaces. When using roads, choose **buffer** to stay within the paved surface and avoid curbs, vegetation, and vehicles. The computational region should match the input DEM resolution.

## <span id="examples">EXAMPLES</span>

The commands below use the example scene built in the *[r.dem](r.dem.html)* toolset manual, which is derived from the North Carolina sample dataset. Build it there first.

Remove the vertical bias from road PGCPs alone, writing the per-PGCP residuals to CSV:

<div class="code">

    g.region raster=elev_lid792_1m

    r.dem.coregister dem=dsm_offset reference=elev_lid792_1m \
        pgcp=pgcp_roads output=dsm_pgcp method=pgcp_vertical \
        buffer=2.0 bias_output=pgcp_residuals.csv -v

</div>

Roads are flat, so the horizontal shift contributes almost nothing to the elevation residual there and the median bias recovers the applied 1.32 m:

<div class="code">

    N samples: 9725
    Median bias: 1.3150 m
    NMAD: 0.1014 m

</div>

Chain the Nuth and Kääb step to remove the horizontal offset as well. This needs a **stable_mask** of broad sloped terrain, separate from the flat PGCP features:

<div class="code">

    r.dem.coregister dem=dsm_offset reference=elev_lid792_1m \
        pgcp=pgcp_roads stable_mask=stable_terrain \
        output=dsm_coreg method=nk

</div>

<div align="center" style="margin: 10px">

[<img src="r_dem_coregister_residuals.png" data-border="0" width="600" alt="r.dem.coregister example" />](r_dem_coregister_residuals.png)  
*Figure: Stable-terrain residual before co-registration, after r.dem.nk, and after r.dem.icp.*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.dem](r.dem.html)*, *[r.dem.change](r.dem.change.html)*, *[r.dem.icp](r.dem.icp.html)*, *[r.dem.nk](r.dem.nk.html)*, *[v.buffer](v.buffer.html)*, *[v.to.rast](v.to.rast.html)*

## <span id="authors">AUTHORS</span>

Corey T. White, Center for Geospatial Analytics, NC State University

## SOURCE CODE

Available at: [r.dem.coregister source code](https://github.com/OSGeo/grass-addons/tree/raster/r.dem/r.dem.coregister) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.dem/r.dem.coregister))

Latest change: Thursday Aug 20 19:32:37 2026 in commit: d08d3855fee677cee756453b391ad877fbafbb53

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
