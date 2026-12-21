<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.nasadem*** - Creates a DEM from 1 arcsec NASADEM tiles.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [SRTM](keywords.html#SRTM)

## SYNOPSIS

<div id="name">

**r.in.nasadem**  

</div>

**r.in.nasadem --help**  

<div id="synopsis">

**r.in.nasadem** \[-**z**\] \[**version**=*string*\] \[**layer**=*string*\] **output**=*name* \[**username**=*string*\] \[**password**=*string*\] \[**url**=*string*\] \[**local**=*name*\] \[**region**=*xmin,ymin,xmax,ymax*\] \[**method**=*string*\] \[**resolution**=*float*\] \[**memory**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**version**=*string*  
NASADEM version

Options: *NASADEM_HGT.001*

Default: *NASADEM_HGT.001*

**layer**=*string*  
NASADEM layer to import

Options: *hgt, num, swb*

Default: *hgt*

**hgt**: Void-filled DEM

**num**: Number of scenes

**swb**: Updated SRTM water body data

**output**=*name* **\[required\]**  
Name for output raster map

**username**=*string*  
Username for authentication

**password**=*string*  
Password for authentication

**url**=*string*  
Base URL to fetch NASADEM tiles

Default: *https://e4ftl01.cr.usgs.gov/MEASURES*

**local**=*name*  
Local folder with NASADEM tiles

Use local folder instead of URL to retrieve NASADEM tiles

**region**=*xmin,ymin,xmax,ymax*  
Import subregion only (default is current region)

Format: xmin,ymin,xmax,ymax - usually W,S,E,N

**method**=*string*  
Resampling method to use for reprojection (required if location projection not longlat)

Options: *nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f, lanczos_f*

Default: *bilinear_f*

**nearest**: nearest neighbor

**bilinear**: bilinear interpolation

**bicubic**: bicubic interpolation

**lanczos**: lanczos filter

**bilinear_f**: bilinear interpolation with fallback

**bicubic_f**: bicubic interpolation with fallback

**lanczos_f**: lanczos filter with fallback

**resolution**=*float*  
Resolution of output raster map (required if location projection not longlat)

**memory**=*integer*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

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

*r.in.nasadem* imports all NASADEM tiles covering the current region or region extents given with the **region** option into GRASS and patches the tiles together.

Cited from <https://lpdaac.usgs.gov/news/release-nasadem-data-products/>:

"NASADEM extends the legacy of the Shuttle Radar Topography Mission (SRTM) by improving the digital elevation model (DEM) height accuracy and data coverage as well as providing additional SRTM radar-related data products. The improvements were achieved by reprocessing the original SRTM radar signal data and telemetry data with updated algorithms and auxiliary data not available at the time of the original SRTM processing."

In total, 14,520 NASADEM tiles are available.

*r.in.nasadem* imports data from [NASADEM_HGT.001](https://doi.org/10.5067/MEaSUREs/NASADEM/NASADEM_HGT.001), or from a local copy of these data provided with the **local** option.

There are three different layers available in the [NASADEM_HGT.001](https://doi.org/10.5067/MEaSUREs/NASADEM/NASADEM_HGT.001) product: *hgt*, *num*, and *swb*, each of these layers can be imported with *r.in.nasadem* with the **layer** option. Importantly, for the NASADEM tiles download a user registration is needed at <https://urs.earthdata.nasa.gov/users/new>

In the earthdata user profile, two specific applications must be approved in the "My application" tab:

- "LP DAAC Data Pool" application, and
- "Earthdata Search" application.

## <span id="example">EXAMPLE</span>

Import of NASADEM_HGT.001 covering the current computational region:

<div class="code">

    # run in LatLong location - Sicily East, Italy
    g.region n=39 s=37 w=14 e=16 res=0:00:01 -p

    # use own credentials here
    r.in.nasadem user="my_nasa_user" password="my_nasa_pw" output=nasadem_sicily_1arc memory=2000
    r.univar nasadem_sicily_1arc

</div>

<div align="center" style="margin: 10px">

[<img src="r_in_nasadem_etna.jpg" data-border="0" width="600" alt="r.in.nasadem example" />](r_in_nasadem_etna.jpg)  
*Figure: Eta volcano (Sicily, Italy) shown in NVIZ*

</div>

## <span id="see-also">SEE ALSO</span>

*[r.in.srtm](https://grass.osgeo.org/grass-stable/manuals/r.in.srtm.html), [r.in.srtm.region](r.in.srtm.region.html)*

The [Shuttle Radar Topography Mission](http://www2.jpl.nasa.gov/srtm/) homepage at NASA's JPL (see also [MEaSUREs Data Product Table - SRTM](https://lpdaac.usgs.gov/product_search/?collections=MEaSUREs+SRTM&status=Operational&view=list)).

The [NASADEM_HGT.001](https://doi.org/10.5067/MEaSUREs/NASADEM/NASADEM_HGT.001) product page.

## <span id="references">REFERENCES</span>

M. Neteler, 2005. [SRTM and VMAP0 data in OGR and GRASS.](https://grass.osgeo.org/newsletter/GRASSNews_vol3.pdf) *[GRASS Newsletter](https://grass.osgeo.org/newsletter/)*, Vol.3, pp. 2-6, June 2005. ISSN 1614-8746.

## <span id="authors">AUTHORS</span>

Markus Metz  
Reprojection support: Anika Bettge, mundialis

## SOURCE CODE

Available at: [r.in.nasadem source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.in.nasadem) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.in.nasadem))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
