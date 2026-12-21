<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.timeofconcentration*** - Computes per-cell time of concentration (Tc) using the Kirpich equation from longest upstream flow-path length and path-average slope.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [time of concentration](keywords.html#time%20of%20concentration), [SCS](keywords.html#SCS)

## SYNOPSIS

<div id="name">

**r.timeofconcentration**  

</div>

**r.timeofconcentration --help**  

<div id="synopsis">

**r.timeofconcentration** **elevation**=*name* **direction**=*name* **streams**=*name* **time_concentration**=*name* \[**outlets**=*name*\] \[**slope_min**=*float*\] \[**length_min**=*float*\] \[**vertical_units**=*string*\] \[**factor**=*float*\] \[**length**=*name*\] \[**drop**=*name*\] \[**sbar**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**elevation**=*name* **\[required\]**  
Name of input elevation raster map \[m\]

**direction**=*name* **\[required\]**  
Name of input flow direction raster map (from r.watershed or r.stream.extract)

**streams**=*name* **\[required\]**  
Name of input stream raster map consistent with 'direction' (from r.watershed or r.stream.extract)

**time_concentration**=*name* **\[required\]**  
Name for output time of concentration raster map \[hours\]

**outlets**=*name*  
Name of optional input outlets raster map; when set, Tc is reported only at these cells

**slope_min**=*float*  
Minimum path-average slope (unitless) to avoid division by zero on flats

Default: *1e-4*

**length_min**=*float*  
Minimum upstream flow-path length to report Tc \[m\]

Default: *10*

**vertical_units**=*string*  
Vertical units of elevation raster (converted to meters internally)

Options: *meters, feet, factor*

Default: *meters*

**factor**=*float*  
Conversion factor to meters when vertical_units=factor (ensure factor \* units = meters)

**length**=*name*  
Name for optional output longest upstream flow-path length raster map L \[m\]

**drop**=*name*  
Name for optional output flow-path elevation drop raster map delta_z (\>= 0) \[m\]

**sbar**=*name*  
Name for optional output path-average slope raster map S_bar = max(delta_z / L, slope_min) \[unitless\]

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#inputs" class="toc">Inputs</a>
  - <a href="#outputs" class="toc">Outputs</a>
- <a href="#notes" class="toc">Notes</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.timeofconcentration* generates a raster map of time of concentration (Tc) \[h\] for each cell, using the Kirpich equation based on the longest upstream flow-path length and path-average slope. This method, rooted in hydrologic practice, estimates how long it takes water to travel from the farthest point in a watershed to a given cell, aiding in runoff and flood analysis. The tool leverages elevation and flow direction data, optionally deriving streams if not provided, and supports diagnostic outputs like flow length and slope. All measurements use metric units (\[m\], \[h\]).

It simplifies water travel time estimation for high-level watershed planning: water flows downhill along paths defined by terrain, and Tc reflects the slowest route’s duration, influenced by distance and slope steepness. This is key for understanding how quickly runoff reaches streams or outlets.

### <span id="inputs">Inputs</span>

**elevation:** Raster of elevation \[m\]. Required input to derive terrain slopes and flow paths.

**direction:** Flow-direction raster (GRASS-coded; from `r.watershed` or `r.stream.extract`). Required to trace upstream flow paths; defines the drainage network for accumulation.

**streams:** Stream raster and must be consistent with `direction` (i.e., produced from the same run of `r.watershed` or from `r.stream.extract` on the same DEM).

**outlets:** Optional raster of outlet points; Tc is computed only at these cells (NULL elsewhere), respecting the current mask/region.

**slope_min:** Minimum path-average slope \[unitless\] (`10^{-4}` default). Prevents division by zero on flat areas by setting a floor value.

**length_min:** Minimum upstream flow-path length \[m\] (10 default). Ensures Tc is reported only where flow paths are significant.

**vertical_units:** optional parameter that defines the vertical units of the elevation raster. It accepts three values: `meters`, `feet`, or `factor`, and defaults to `meters`. When `vertical_units=meters`, no conversion is applied. When `vertical_units=feet`, elevation drops are multiplied by `1/3.28084` to convert them to meters. When `vertical_units=factor`, the module multiplies elevation drops by the user-supplied factor.

**factor:** Required only when `vertical_units=factor`. It must convert the user’s vertical unit to meters (`factor × <your vertical unit> = meters`), and the user is responsible for providing the correct factor.

### <span id="outputs">Outputs</span>

**output:** A raster map of time of concentration per cell \[h\], computed using the Kirpich equation:

    $$
    T_c \;=\; \frac{K \cdot L^a \cdot S_{\text{avg}}^b}{60}
    $$

where `L` is upstream flow-path length \[m\], `S_{\text{avg}}` is path-average slope \[unitless\], `K = 0.01947`, `a = 0.77`, `b = -0.385` are Kirpich constants, and the result is converted from minutes to hours by dividing by 60. Tc is NULL if `L < length_min` or outlets are undefined.

**length:** Optional output raster of longest upstream flow-path length per cell \[m\], derived from `r.stream.distance`.

**drop:** Optional output raster of flow-path elevation drop per cell \[m\] (≥ 0), computed as the maximum elevation difference.

**sbar:** Optional raster of path-average slope per cell \[unitless\], calculated as `S_{\text{avg}} = \max(\frac{\Delta z}{L}, \text{slope}_\text{min})`, where `\Delta z` is the drop and `L` is the length.

## <span id="notes">Notes</span>

- CRS-aware distance `r.stream.distance` returns lengths in meters, even if the CRS is geographic or projected (meters or feet).
- Static Tc Tc is a steady-state estimate; no temporal routing or storage is modeled.

## <span id="example">EXAMPLE</span>

These examples use the North Carolina sample dataset.

Calculate time of concentration using `r.watershed` and `r.timeofconcentration`:

``` sh
# set the region
g.region -p raster=elevation

# calculate positive flow accumulation and drainage directions using r.watershed
r.watershed -sa elevation=elevation drainage=fdr stream=str threshold=10

# compute the time of concentration
r.timeofconcentration elevation=elevation direction=fdr streams=str tc=tc_nc

# use length_min parameter for coarser tc on important streams only
r.timeofconcentration elevation=elevation direction=fdr streams=str tc=tc_nc_250 length_min=250

# if the vertical units of the DEM are in feet
r.timeofconcentration elevation=elevation vunits=feet dir=fdr str=str tc=tc

# if the vertical units of the DEM are in units other than meters or feet (e.g., cm)
r.timeofconcentration elevation=elevation vunits=factor factor=0.01 dir=fdr str=str tc=tc
```

![r_timeofconcentration example](tc_nc.png)  
Figure: Output from `r.timeofconcentration` with length_min=250 on NC dataset zoomed near the watershed outlet

## <span id="references">REFERENCES</span>

1.  Kirpich, Z. P. (1940). Time of concentration of small agricultural watersheds. *Civil Eng.*, 10(6), 362.
2.  United States Department of Agriculture, Natural Resources Conservation Service. (2008). *National Engineering Handbook*, Part 630 Hydrology: Chapter 15 – Time of Concentration (210-VI-NEH)

## <span id="see-also">SEE ALSO</span>

*[r.watershed](https://grass.osgeo.org/grass-stable/manuals/r.watershed.html), [r.stream.distance](https://grass.osgeo.org/grass-stable/manuals/addons/r.stream.distance.html), [r.curvenumber](https://grass.osgeo.org/grass-stable/manuals/addons/r.curvenumber.html), [r.runoff](https://grass.osgeo.org/grass-stable/manuals/addons/r.runoff.html)*

## <span id="authors">AUTHORS</span>

Abdullah Azzam ([HydroCS](https://hydro.isnew.info/), Department of Civil and Environmental Engineering, New Mexico State University)

## SOURCE CODE

Available at: [r.timeofconcentration source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.timeofconcentration) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.timeofconcentration))

Latest change: Friday Jun 05 06:29:26 2026 in commit: 53f31e86cbb411fac643c03586cd8b96b4439b20

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
