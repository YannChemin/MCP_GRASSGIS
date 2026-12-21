<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.dem.change*** - DoD computation with cleanup, LoD masking, and volumetric summary

## KEYWORDS

[raster](raster.html), [DEM](topic_DEM.html), [change detection](keywords.html#change%20detection), [volume](keywords.html#volume), [geomorphology](keywords.html#geomorphology)

## SYNOPSIS

<div id="name">

**r.dem.change**  

</div>

**r.dem.change --help**  

<div id="synopsis">

**r.dem.change** \[-**nk**\] \[**dem**=*name*\] \[**reference**=*name*\] \[**dod**=*name*\] **lod**=*name* \[**output_dod**=*name*\] **output_sig**=*name* \[**volume_csv**=*name*\] \[**trim_percentile**=*float*\] \[**stable_mask**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Remove isolated significant cells (speckle) from the significant DoD

**-k**  
Report DoD distribution kurtosis (Fisher and Pearson)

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

**dem**=*name*  
Post-event DEM (co-registered); requires reference

**reference**=*name*  
Reference DEM; requires dem

**dod**=*name*  
Precomputed (e.g. debiased) DEM of Difference; alternative to dem+reference

**lod**=*name* **\[required\]**  
Level of Detection raster (from r.dem.lod or r.dem.errprop)

**output_dod**=*name*  
Raw DoD (dem - reference, no LoD masking); dem+reference path only

**output_sig**=*name* **\[required\]**  
Significant DoD (cells where \|dh\| \> LoD)

**volume_csv**=*name*  
CSV output with erosion/deposition/net volumes

**trim_percentile**=*float*  
Trim \|DoD\| blunders above this percentile before thresholding

Options: *0-100*

**stable_mask**=*name*  
Stable-terrain mask used to estimate the trim_percentile threshold (only used with trim_percentile)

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

*r.dem.change* computes a DEM of Difference (DoD) between a co-registered post-event DEM and a reference DEM, applies a Level of Detection (LoD) threshold to isolate significant change, and reports volumetric erosion, deposition, and net change. Optional cleanup stages remove gross blunders and isolated significant cells.

The pipeline is:

1.  **Raw DoD**: `output_dod = dem - reference`, the unmodified difference.
2.  **Blunder trimming** (optional, **trim_percentile**): cells whose absolute difference exceeds a percentile of `|DoD|` are dropped before thresholding. The threshold is estimated over **stable_mask** when supplied, and **stable_mask** requires **trim_percentile** (without it the mask has no effect and the parser rejects the combination), otherwise over the whole DoD.
3.  **LoD thresholding**: `output_sig` keeps cells where `|DoD|` exceeds the per-cell **lod** value (from *r.dem.lod* or *r.dem.errprop*).
4.  **Speckle removal** (optional, **-n**): isolated significant cells (no significant neighbour among the eight surrounding cells) are removed.
5.  **Volumetric summary**: erosion, deposition, and net volume in cubic metres (and cubic yards), optionally written to **volume_csv**.

With the **-k** flag the Fisher and Pearson kurtosis of the raw DoD distribution are reported as a diagnostic of noise and tail behavior.

A precomputed difference (typically the bias-corrected DoD from *r.dem.bias*) can be supplied via **dod** instead of **dem** and **reference**; the `input` column of **volume_csv** records which raster was analyzed.

## <span id="notes">NOTES</span>

The **lod** input is a per-cell raster, so a spatially varying Level of Detection from *r.dem.lod* (local mode) or *r.dem.errprop* can be used directly. A uniform LoD is simply a constant raster.

`output_dod` always holds the raw, unmodified difference. Blunder trimming and speckle removal affect only `output_sig` and the reported volumes, so the raw difference remains available for inspection.

On the **dem** plus **reference** path the difference has to be written somewhere, so **output_dod** is required there. It is rejected on the **dod** path, where the difference already exists and is analyzed as supplied.

Volumes are computed from significant cells only, using the current region cell size. Ensure the computational region matches the input DEM resolution.

The kurtosis diagnostic (**-k**) requires the Python *scipy* package.

## <span id="examples">EXAMPLES</span>

The commands below use the example scene built in the *[r.dem](r.dem.html)* toolset manual, which is derived from the North Carolina sample dataset. Build it there first.

Threshold the debiased difference against the detection limit and report volumes:

<div class="code">

    g.region raster=elev_lid792_1m

    r.dem.change -n dod=dod_debiased lod=lod_filled \
        output_sig=dod_significant volume_csv=volumes.csv

</div>

The volumes can be checked against the volumes *r.earthworks* moved when the scene was built; they land within a few percent.

The **-n** flag matters here. Without it, noise that clears the detection limit by chance is counted as change, and on this scene that inflates both volumes by roughly ten percent. Speckle removal drops isolated cells, which real erosion and deposition are not.

Trim blunders on stable ground first, remove isolated significant cells, and report the distribution kurtosis as a noise diagnostic:

<div class="code">

    r.dem.change dod=dod_debiased lod=lod_local \
        output_sig=dod_significant_clean \
        trim_percentile=99 stable_mask=stable_terrain -n -k

</div>

On the **dem** plus **reference** path the raw difference has to be written, so **output_dod** is required:

<div class="code">

    r.dem.change dem=dsm_post reference=elev_lid792_1m lod=lod_global \
        output_dod=dod_uncorrected output_sig=dod_significant_raw

</div>

<div align="center" style="margin: 10px">

[<img src="r_dem_change_volumes.png" data-border="0" width="600" alt="r.dem.change example" />](r_dem_change_volumes.png)  
*Figure: The known change added with r.earthworks, and the significant DoD recovered above the Level of Detection.*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.dem](r.dem.html)*, *[r.dem.coregister](r.dem.coregister.html)*, *[r.dem.errprop](r.dem.errprop.html)*, *[r.dem.lod](r.dem.lod.html)*, *[r.neighbors](r.neighbors.html)*, *[r.univar](r.univar.html)*

## <span id="authors">AUTHORS</span>

Corey T. White, Center for Geospatial Analytics, NC State University

## SOURCE CODE

Available at: [r.dem.change source code](https://github.com/OSGeo/grass-addons/tree/raster/r.dem/r.dem.change) ([history](https://github.com/OSGeo/grass-addons/commits/raster/r.dem/r.dem.change))

Latest change: Thursday Aug 20 19:32:37 2026 in commit: d08d3855fee677cee756453b391ad877fbafbb53

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
