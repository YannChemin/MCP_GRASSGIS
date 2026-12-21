<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.ocean*** - Renders ocean areas of a raster map with a realistic visual appearance

## KEYWORDS

[imagery](imagery.html), [raster](topic_raster.html), [ocean](keywords.html#ocean), [visualization](keywords.html#visualization), [color](keywords.html#color), [depth](keywords.html#depth), [bathymetry](keywords.html#bathymetry)

## SYNOPSIS

<div id="name">

**i.ocean**  

</div>

**i.ocean --help**  

<div id="synopsis">

**i.ocean** \[-**wslfd**\] \[**input**=*name*\] **output**=*name* \[**depth**=*name*\] \[**ocean_value**=*float*\] \[**depth_min**=*float*\] \[**latitude**=*float*\] \[**style**=*string*\] \[**deco_scale**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-w**  
Add wave / ripple texture

Overlays sinusoidal wave patterns scaled to the current pixel size

**-s**  
Simulate depth from distance to shore

When no depth map is given, estimates depth using distance transform from land pixels

**-l**  
Apply subtle north-south warmth gradient

Mimics the visible SST gradient within the scene latitude band

**-f**  
Add multi-scale turbulence and coastal foam

Generates a physically-based ocean surface using the Phillips spectrum (FFTW3) with multi-octave frequency content, coastal whitecap foam intensified near the shore, and directional swell banding — replicating the painted-water appearance of realistic cartographic ocean renderings

**-d**  
Add maritime decorations

Scatters sea wildlife (whales, dolphins, fish schools, octopus) and maritime objects (treasure chests, floating crates, sunken ships) across the ocean surface as both raster stamps and a GRASS vector silhouette map at real-world scale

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

**input**=*name*  
Ocean mask raster

Raster whose cells equal to ocean_value are treated as ocean; mutually optional with depth

**output**=*name* **\[required\]**  
Output ocean visualization raster

Floating-point raster carrying depth-index values and ocean colour rules

**depth**=*name*  
Bathymetric depth raster (positive = metres below surface)

Drives the colour gradient; also used as ocean source when no input mask is given; integer (CELL) maps are smoothed automatically

**ocean_value**=*float*  
Cell value in the input mask that represents ocean

Cells with this value are treated as ocean; ignored when only depth is supplied

Default: *1*

**depth_min**=*float*  
Minimum depth value to treat as ocean

Cells in the depth map with value \>= depth_min become ocean; use 0 for GEBCO-style maps, a negative value for elevation/DEM maps

Default: *0*

**latitude**=*float*  
Reference latitude (decimal degrees, -90 to 90)

Auto-detected from the map centre when omitted

**style**=*string*  
Ocean colour style

Overrides the auto-detected latitude zone

Options: *auto, tropical, subtropical, temperate, subpolar, polar*

Default: *auto*

**auto**: Derive style from latitude

**tropical**: Warm turquoise (\< 23.5 deg)

**subtropical**: Blue-green (23.5-35 deg)

**temperate**: Cool blue (35-60 deg)

**subpolar**: Steel blue (60-75 deg)

**polar**: Icy pale blue (\> 75 deg)

**deco_scale**=*float*  
Vector decoration size multiplier

Scale factor applied to the real-world silhouette dimensions of all maritime decorations in the vector output map. Use values \> 1 to enlarge decorations that appear too small at the current map scale, \< 1 to reduce oversized features. Default 1.0 uses biologically/historically accurate sizes (blue whale 28 m, trireme 37 m, dolphin 3 m, etc.).

Default: *1.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#ocean-mask-sources" class="toc">Ocean mask sources</a>
  - <a href="#depth-index" class="toc">Depth index</a>
  - <a href="#integer-depth-smoothing" class="toc">Integer depth smoothing</a>
  - <a href="#phillips-spectrum-turbulence-and-foam-(-f)" class="toc">Phillips-spectrum turbulence and foam (-f)</a>
  - <a href="#maritime-decorations-(-d)" class="toc">Maritime decorations (-d)</a>
  - <a href="#vessel-silhouettes" class="toc">Vessel silhouettes</a>
  - <a href="#ram-check-and-partial-load-mode" class="toc">RAM check and partial-load mode</a>
  - <a href="#multi-core-parallelism" class="toc">Multi-core parallelism</a>
  - <a href="#colour-palettes" class="toc">Colour palettes</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#basic-ocean-rendering-from-a-land/sea-mask" class="toc">Basic ocean rendering from a land/sea mask</a>
  - <a href="#using-a-bathymetric-depth-map" class="toc">Using a bathymetric depth map</a>
  - <a href="#combining-mask-and-depth-with-all-effects" class="toc">Combining mask and depth with all effects</a>
  - <a href="#overlaying-ocean-on-a-land-hillshade" class="toc">Overlaying ocean on a land hillshade</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.ocean* renders ocean areas of a raster map with a realistic visual appearance. It combines depth-based colour gradients, latitude-driven colour temperature, optional wave textures, physically-based ocean turbulence with coastal foam, and optional maritime decorations to produce a styled, floating-point output raster with an automatically tuned ocean colour table. The module is written in C with OpenMP parallelism and uses FFTW3 for spectral ocean surface synthesis. At least one of **input** or **depth** must be provided. Non-ocean pixels are set to null in the output so the result composites cleanly over any land base map when displayed with *d.rast*. Processing progress is reported as a percentage through both the terminal and the GRASS GUI progress bar. All raster computations use all available CPU cores automatically.

The **input** parameter specifies an ocean mask raster. Cells whose value equals **ocean_value** (default: 1) are treated as ocean; all other cells become null in the output.

The **depth** parameter specifies a bathymetric depth raster with positive values representing depth in metres below the surface (e.g. GEBCO). When **depth** is supplied it drives the colour gradient: shallow areas receive lighter, warmer colours and deep areas receive darker, cooler colours. When **input** is omitted, **depth** additionally defines the ocean extent by thresholding. When the depth map is stored as an integer raster (CELL type), it is automatically smoothed with a 3×3 neighbourhood average before normalisation to remove staircase artefacts from the rendered gradient.

The **depth_min** option sets the minimum value in the **depth** map that is considered ocean. Use 0 (default) for standard bathymetric maps. For DEM or elevation maps where negative values represent water, set **depth_min** to a negative value such as -0.1.

The **latitude** option sets the reference latitude in decimal degrees used to select the colour palette. When omitted the latitude is auto-detected from the centre of the current computational region.

The **style** option overrides the auto-detected latitude zone and forces a specific colour palette: *auto*, *tropical*, *subtropical*, *temperate*, *subpolar*, or *polar*.

The **-w** flag adds a sinusoidal wave texture. The wave period and amplitude are calibrated to the pixel size of the current computational region so that the result looks realistic at any scale.

The **-s** flag estimates a depth proxy from the Euclidean distance of each ocean pixel to the nearest land pixel using an in-memory two-pass distance transform (Meijster 2000).

The **-l** flag applies a subtle north–south warmth gradient across the scene, mimicking the visible sea-surface-temperature gradient.

The **-f** flag generates a physically-based ocean surface using the Phillips power spectrum computed by FFTW3. Foam appears where wave crests exceed a threshold, amplified near the coast via an exponential shore-proximity factor derived from a two-pass Euclidean distance transform.

The **-d** flag scatters maritime decorations across the ocean surface: whale, dolphin, fish school, octopus, treasure chest, floating crate, and sunken ship. Placement density is proportional to ocean area; a fixed-seed PRNG ensures reproducible results. A GRASS vector map is simultaneously created with the same name as the output raster, containing real-world-scale silhouette lines for each decoration. Use **deco_scale** to enlarge or shrink the vector silhouettes to match your map scale.

The module performs a RAM feasibility check before allocating raster buffers. When estimated peak usage exceeds 80 % of available memory the **-f** flag is automatically disabled with a warning. When it exceeds 95 % a fatal error is raised with advice to reduce the computational region.

## <span id="notes">NOTES</span>

### <span id="ocean-mask-sources">Ocean mask sources</span>

The ocean extent can come from two sources:

1.  **input** mask — an existing raster in which one cell value marks water, specified with **ocean_value**.
2.  **depth** map alone — ocean pixels are identified as cells in the **depth** map whose value is at or above **depth_min**.

When both **input** and **depth** are provided, **input** defines the ocean extent and **depth** drives only the colour gradient.

### <span id="depth-index">Depth index</span>

All depth information is normalised to a *depth index* ranging from 0 (shoreline) to 1000 (abyssal plain). Three strategies apply in priority order:

1.  **depth** map — absolute depths rescaled to 0–1000.
2.  **-s** flag — shore distance rescaled to 0–1000.
3.  Default — flat index of 500.

### <span id="integer-depth-smoothing">Integer depth smoothing</span>

When the **depth** map is integer (CELL type), a 3×3 neighbourhood average converts it to DCELL before normalisation, eliminating staircase terracing in the rendered gradient. FCELL and DCELL maps are passed through unchanged.

### <span id="phillips-spectrum-turbulence-and-foam-(-f)">Phillips-spectrum turbulence and foam (-f)</span>

The ocean surface height field is generated using the Phillips power spectrum:

      P(k) = A · exp(−1/(k·L)²) / k&sup4; · |k̂ · ŵ|²

where *k* is the wavenumber, *L = V²/g* is the dominant length scale from wind speed *V*, and *ŵ* is the unit wind direction. A 2-D real inverse FFT (`fftw_plan_dft_c2r_2d`) produces the spatial height field. Gaussian noise is generated per-thread with Box-Muller for thread safety. Coastal foam is amplified using an exponential decay factor applied to the shore distance field.

### <span id="maritime-decorations-(-d)">Maritime decorations (-d)</span>

Each decoration type is rendered both as a small pixel-art raster stamp and as a real-world-scale vector silhouette. Vector shapes are derived from biological/historical data; small objects (treasure chest, floating crate) are bumped up to the dolphin minimum (3 m) so that all types share a homogeneous minimum ground footprint on the map. The 3D mesh reference for the sunken ship is the 0AD `hele_ship_bireme.dae` model (beam 8.8 m, length 49.2 m in-game), scaled to the canonical historical trireme dimensions.

| Type                  | Pixels | Depth range | Density    | Vector length | Vector width |
|-----------------------|--------|-------------|------------|---------------|--------------|
| Whale (blue whale)    | 13     | 400–900     | 0.0008/km² | 28 m          | 7 m          |
| Dolphin (bottlenose)  | 5      | 100–700     | 0.002/km²  | 3 m           | 0.7 m        |
| Fish school           | 8      | 0–800       | 0.008/km²  | 15 m          | 15 m         |
| Octopus               | 9      | 50–600      | 0.003/km²  | 3 m           | 3 m          |
| Treasure chest        | 4      | 0–500       | 0.0001/km² | 3 m \*        | 2 m \*       |
| Floating crate        | 6      | 0–350       | 0.001/km²  | 3 m \*        | 3 m \*       |
| Sunken ship (trireme) | 20     | 200–900     | 0.0003/km² | 37 m          | 7 m          |

\* bumped from real size (~1–1.2 m) to the dolphin minimum.

### <span id="vessel-silhouettes">Vessel silhouettes</span>

The vector map draws the 17 vessel types (sunken trireme, war vessels, merchant ships) from smooth outlines: cubic Bézier hulls, arcs, ellipses and rounded rectangles, tessellated to about 1 m chords so that they stay smooth at any scale. Each vessel carries its deck details: forecastle break, cargo tanks with their hatches, pipe rack and manifold, hose cranes, the accommodation block with its bridge wings, funnel and lifeboats, Moss spheres, hatch covers, container bays and lashing bridges, cargo cranes, mooring arcs; for submarines a Myring hull with sail, sail planes, stern planes and rudder. Closed parts are written as areas, nested or apart, with their centroid at a point inside the part and clear of the parts drawn on it; open parts (pipes, cranes, lashing bridges) are lines. The attribute table gives each category its type, length, width and **deco_scale**.

Merchant dimensions are those of typical ships of each type:

| Type                         | Length | Beam |
|------------------------------|--------|------|
| Crude oil tanker (Aframax)   | 250 m  | 44 m |
| LNG carrier (Moss type)      | 290 m  | 49 m |
| Bulk carrier (Capesize)      | 300 m  | 50 m |
| Product tanker (MR)          | 180 m  | 32 m |
| Container ship (Neo-Panamax) | 300 m  | 48 m |
| General cargo ship           | 140 m  | 22 m |

The silhouettes are generated by `tools/gen_vessels.py` into `vessel_shapes.h` (compiled in) and `vessel_shapes.json` (the same geometry with part labels, for other tools). Edit the generator, not the header.

### <span id="ram-check-and-partial-load-mode">RAM check and partial-load mode</span>

Before allocating raster buffers the module reads `/proc/meminfo` (Linux) to compare estimated peak usage against available RAM:

- \< 60 % available — proceed normally.
- 60–80 % — warning issued, processing continues.
- 80–95 % — warning issued; **-f** (FFTW3 foam) is automatically disabled to reduce peak memory by ~3×.
- ≥ 95 % — fatal error; use `g.region` to reduce the computational region.

The main memory consumers are: mask and depth-index buffers (2 × *N* × 8 bytes), FFTW3 complex and real arrays (~3 × *N* × 8 bytes), and the shore distance float array (*N* × 4 bytes), where *N* = rows × cols.

### <span id="multi-core-parallelism">Multi-core parallelism</span>

All inner row loops use `#pragma omp parallel for` with `omp_get_max_threads()` threads. Set `OMP_NUM_THREADS` to limit CPU usage.

### <span id="colour-palettes">Colour palettes</span>

| Style       | Latitude zone | Character               |
|-------------|---------------|-------------------------|
| tropical    | \< 23.5°      | Bright turquoise / cyan |
| subtropical | 23.5 – 35°    | Warm blue-green         |
| temperate   | 35 – 60°      | Clear cool blue         |
| subpolar    | 60 – 75°      | Steel blue              |
| polar       | \> 75°        | Icy pale blue           |

## <span id="examples">EXAMPLES</span>

### <span id="basic-ocean-rendering-from-a-land/sea-mask">Basic ocean rendering from a land/sea mask</span>

<div class="code">

    r.mapcalc "sea_mask = if(elevation < 0, 1, null())"
    i.ocean input=sea_mask output=ocean_view
    d.rast map=ocean_view

</div>

### <span id="using-a-bathymetric-depth-map">Using a bathymetric depth map</span>

Integer (CELL) depth maps are smoothed automatically.

<div class="code">

    i.ocean depth=gebco_bathy output=ocean_view

</div>

### <span id="combining-mask-and-depth-with-all-effects">Combining mask and depth with all effects</span>

<div class="code">

    i.ocean input=sea_mask depth=gebco_bathy output=ocean_full \
            style=tropical -w -f -l -d
    d.rast map=ocean_full

</div>

### <span id="overlaying-ocean-on-a-land-hillshade">Overlaying ocean on a land hillshade</span>

<div class="code">

    r.relief input=elevation output=hillshade
    i.ocean input=sea_mask depth=gebco_bathy output=ocean_deep -w -f -l
    d.shade shade=hillshade color=ocean_deep

</div>

## <span id="see-also">SEE ALSO</span>

*[r.neighbors](r.neighbors.html)*, *[r.colors](r.colors.html)*, *[r.relief](r.relief.html)*, *[r.lake](r.lake.html)*, *[d.rast](d.rast.html)*, *[d.shade](d.shade.html)*, *[d.vect](d.vect.html)*, *[v.db.addtable](v.db.addtable.html)*, *[m.proj](m.proj.html)*

## <span id="authors">AUTHORS</span>

i.ocean contributors, 2026.

## SOURCE CODE

Available at: [i.ocean source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.ocean) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.ocean))

Latest change: Thursday Oct 22 19:31:59 2026 in commit: f90c76f131f878c0f2163d5f16c0b8a11047500d

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
