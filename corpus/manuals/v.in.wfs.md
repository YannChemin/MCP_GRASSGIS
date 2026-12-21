<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.in.wfs*** - Imports GetFeature from a WFS server.

## KEYWORDS

[vector](vector.html), [import](topic_import.html), [OGC web services](keywords.html#OGC%20web%20services), [OGC WFS](keywords.html#OGC%20WFS)

## SYNOPSIS

<div id="name">

**v.in.wfs**  

</div>

**v.in.wfs --help**  

<div id="synopsis">

**v.in.wfs** \[-**lr**\] **url**=*string* **output**=*name* \[**name**=*string*\[,*string*,...\]\] \[**layer**=*string*\[,*string*,...\]\] \[**srs**=*string*\] \[**maximum_features**=*integer*\] \[**start_index**=*integer*\] \[**version**=*string*\] \[**username**=*string*\] \[**password**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
Download server capabilities to 'wms_capabilities.xml' in the current directory and exit

**-r**  
Restrict fetch to features which touch the current region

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

**url**=*string* **\[required\]**  
Base URL starting with 'http' and ending in '?'

**output**=*name* **\[required\]**  
Name for output vector map

**name**=*string\[,*string*,...\]*  
Comma separated names of data layers to download

**layer**=*string\[,*string*,...\]*  
Name of data layers to import

**srs**=*string*  
Specify alternate spatial reference system (example: EPSG:4326)

The given code must be supported by the server, consult the capabilities file

**maximum_features**=*integer*  
Maximum number of features to download

(default: unlimited)

**start_index**=*integer*  
Skip earlier feature IDs and start downloading at this one

(default: start with the first feature)

**version**=*string*  
version of WFS, e.g.:1.0.0 or 2.0.0

Default: *1.0.0*

**username**=*string*  
Username or file with username or environment variable name with username

**password**=*string*  
Password or file with password or environment variable name with password

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#wfs-import-without-credentials" class="toc">WFS import without credentials</a>
  - <a href="#wfs-import-with-api-key" class="toc">WFS import with API key</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*v.in.wfs* imports OGC WFS maps (Web Feature Service) from external servers.

## <span id="examples">EXAMPLES</span>

### <span id="wfs-import-without-credentials">WFS import without credentials</span>

Import of Copernicus Sentinel-2 satellite scene footprints:

<div class="code">

    # run in Latitude-Longitude project (EPGS code 4326):
    # download "sentinel:mgrs" layer:
    v.in.wfs url="https://geoserver.mundialis.de/geoserver/sentinel/wfs?" name="sentinel:mgrs" output=sentinel2_mgrs
    # download NRW ALKIS "ave:Flurstueck" attribute:
    # set the AOI beforehand with g.region and limit import to current region with -r flag
    v.in.wfs url="https://www.wfs.nrw.de/geobasis/wfs_nw_alkis_vereinfacht?" -r output=wfs_alkis_vereinfacht srs=25832
    name="ave:Flurstueck" version="2.0.0" layer="Flurstueck"

</div>

### <span id="wfs-import-with-api-key">WFS import with API key</span>

Download 25 ship wrecks from LINZ data service:  
(first create yourself a free API key at <http://data.linz.govt.nz/p/web-services/>)

<div class="code">

    # run in LatLong project:
    URL='http://wfs.data.linz.govt.nz/<PUT YOUR API KEY HERE>/wfs?'

    # download list of available layers to wms_capabilities.xml
    v.in.wfs -l url="$URL"

</div>

From that file we learn that the shipwreck layer is called "`v:x633`" and that EPSG code 4326 (LatLong WGS84) is a supported SRS for this data layer.

<div class="code">

    v.in.wfs url="$URL" output=linz_hydro_25_wrecks name="v:x633" srs="EPSG:4326" max=25

</div>

## <span id="requirements">REQUIREMENTS</span>

The OGR library on the system needs to be compiled with Xerces C++ XML Parser support (for GML).

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.in.wms](r.in.wms.html), [v.import](v.import.html), [v.in.ogr](v.in.ogr.html)*

## <span id="authors">AUTHORS</span>

Markus Neteler, Hamish Bowman

## SOURCE CODE

Available at: [v.in.wfs source code](https://github.com/OSGeo/grass/tree/main/scripts/v.in.wfs) ([history](https://github.com/OSGeo/grass/commits/main/scripts/v.in.wfs))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
