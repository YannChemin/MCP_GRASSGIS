<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.carve*** - Generates stream channels.  
Takes vector stream data, transforms it to raster and subtracts depth from the output DEM.

## KEYWORDS

[raster](raster.html), [hydrology](topic_hydrology.html)

## SYNOPSIS

<div id="name">

**r.carve**  

</div>

**r.carve --help**  

<div id="synopsis">

**r.carve** \[-**n**\] **raster**=*name* **vector**=*name* **output**=*name* \[**points**=*name*\] \[**width**=*float*\] \[**depth**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
No flat areas allowed in flow direction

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

**raster**=*name* **\[required\]**  
Name of input raster elevation map

**vector**=*name* **\[required\]**  
Name of input vector map containing stream(s)

Or data source for direct OGR access

**output**=*name* **\[required\]**  
Name for output raster map

**points**=*name*  
Name for output vector map for adjusted stream points

**width**=*float*  
Stream width (in meters)

Default is raster cell width

**depth**=*float*  
Additional stream depth (in meters)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#known-issues" class="toc">KNOWN ISSUES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.carve* accepts vector stream data as input, transforms them to raster, and subtracts a default-depth + additional-depth from a DEM. If the given width is more than 1 cell, it will carve the stream with the given width. With the **-n** flag it should eliminate all flat cells within the stream, so when and if the water gets into the stream it will flow. The *points* option generates x,y,z for points which define the stream with the z-value of the bottom of the carved-in stream. These points can then be combined with contours to interpolate a new DEM with better representation of valleys.

## <span id="notes">NOTES</span>

*r.carve* does not create a depressionless DEM because many depressions are in flat areas and not in the streams.

## <span id="example">EXAMPLE</span>

North Carolina sample dataset:

<div class="code">

    # set computational region
    g.region raster=elev_lid792_1m -p

    # digitize a ditch for the farm pond
    echo "L  3 1
     638692.93595422 220198.90026383
     638737.42270627 220149.74706926
     638984.43306379 220148.19158842
     1     1" | v.in.ascii -n input=- output=ditch format=standard

    # visualize original data
    d.mon wx0
    d.rast elev_lid792_1m
    d.vect ditch

    # carve
    r.carve raster=elev_lid792_1m vector=ditch output=carved_dem width=3 depth=0.5

    # visualize resulting carved DEM map
    d.rast carved_dem

    # visualize
    r.relief input=elev_lid792_1m output=elev_lid792_1m_shaded
    r.relief input=carved_dem output=carved_dem_shaded
    d.rast elev_lid792_1m_shaded
    d.erase
    d.rast carved_dem_shaded

    # flow accumulation
    r.watershed elevation=elev_lid792_1m accumulation=elev_lid792_1m_accum
    r.watershed elevation=carved_dem accumulation=carved_dem_accum
    d.rast elev_lid792_1m_accum
    d.erase
    d.rast carved_dem_accum

    # differences
    r.mapcalc "accum_diff = elev_lid792_1m_accum - carved_dem_accum"
    r.colors accum_diff color=differences
    d.erase
    d.rast accum_diff

</div>

<table data-border="1">
<colgroup>
<col style="width: 50%" />
<col style="width: 50%" />
</colgroup>
<tbody>
<tr class="odd">
<td style="text-align: center;"><a href="r_carve_dem_orig.png"><img src="r_carve_dem_orig.png" data-border="0" width="300" height="321" alt="r.carve example: original DEM" /></a><br />
<em>Fig: Original 1m LiDAR based DEM with vector streams map on top</em></td>
<td style="text-align: center;"><a href="r_carve_dem_orig_shaded.png"><img src="r_carve_dem_orig_shaded.png" data-border="0" width="300" height="321" alt="r.carve example: original DEM shaded" /></a><br />
<em>Fig: Original 1m LiDAR based DEM shown as shaded terrain</em></td>
</tr>
<tr class="even">
<td style="text-align: center;"><a href="r_carve_dem_carved.png"><img src="r_carve_dem_carved.png" data-border="0" width="300" height="321" alt="r.carve example: carved DEM" /></a><br />
<em>Fig: Carved 1m LiDAR based DEM</em></td>
<td style="text-align: center;"><a href="r_carve_dem_carved_shaded.png"><img src="r_carve_dem_carved_shaded.png" data-border="0" width="300" height="321" alt="r.carve example: carved DEM shaded" /></a><br />
<em>Fig: Carved 1m LiDAR based DEM shown as shaded terrain</em></td>
</tr>
<tr class="odd">
<td style="text-align: center;"><a href="r_carve_dem_orig_accum.png"><img src="r_carve_dem_orig_accum.png" data-border="0" width="300" height="321" alt="r.carve example: original DEM flow accumulated" /></a><br />
<em>Fig: Flow accumulation in original 1m LiDAR based DEM</em></td>
<td style="text-align: center;"><a href="r_carve_dem_carved_accum.png"><img src="r_carve_dem_carved_accum.png" data-border="0" width="300" height="321" alt="r.carve example: carved DEM flow accumulation" /></a><br />
<em>Fig: Flow accumulation in carved 1m LiDAR based DEM</em></td>
</tr>
</tbody>
</table>

## <span id="known-issues">KNOWN ISSUES</span>

The module does not operate yet in latitude-longitude coordinate reference system. It has not been thoroughly tested, so not all options may work properly - but this was the intention.

## <span id="references">REFERENCES</span>

[Terrain modeling and Soil Erosion Simulations for Fort Hood and Fort Polk test areas](https://web.archive.org/web/20240310015553/http://fatra.cnr.ncsu.edu/~hmitaso/gmslab/reports/cerl99/rep99.html), by Helena Mitasova, Lubos Mitas, William M. Brown, Douglas M. Johnston, GMSL (Report for CERL 1999)

## <span id="see-also">SEE ALSO</span>

*[r.flow](r.flow.html), [r.fill.dir](r.fill.dir.html), [r.watershed](r.watershed.html)*

## <span id="authors">AUTHORS</span>

Bill Brown (GMSL)  
GRASS 6 update: Brad Douglas

## SOURCE CODE

Available at: [r.carve source code](https://github.com/OSGeo/grass/tree/main/raster/r.carve) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.carve))

Latest change: Wednesday Sep 30 09:38:16 2026 in commit: 678916f96cc5bbc23a540604f4d6e1208a17e2f3

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
