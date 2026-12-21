<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.srtm*** - Imports SRTM HGT files into raster map.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [SRTM](keywords.html#SRTM)

## SYNOPSIS

<div id="name">

**r.in.srtm**  

</div>

**r.in.srtm --help**  

<div id="synopsis">

**r.in.srtm** \[-**1**\] **input**=*name* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-1**  
Input is a 1-arcsec tile (default: 3-arcsec)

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

**input**=*name* **\[required\]**  
Name of SRTM input tile (file without .hgt.zip extension)

**output**=*name*  
Name for output raster map (default: input tile)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.srtm* imports SRTM HGT files into GRASS. SRTM Version 1 and improved Version 2 data sets can be downloaded from NASA at this site:  
[http://dds.cr.usgs.gov/srtm/](https://web.archive.org/web/20200806210105/https://dds.cr.usgs.gov/srtm/) (archived)  
<https://earthexplorer.usgs.gov/>

Gap-filled SRTM Version 3 data can be downloaded from USGS at this site:  
<https://e4ftl01.cr.usgs.gov/MEASURES/SRTMGL3.003/2000.02.11/>

## <span id="notes">NOTES</span>

SRTM tiles are of 1 degree by 1 degree size. The SRTM filename contains the coordinates which refer to the **center** of the lower left pixel (e.g., N51E010: lower left cell center at 10E, 51N). To identify a tile name, a grid can be easily visualized by *[d.grid](d.grid.html)*:

<div class="code">

    d.grid size=1

</div>

To import TOPEX/SRTM30 PLUS data, use *[r.in.bin](r.in.bin.html)*.

## <span id="references">REFERENCES</span>

M. Neteler, 2005. [SRTM and VMAP0 data in OGR and GRASS.](https://grass.osgeo.org/newsletter/GRASSNews_vol3.pdf) *[GRASS Newsletter](https://grass.osgeo.org/newsletter/)*, Vol.3, pp. 2-6, June 2005. ISSN 1614-8746.

## <span id="see-also">SEE ALSO</span>

*[r.in.bin](r.in.bin.html), [r.in.srtm.region](https://grass.osgeo.org/grass8/manuals/addons/r.in.srtm.region.html) (Addon), [r.in.nasadem](https://grass.osgeo.org/grass8/manuals/addons/r.in.nasadem.html) (Addon)*

The [Shuttle Radar Topography Mission](https://web.archive.org/web/20240204072129/https://www2.jpl.nasa.gov/srtm/) homepage at NASA's JPL. (archived)  
The [SRTM Web Forum](https://web.archive.org/web/20071029205240/http://pub7.bravenet.com/forum/537683448/) (archived)

## <span id="authors">AUTHORS</span>

Markus Neteler  
Improved by W. Kyngesburye and H. Bowman  
Update for SRTM V3 by Markus Metz

## SOURCE CODE

Available at: [r.in.srtm source code](https://github.com/OSGeo/grass/tree/main/scripts/r.in.srtm) ([history](https://github.com/OSGeo/grass/commits/main/scripts/r.in.srtm))

Latest change: Saturday Oct 10 18:06:57 2026 in commit: 8f7506115d6125bf18f9edd87a39d4b7cbee59b7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
