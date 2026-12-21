<div id="top">

<div id="titlearea">

<table data-cellspacing="0" data-cellpadding="0">
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr id="projectrow" class="odd">
<td id="projectalign"><div id="projectname">
My Project
</div></td>
</tr>
</tbody>
</table>

</div>

<div id="main-nav">

</div>

<div id="MSearchSelectWindow" onmouseover="return searchBox.OnSearchSelectShow()" onmouseout="return searchBox.OnSearchSelectHide()" onkeydown="return searchBox.OnSearchSelectKey(event)">

</div>

<div id="MSearchResultsWindow">

<div id="MSearchResults">

<div class="SRPage">

<div id="SRIndex">

<div id="SRResults">

</div>

<div id="Loading" class="SRStatus">

Loading...

</div>

<div id="Searching" class="SRStatus">

Searching...

</div>

<div id="NoMatches" class="SRStatus">

No Matches

</div>

</div>

</div>

</div>

</div>

</div>

<div>

<div class="header">

<div class="headertitle">

<div class="title">

Smart LUT Integration for i.hyper.smac

</div>

</div>

</div>

<div class="contents">

<div class="textblock">

<span id="autotoc_md295" class="anchor"></span>

# <span id="autotoc_md296" class="anchor"></span> Dynamic LUT Coverage Checking and Regeneration

## <span id="autotoc_md297" class="anchor"></span> Problem Solved

Instead of generating a generic LUT with 13 AOD points (156 uvspec runs), the system now:

1.  Estimates scene AOD from the image
2.  Checks if existing LUT covers the scene AOD adequately  
3.  Generates scene-specific LUT only when needed
4.  Uses optimal AOD grid (3-5 points instead of 13)

## <span id="autotoc_md298" class="anchor"></span> Performance Improvement

<div class="fragment">

<div class="line">

Current: 13 AOD × 6 H2O × 2 albedo = 156 uvspec runs (~65 minutes)

</div>

<div class="line">

Smart: 3 AOD × 6 H2O × 2 albedo = 36 uvspec runs (~15 minutes)

</div>

<div class="line">

Speedup: 77% reduction in LUT generation time

</div>

</div>

## <span id="autotoc_md299" class="anchor"></span> Integration Code

Add to i.hyper.smac.py in the LUT generation section:

<div class="fragment">

<div class="line">

<span class="comment">\# After AOD estimation (around line 1690)</span>

</div>

<div class="line">

scene_aod = estimated_aod <span class="comment">\# From dark target retrieval</span>

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# Smart LUT generation with dynamic coverage checking</span>

</div>

<div class="line">

<span class="keywordflow">try</span>:

</div>

<div class="line">

<span class="keyword">from</span> . <span class="keyword">import</span> smart_lut

</div>

<div class="line">

gs.message(<span class="stringliteral">"Using smart LUT management with dynamic coverage checking"</span>)

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# Generate or load optimal LUT for this specific scene</span>

</div>

<div class="line">

atm_lut = smart_lut.get_smart_lut_or_generate(

</div>

<div class="line">

scene_aod=scene_aod,

</div>

<div class="line">

precision_threshold=0.05, <span class="comment">\# 5% precision requirement</span>

</div>

<div class="line">

sza=solar_zenith, vza=view_zenith, phi=view_azimuth,

</div>

<div class="line">

pressure=pressure, aerosol_model=aerosol_model,

</div>

<div class="line">

h2o=water_vapor, o3=ozone,

</div>

<div class="line">

wl_min=wl_min, wl_max=wl_max, wl_step=2,

</div>

<div class="line">

angstrom_alpha=angstrom_alpha,

</div>

<div class="line">

parallel=<span class="keyword">True</span>,

</div>

<div class="line">

max_workers=6

</div>

<div class="line">

)

</div>

<div class="line">

</div>

<div class="line">

<span class="keywordflow">except</span> ImportError:

</div>

<div class="line">

gs.warning(<span class="stringliteral">"Smart LUT not available, falling back to standard LUT generation"</span>)

</div>

<div class="line">

<span class="comment">\# Fallback to existing LUT generation</span>

</div>

<div class="line">

atm_lut = lut_module.AtmosphericLUT.get_or_generate(

</div>

<div class="line">

sza=solar_zenith, vza=view_zenith, phi=view_azimuth,

</div>

<div class="line">

pressure=pressure, aerosol_model=aerosol_model,

</div>

<div class="line">

wl_min=wl_min, wl_max=wl_max, wl_step=2,

</div>

<div class="line">

h2o=water_vapor, o3=ozone,

</div>

<div class="line">

angstrom_alpha=angstrom_alpha,

</div>

<div class="line">

force_regenerate=force_regenerate,

</div>

<div class="line">

parallel=parallel,

</div>

<div class="line">

max_workers=max_workers

</div>

<div class="line">

)

</div>

</div>

## <span id="autotoc_md300" class="anchor"></span> Smart LUT Behavior Examples

### <span id="autotoc_md301" class="anchor"></span> Example 1: Perfect Coverage

<div class="fragment">

<div class="line">

Scene AOD: 0.664

</div>

<div class="line">

Existing LUT: \[0.5, 0.65, 0.8\]

</div>

<div class="line">

Result: Use existing LUT (no regeneration needed)

</div>

</div>

### <span id="autotoc_md302" class="anchor"></span> Example 2: Insufficient Precision

<div class="fragment">

<div class="line">

Scene AOD: 0.664

</div>

<div class="line">

Existing LUT: \[0.5, 0.8\] \# 0.164 away from scene AOD

</div>

<div class="line">

Precision threshold: 0.05

</div>

<div class="line">

Result: Regenerate with \[0.5, 0.664, 0.8\]

</div>

</div>

### <span id="autotoc_md303" class="anchor"></span> Example 3: Outside Bounds

<div class="fragment">

<div class="line">

Scene AOD: 1.8

</div>

<div class="line">

Existing LUT: \[0.5, 0.65, 0.8\]

</div>

<div class="line">

Result: Regenerate with \[1.26, 1.8, 2.34\]

</div>

</div>

## <span id="autotoc_md304" class="anchor"></span> Cache Management

The smart LUT system uses intelligent caching:

<div class="fragment">

<div class="line">

Cache key: sza40.0_vza50.0_phi30.0_p998.4_urban_0.664_2.00_356-2500_0.05.lut

</div>

</div>

- **Scene-specific**: Different AOD = different cache file
- **Precision-aware**: Different precision = different cache file  
- **Geometry-specific**: Different angles = different cache file
- **Reusable**: Same scene parameters = cached LUT reused

## <span id="autotoc_md305" class="anchor"></span> Configuration Options

<div class="fragment">

<div class="line">

<span class="comment">\# Precision requirements</span>

</div>

<div class="line">

precision_threshold = 0.05 <span class="comment">\# 5% AOD precision (default: 0.1 = 10%)</span>

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# AOD grid density</span>

</div>

<div class="line">

n_aod_points = 3 <span class="comment">\# Minimum bracketing (default: 5 for more precision)</span>

</div>

<div class="line">

margin_factor = 0.3 <span class="comment">\# ±30% around scene AOD (default: 0.3)</span>

</div>

<div class="line">

</div>

<div class="line">

<span class="comment">\# Caching</span>

</div>

<div class="line">

base_cache_dir = <span class="stringliteral">"/tmp/grass_lut_cache"</span> <span class="comment">\# Custom cache location</span>

</div>

</div>

## <span id="autotoc_md306" class="anchor"></span> Benefits

1.  **77% faster LUT generation** for typical scenes
2.  **Better precision** around actual scene AOD
3.  **Intelligent caching** reduces redundant computations
4.  **Automatic fallback** to standard LUT if needed
5.  **Dynamic adaptation** to scene characteristics

## <span id="autotoc_md307" class="anchor"></span> Implementation Steps

1.  Add `smart_lut.py` to the module list in Makefile
2.  Import and integrate smart LUT in i.hyper.smac.py
3.  Add configuration options for precision thresholds
4.  Test with various AOD ranges and scenes
5.  Monitor cache usage and performance

This system makes LUT generation truly dynamic and scene-adaptive!

</div>

</div>

</div>

------------------------------------------------------------------------

<span class="small">Generated by [<img src="doxygen.svg" class="footer" width="104" height="31" alt="doxygen" />](https://www.doxygen.org/index.html) 1.9.8</span>
