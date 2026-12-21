<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.dem.errprop*** - Propagate DEM uncertainty into a DoD and derive significance

## KEYWORDS

[raster](raster.html), [DEM](topic_DEM.html), [uncertainty](keywords.html#uncertainty), [error propagation](keywords.html#error%20propagation), [change detection](keywords.html#change%20detection)

## SYNOPSIS

<div id="name">

**r.dem.errprop**  

</div>

**r.dem.errprop --help**  

<div id="synopsis">

**r.dem.errprop** **dod**=*name* **sigma**=*name*\[,*name*,...\] \[**sigma_const**=*float*\[,*float*,...\]\] **output_sigma**=*name* \[**output_lod**=*name*\] \[**output_zscore**=*name*\] \[**output_pvalue**=*name*\] \[**output_class**=*name*\] \[**confidence**=*float*\] \[**pmethod**=*string*\] \[**df**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
DEM of Difference raster (dem - reference)

**sigma**=*name\[,*name*,...\]* **\[required\]**  
One or more vertical uncertainty rasters, combined in quadrature

**sigma_const**=*float\[,*float*,...\]*  
Constant 1-sigma terms (meters) added in quadrature with the sigma rasters

**output_sigma**=*name* **\[required\]**  
Output propagated DoD uncertainty raster (sqrt of summed squares)

**output_lod**=*name*  
Output Level of Detection raster at the given confidence

**output_zscore**=*name*  
Output z-score raster (\|DoD\| / sigma)

**output_pvalue**=*name*  
Output two-tailed p-value raster

**output_class**=*name*  
Output categorical significance raster (erosion/deposition classes)

**confidence**=*float*  
Confidence level for the Level of Detection

Options: *0.0-1.0*

Default: *0.95*

**pmethod**=*string*  
Distribution used for the p-value raster

Options: *normal, student*

Default: *normal*

**df**=*integer*  
Degrees of freedom for the Student-t p-value (pmethod=student)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.dem.errprop* propagates per-source vertical uncertainty into a DEM of Difference (DoD) and derives change-significance products from the combined uncertainty. It is the analytical core of a DoD workflow: it answers *how much of the measured elevation change is real* rather than measurement noise.

Given a DoD raster and one or more uncertainty (1 sigma) rasters, the tool combines the uncertainty sources in quadrature:

    sigma_DoD = sqrt(sigma_1^2 + sigma_2^2 + ... + sigma_n^2)

Cells where any source is NULL are left NULL, so the propagated uncertainty is only defined where every contributing source is defined. Typical sources are a vertical-accuracy raster for each input DEM (for example derived from land-cover class), plus optional co-registration or interpolation error terms.

The **sigma_const** option adds constant 1-sigma terms (meters) to the same quadrature as the **sigma** rasters. All sigma sources must be independent of the DoD being tested: deriving the uncertainty from the DoD itself (for example a windowed dispersion of the same map) inflates sigma exactly where change is real and suppresses its significance. Use the combined sigma from *r.dem.lod* (**output_sigma**) or independent error budgets.

From the propagated **output_sigma** the tool can additionally produce:

- **output_lod**: a Level of Detection raster, `LoD = z(confidence) * sigma_DoD`, where `z` is the two-tailed normal critical value. Cells of the DoD whose magnitude exceeds the LoD are considered significant change.
- **output_zscore**: the absolute z-score `|DoD| / sigma_DoD` (sigma is treated as known, so the statistic is z-based rather than Student-t; the magnitude discards the sign of change).
- **output_pvalue**: a two-tailed p-value raster, using either a normal approximation (Abramowitz and Stegun 26.2.17, evaluated in *r.mapcalc*) or a Student-t distribution with **df** degrees of freedom.
- **output_class**: a categorical erosion/deposition significance map. Each cell is labeled by the highest confidence level (68/90/95/99%) at which the change exceeds the corresponding LoD, signed by the direction of change.

## <span id="notes">NOTES</span>

The categorical output uses signed integer classes:

| Class | Meaning         | Class | Meaning         |
|-------|-----------------|-------|-----------------|
| -4    | Erosion ≥99%    | 1     | Deposition ≥68% |
| -3    | Erosion ≥95%    | 2     | Deposition ≥90% |
| -2    | Erosion ≥90%    | 3     | Deposition ≥95% |
| -1    | Erosion ≥68%    | 4     | Deposition ≥99% |
| 0     | Not significant |       |                 |

Category labels and a diverging color table are written automatically.

The propagated uncertainty raster pairs naturally with *r.dem.change*, which applies an LoD threshold and reports volumetric change. The **output_sigma** raster can be supplied to *r.dem.lod* as a precomputed uncertainty surface.

**confidence** must be strictly between 0 and 1; the normal critical value is infinite at 1 and zero at 0.5.

The tool requires the Python *scipy* package.

## <span id="examples">EXAMPLES</span>

The commands below use the example scene built in the *[r.dem](r.dem.html)* toolset manual, which is derived from the North Carolina sample dataset. Build it there first.

Turn the combined 1-sigma surface from *r.dem.lod* into significance products:

<div class="code">

    g.region raster=elev_lid792_1m

    r.dem.errprop dod=dod_debiased sigma=sigma_combined \
        output_sigma=sigma_dod output_lod=lod_95 \
        output_zscore=zscore output_class=significance confidence=0.95

</div>

The z-score raster is exactly `|DoD| / sigma`, and the class raster spans -4 to 4 across the four confidence levels in both directions.

The local sigma from *r.dem.lod* is undefined wherever no stable cell falls inside the window, and on this scene that includes the interior of the change features. Those cells stay NULL through the propagation, which is deliberate: a cell whose uncertainty is unknown is untestable. Where the whole map has to be classified, fall back to the flight-wide sigma:

<div class="code">

    r.mapcalc "sigma_filled = if(isnull(sigma_combined), 0.0890, sigma_combined)"

    r.dem.errprop dod=dod_debiased sigma=sigma_filled \
        output_sigma=sigma_dod output_class=significance

</div>

Combine several independent uncertainty sources, including constant terms, and use a Student-t distribution for the p-value:

<div class="code">

    r.dem.errprop dod=dod_debiased sigma=sigma_combined,bias_se \
        sigma_const=0.05 output_sigma=sigma_total \
        output_pvalue=pvalue pmethod=student df=120

</div>

<div align="center" style="margin: 10px">

[<img src="r_dem_errprop_classes.png" data-border="0" width="600" alt="r.dem.errprop example" />](r_dem_errprop_classes.png)  
*Figure: z-score and the categorical significance classes at the 68, 90, 95, and 99 percent levels.*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.dem](r.dem.html)*, *[r.dem.change](r.dem.change.html)*, *[r.dem.lod](r.dem.lod.html)*, *[r.dem.stats](r.dem.stats.html)*, *[r.mapcalc](r.mapcalc.html)*, *[r.univar](r.univar.html)*

## <span id="authors">AUTHORS</span>

Corey T. White, Center for Geospatial Analytics, NC State University

## SOURCE CODE

Available at: [r.dem.errprop source code](https://github.com/OSGeo/grass-addons/tree/raster/r.dem/r.dem.errprop) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.dem/r.dem.errprop))

Latest change: Thursday Aug 20 19:32:37 2026 in commit: d08d3855fee677cee756453b391ad877fbafbb53

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
