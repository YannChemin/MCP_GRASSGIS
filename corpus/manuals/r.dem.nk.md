<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.dem.nk*** - Co-register an SfM DSM to a LiDAR DSM using a Nuth & Kaab-style model.  
Estimates horizontal (dx, dy) and vertical (dz) offsets on stable terrain and applies a sub-cell translation.

## KEYWORDS

[raster](raster.html), [coregistration](topic_coregistration.html), [DEM](keywords.html#DEM), [SfM](keywords.html#SfM), [LiDAR](keywords.html#LiDAR)

## SYNOPSIS

<div id="name">

**r.dem.nk**  

</div>

**r.dem.nk --help**  

<div id="synopsis">

**r.dem.nk** \[-**k**\] **sfm**=*name* **lidar**=*name* **stable_mask**=*name* **output**=*name* \[**interp**=*string*\] \[**slope_min**=*float*\] \[**slope_max**=*float*\] \[**iters**=*integer*\] \[**sigma**=*float*\] \[**max_iter**=*integer*\] \[**tol**=*float*\] \[**transform_output**=*name*\] \[**apply_transform**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-k**  
Keep intermediate rasters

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

**sfm**=*name* **\[required\]**  
Input SfM DSM raster

**lidar**=*name* **\[required\]**  
Input LiDAR DSM raster (reference)

**stable_mask**=*name* **\[required\]**  
Mask raster (1 for stable terrain, NULL elsewhere)

**output**=*name* **\[required\]**  
Output co-registered SfM DSM

**interp**=*string*  
Interpolation for sub-cell translation

Options: *nearest, bilinear, bicubic*

Default: *bilinear*

**slope_min**=*float*  
Minimum slope (degrees) used for regression (avoid near-flat)

Default: *2.0*

**slope_max**=*float*  
Maximum slope (degrees) used for regression (avoid near-vertical)

Default: *85.0*

**iters**=*integer*  
Sigma-clipping iterations per co-registration pass (0 disables clip)

Default: *2*

**sigma**=*float*  
Sigma threshold for residual clipping (\|resid\| \<= sigma \* stddev)

Default: *2.5*

**max_iter**=*integer*  
Maximum outer co-registration passes (re-warp and re-solve)

Default: *20*

**tol**=*float*  
Convergence tolerance in map units for the outer passes

Default: *0.01*

**transform_output**=*name*  
Write the solved transform (dz, dx, dy) to a file

**apply_transform**=*name*  
Apply a saved transform (dz, dx, dy) instead of solving

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#model" class="toc">Model</a>
  - <a href="#iterative-solve" class="toc">Iterative solve</a>
  - <a href="#horizontal-application-(native)" class="toc">Horizontal application (native)</a>
  - <a href="#robustness" class="toc">Robustness</a>
  - <a href="#saving-and-reusing-a-transform" class="toc">Saving and reusing a transform</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.dem.nk* implements the Nuth and Kääb (2011) algorithm for co-registering two Digital Elevation Models (DEMs). The algorithm estimates and corrects for vertical and horizontal offsets between the DEMs by minimizing elevation differences on stable terrain.

### <span id="model">Model</span>

For stable terrain pixels:

    dh = SfM - LiDAR
       approx. delta_x * tan(slope) * cos(aspect)
             + delta_y * tan(slope) * sin(aspect)
             + delta_z

Where `delta_x` (east), `delta_y` (north), `delta_z` (vertical) are solved by ordinary least squares using raster-wide sums computed internally. Only stable-terrain cells whose slope lies between **slope_min** and **slope_max** (degrees; defaults 2 and 85) enter the regression, excluding near-flat and near-vertical cells.

### <span id="iterative-solve">Iterative solve</span>

The linear model above is only first order, so a single pass under-estimates shifts larger than one cell. The module therefore solves the increment on a working surface, accumulates it into the running transform, re-warps the working surface from the original SfM by the accumulated transform, and repeats until the increment falls below **tol** (in map units) or **max_iter** outer passes are reached. If the passes do not converge, a warning is issued and the last estimate is used.

### <span id="horizontal-application-(native)">Horizontal application (native)</span>

The solved offsets are applied as a single inverse warp: each output cell at map coordinate `(x, y)` samples the original SfM at `(x + delta_x, y + delta_y)` (using **interp**) and subtracts `delta_z`. No region shifting or external resampling tool is involved.

### <span id="robustness">Robustness</span>

Optional iterative sigma-clipping on residuals (**iters** per outer pass) reduces outlier influence during each solve.

The module always writes a residual raster named `output_resid` which contains `output - lidar` on the stable-terrain mask used for regression. When **-k** is provided, additional intermediate rasters are written: `output_slope`, `output_aspect`, and `output_mask`.

### <span id="saving-and-reusing-a-transform">Saving and reusing a transform</span>

**transform_output** writes the solved offsets (`dz`, `dx`, `dy`) to a small text file. **apply_transform** reads such a file and applies it directly, skipping the regression. This lets a transform solved on one surface (for example a clean bare-earth DTM) be replayed onto another surface from the same acquisition (for example its DSM) so both share the same horizontal alignment. In apply mode the **stable_mask** is used only to define the reported residual raster, so a near-flat mask no longer triggers the "not enough valid pixels" error.

## <span id="notes">NOTES</span>

The model is first order in the elevation difference, so a smooth long-wavelength vertical bias (e.g., photogrammetric doming) is partly degenerate with a horizontal shift: over sloped terrain a gentle tilt and a translation produce a similar `dh` pattern. When both are present the solve splits the signal between them and the reported **dx** and **dy** absorb part of the doming.

Estimate the alignment on a surface where the long-wavelength component is small, or remove it first, and treat the horizontal offsets with suspicion when the residual after co-registration still shows a broad, smoothly varying pattern. *r.dem.bias* **method=spline** is the tool for the long-wavelength part, and it operates on the difference rather than on the DEM pair, so it runs after this step.

The **stable_mask** must cover broad, sloped, unchanged terrain. Flat features (e.g., roads and parking lots) are filtered out by **slope_min** and carry no aspect information, so a mask built from them alone leaves the horizontal offsets poorly constrained. Those features belong in the PGCP vertical step of *r.dem.coregister* instead.

## <span id="examples">EXAMPLES</span>

The commands below use the example scene built in the *[r.dem](r.dem.html)* toolset manual, which is derived from the North Carolina sample dataset. Build it there first.

Solve the offset of the misregistered surface against the lidar reference. The stable mask must be broad, sloped terrain, not the flat roads used for the PGCP step:

<div class="code">

    g.region raster=elev_lid792_1m

    r.dem.nk sfm=dsm_offset lidar=elev_lid792_1m \
        stable_mask=stable_terrain output=dsm_nk \
        transform_output=nk_transform.txt

</div>

The applied offset was 0.4596 m east, 0.4596 m north, and 1.32 m up, and the solve returns it:

<div class="code">

    Converged transform: dz=1.320551 dx=0.449873 dy=0.457072

</div>

Replay the saved transform onto another surface from the same acquisition, so a DSM and a DTM end up sharing one horizontal alignment:

<div class="code">

    r.dem.nk sfm=dsm_offset lidar=elev_lid792_1m stable_mask=stable_terrain \
        output=dsm_nk_replay apply_transform=nk_transform.txt

</div>

<div align="center" style="margin: 10px">

[<img src="r_dem_nk_convergence.png" data-border="0" width="600" alt="r.dem.nk example" />](r_dem_nk_convergence.png)  
*Figure: Stable-terrain residual before and after r.dem.nk.*

</div>

## <span id="references">REFERENCES</span>

- Nuth, C., and A. Kääb. 2011. "Co-Registration and Bias Corrections of Satellite Elevation Data Sets for Quantifying Glacier Thickness Change." *The Cryosphere* 5 (1): 271-90. <https://doi.org/10.5194/tc-5-271-2011>

## <span id="see-also">SEE ALSO</span>

*[r.dem](r.dem.html)*, *[r.dem.coregister](r.dem.coregister.html)*, *[r.dem.icp](r.dem.icp.html)*

## <span id="authors">AUTHORS</span>

Corey T. White, Center for Geospatial Analytics, NC State University

## SOURCE CODE

Available at: [r.dem.nk source code](https://github.com/OSGeo/grass-addons/tree/raster/r.dem/r.dem.nk) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.dem/r.dem.nk))

Latest change: Thursday Aug 20 19:32:37 2026 in commit: d08d3855fee677cee756453b391ad877fbafbb53

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
