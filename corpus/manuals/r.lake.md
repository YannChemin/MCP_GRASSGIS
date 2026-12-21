<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.lake*** - Fills lake at given point to given level.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html), [hazard](keywords.html#hazard), [flood](keywords.html#flood)

## SYNOPSIS

<div id="name">

**r.lake**  

</div>

**r.lake --help**  

<div id="synopsis">

**r.lake** \[-**no**\] **elevation**=*name* **water_level**=*float* \[**lake**=*name*\] \[**coordinates**=*east,north*\] \[**seed**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Use negative depth values for lake raster map

**-o**  
Overwrite seed map with result (lake) map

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
Name of input elevation raster map

**water_level**=*float* **\[required\]**  
Water level

**lake**=*name*  
Name for output raster map

**coordinates**=*east,north*  
Seed point coordinates

Either this coordinates pair or a seed map have to be specified

**seed**=*name*  
Input raster map with given starting point(s) (at least 1 cell \> 0)

Either this parameter or a coordinates pair have to be specified

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#r.mapcalc-equivalent---for-grass-hackers" class="toc">r.mapcalc equivalent - for GRASS hackers</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.lake* fills a lake to a target water level from a given start point. The user can think of it as *[r.grow](r.grow.html)* with additional checks for elevation. The resulting raster map contains cells with values representing lake depth and NULL for all other cells beyond the lake. Lake depth is reported relative to specified water level (specified level = 0 depth).

This module uses a 3x3 moving window approach to find all cells that match three criteria and to define the lake:

- cells are below the specified elevation (i.e., water level);
- cells are connected with an initial cell (seed or coordinates pair value);
- cells are not NULL or masked.

The water level must be in DEM units.

## <span id="notes">NOTES</span>

The seed (starting) point can be a raster map with at least one cell value greater than zero, or a seed point can be specified as an E, N coordinate pair. If the seed is specified as a coordinate pair, an additional check is done to make sure that the target water level is above the level of the DEM. When a raster map is used as a seed, however, no such checks are done. Specifying a target water level below surface represented by DEM will result in an empty map. Note: a raster lake map created in a previous run can also be used as a seed map for a new run to simulate rising water levels.

The module will create a new map (**lake=foo**) or can be set to replace the input (**seed=bar**) map if the **-o** flag is used. The user can use **-o** flag to create animations of rising water level without producing a separate map for each frame. An initial seed map must be created to start the sequence, and will be overwritten during subsequent runs with resulting water levels maps (i.e., a single file serves for both input and output).

Negative output (the **-n** flag) is useful for visualisations in NVIZ. It equals the mapcalc's expression *"negative = 0 - positive"*.

### <span id="r.mapcalc-equivalent---for-grass-hackers">r.mapcalc equivalent - for GRASS hackers</span>

This module was initially created as a script using *[r.mapcalc](r.mapcalc.html)*. This had some limitations - it was slow and no checks where done to find out required iteration count. The shell script code (using *[r.mapcalc](r.mapcalc.html)*) used in the original script is shown below:

<div class="code">

    ${seedmap} = if( ${dem}, \
    if( if( isnull(${seedmap}),0,${seedmap} > 0), ${wlevel}-${dem}, \
     if( \
      if(isnull(${seedmap}[-1,0]),0, ${seedmap}[-1,0] > 0 && ${wlevel} > ${dem}) ||\
      if(isnull(${seedmap}[-1,1]),0, ${seedmap}[-1,1] > 0 && ${wlevel} > ${dem}) ||\
      if(isnull(${seedmap}[0,1]), 0, ${seedmap}[0,1] > 0  && ${wlevel} > ${dem}) ||\
      if(isnull(${seedmap}[1,1]), 0, ${seedmap}[1,1] > 0  && ${wlevel} > ${dem}) ||\
      if(isnull(${seedmap}[1,0]), 0, ${seedmap}[1,0] > 0  && ${wlevel} > ${dem}) ||\
      if(isnull(${seedmap}[1,-1]),0, ${seedmap}[1,-1] > 0 && ${wlevel} > ${dem}) ||\
      if(isnull(${seedmap}[0,-1]),0, ${seedmap}[0,-1] > 0 && ${wlevel} > ${dem}) ||\
      if(isnull(${seedmap}[-1,-1]),0, ${seedmap}[-1,-1] > 0 && ${wlevel} > ${dem}),\
     ${wlevel}-${dem}, null() )))

</div>

The `${seedmap}` variable is replaced by seed map names, `${dem}` with DEM map name, and `${wlevel}` with target water level. To get single water level, this code block is called with same level numerous times (in a loop) as the lake grows by single cells during single run.

## <span id="known-issues">KNOWN ISSUES</span>

- The entire map is loaded into RAM.
- A completely negative seed map will not work! At least one cell must have a value \> 0. Output from `r.lake -n` *cannot* be used as input in the next run.

## <span id="example">EXAMPLE</span>

Example of small flooding along a street (North Carolina sample dataset):

<div class="code">

    g.region raster=elev_lid792_1m -p

    # water accumulation next to street dam
    r.lake elev_lid792_1m coordinates=638759.3,220264.1 water_level=113.4 lake=flooding

    # draw resulting lake map over shaded terrain map
    r.relief input=elev_lid792_1m output=elev_lid792_1m_shade
    d.rast elev_lid792_1m_shade
    d.rast flooding
    d.vect streets_wake

</div>

<img src="r_lake_lidar_dem.jpg" data-border="1" />  
Small flooding along a street (*r.lake*, using Lidar 1m DEM)

## <span id="see-also">SEE ALSO</span>

*[r.mapcalc](r.mapcalc.html), [r.grow](r.grow.html), [r.plane](r.plane.html)*

## <span id="author">AUTHOR</span>

Maris Nartiss (maris.nartiss gmail.com)

## SOURCE CODE

Available at: [r.lake source code](https://github.com/OSGeo/grass/tree/main/raster/r.lake) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.lake))

Latest change: Saturday Sep 12 23:46:05 2026 in commit: a61ec86fd58bdea2a4c8ea9d4762fa06eb6162a5

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
