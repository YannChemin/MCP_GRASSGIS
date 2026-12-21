<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.srtm.region*** - Creates a DEM from 3 arcsec SRTM v2.1 or 1 arcsec SRTM v3 tiles.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [SRTM](keywords.html#SRTM)

## SYNOPSIS

<div id="name">

**r.in.srtm.region**  

</div>

**r.in.srtm.region --help**  

<div id="synopsis">

**r.in.srtm.region** \[-**n21z**\] **output**=*name* **username**=*string* **password**=*string* \[**url**=*string*\] \[**local**=*name*\] \[**region**=*xmin,ymin,xmax,ymax*\] \[**memory**=*integer*\] \[**method**=*string*\] \[**resolution**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Fill null cells

**-2**  
Import SRTM v2 tiles

Default: Import SRTM v3 tiles

**-1**  
Input is a 1-arcsec tile (default: 3-arcsec)

**-z**  
Create zero elevation for missing tiles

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

**output**=*name* **\[required\]**  
Name for output raster map

**username**=*string* **\[required\]**  
Username for authentication

**password**=*string* **\[required\]**  
Password for authentication

**url**=*string*  
Base URL to fetch SRTM tiles

**local**=*name*  
Local folder with SRTM tiles

Use local folder instead of URL to retrieve SRTM tiles

**region**=*xmin,ymin,xmax,ymax*  
Import subregion only (default is current region)

Format: xmin,ymin,xmax,ymax - usually W,S,E,N

**memory**=*integer*  
Memory in MB for interpolation

Default: *300*

**method**=*string*  
Resampling method to use for reprojection (required if location projection not longlat)

Options: *nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f, lanczos_f*

**nearest**: nearest neighbor

**bilinear**: bilinear interpolation

**bicubic**: bicubic interpolation

**lanczos**: lanczos filter

**bilinear_f**: bilinear interpolation with fallback

**bicubic_f**: bicubic interpolation with fallback

**lanczos_f**: lanczos filter with fallback

**resolution**=*float*  
Resolution of output raster map (required if location projection not longlat)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.srtm.region* imports all SRTM tiles covering the current region or region extents given with **region** into GRASS, patches the tiles together and optionally interpolates holes for SRTM V2.1. The SRTM V003 products are already void-filled.

*r.in.srtm.region* downloads ([SRTM product description](https://lpdaac.usgs.gov/documents/179/SRTM_User_Guide_V3.pdf))

- SRTMGL1 V003 tiles at 1 arc second (about 30 meters) resolution, void-filled from:  
  <https://e4ftl01.cr.usgs.gov/MEASURES/SRTMGL1.003/2000.02.11/>
- SRTMGL3 V003 tiles at 3 arc seconds (about 90 meters) resolution, void-filled from:  
  <https://e4ftl01.cr.usgs.gov/MEASURES/SRTMGL3.003/2000.02.11/>
- SRTM V2.1 tiles at 3 arc second (about 90 meters) resolution from: [http://dds.cr.usgs.gov/srtm/](http://dds.cr.usgs.gov/srtm/version2_1/SRTM3/)
- or, optionally *r.in.srtm.region* uses a local folder with previously downloaded SRTM data files if the **local** option is given.

Importantly, for the SRTM tiles download a user registration is needed at <https://urs.earthdata.nasa.gov/users/new>

In the user profile, two specific applications must be approved in the "My application" tab:

- "LP DAAC Data Pool" application, and
- "Earthdata Search" application.

## <span id="example">EXAMPLE</span>

Import of SRTMGL1 V003 (1 arc seconds ~ 30m) covering the current computational region:

<div class="code">

    # run in LatLong location - Sicily East, Italy
    g.region n=39 s=37 w=14 e=16 res=0:00:01 -p

    # use own credentials here
    r.in.srtm.region -1 user="my_nasa_user" password="my_nasa_pw" output=srtm_sicily_1arc memory=2000
    r.univar srtm_sicily_1arc

</div>

<div align="center" style="margin: 10px">

[<img src="r_in_srtm_region_etna.png" data-border="0" width="600" alt="r.in.srtm.region example" />](r_in_srtm_region_etna.png)  
*Figure: Eta volcano (Sicily, Italy) shown in NVIZ*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.in.srtm](https://grass.osgeo.org/grass-stable/manuals/r.in.srtm.html), [r.in.nasadem](r.in.nasadem.html) (addon)*

The [Shuttle Radar Topography Mission](http://www2.jpl.nasa.gov/srtm/) homepage at NASA's JPL (see also [MEaSUREs Data Product Table - SRTM](https://lpdaac.usgs.gov/product_search/?collections=MEaSUREs+SRTM&status=Operational&view=list)).

The [SRTM v3 documentation](https://lpdaac.usgs.gov/sites/default/files/public/measures/docs/NASA_SRTM_V3.pdf).

[SRTMGL1: NASA Shuttle Radar Topography Mission Global 1 arc second V003](https://lpdaac.usgs.gov/products/srtmgl1v003/)

NASA JPL. (2013). *NASA Shuttle Radar Topography Mission Global 1 arc second.* NASA LP DAAC. <https://doi.org/10.5067/MEaSUREs/SRTM/SRTMGL1.003>

## <span id="references">REFERENCES</span>

M. Neteler, 2005. [SRTM and VMAP0 data in OGR and GRASS.](https://grass.osgeo.org/newsletter/GRASSNews_vol3.pdf) *[GRASS Newsletter](https://grass.osgeo.org/newsletter/)*, Vol.3, pp. 2-6, June 2005. ISSN 1614-8746.

## <span id="authors">AUTHORS</span>

Markus Metz  
Reprojection support: Anika Bettge, mundialis

## SOURCE CODE

Available at: [r.in.srtm.region source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.in.srtm.region) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.in.srtm.region))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
