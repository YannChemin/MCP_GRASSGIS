<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.stac.catalog*** - Get STAC API Catalog metadata

## KEYWORDS

[temporal](temporal.html), [STAC](topic_STAC.html), [catalog](keywords.html#catalog), [metadata](keywords.html#metadata)

## SYNOPSIS

<div id="name">

**t.stac.catalog**  

</div>

**t.stac.catalog --help**  

<div id="synopsis">

**t.stac.catalog** \[-**bp**\] **url**=*string* \[**request_method**=*string*\] \[**settings**=*name*\] \[**format**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Return basic information only

**-p**  
Pretty print the JSON output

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
STAC API Client URL (examples at https://stacspec.org/en/about/datasets/)

**request_method**=*string*  
The HTTP method to use when making a request to the service.

Options: *GET, POST*

Default: *POST*

**settings**=*name*  
Full path to settings file (user, password)

'-' for standard input

**format**=*string*  
Output format

Options: *json, plain*

Default: *json*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#stac-catalog-json-metadata" class="toc">STAC Catalog JSON metadata</a>
  - <a href="#stac-catalog-plain-text-metadata" class="toc">STAC Catalog plain text metadata</a>
  - <a href="#basic-stac-catalog-metadata" class="toc">Basic STAC catalog metadata</a>
- <a href="#authentication" class="toc">AUTHENTICATION</a>
  - <a href="#basic-authentication" class="toc">Basic Authentication</a>
  - <a href="#aws" class="toc">AWS</a>
  - <a href="#google-cloud-storage" class="toc">Google Cloud Storage</a>
  - <a href="#microsoft-azure" class="toc">Microsoft Azure</a>
  - <a href="#http" class="toc">HTTP</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>
- <a href="#sponsors" class="toc">Sponsors</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.stac.catalog* is a tool for exploring SpatioTemporal Asset Catalogs metadata from a STAC API. A list of STAC API and Catalogs can be found at <a href="https://stacindex.org/catalogs" target="_blank">https://stacindex.org/catalogs</a>. The tool is based on the PySTAC library and provides a set of modules for working with STAC APIs.

## <span id="requirements">REQUIREMENTS</span>

- [PySTAC_Client (0.8.3)](https://pystac-client.readthedocs.io/en/stable/)

## <span id="examples">EXAMPLES</span>

Get the catalog metadata from a STAC API.

### <span id="stac-catalog-json-metadata">STAC Catalog JSON metadata</span>

``` code
    t.stac.catalog url="https://earth-search.aws.element84.com/v1/"
```

GRASS Jupyter Notebooks can be used to visualize the catalog metadata.

``` code
from grass import gs
catalog = gs.parse_command("t.stac.catalog", url="https://earth-search.aws.element84.com/v1/", flags="p")
print(catalog)

    # Output
    {'conformsTo': ['https://api.stacspec.org/v1.0.0/core',
                'https://api.stacspec.org/v1.0.0/collections',
                'https://api.stacspec.org/v1.0.0/ogcapi-features',
                'https://api.stacspec.org/v1.0.0/item-search',
                'https://api.stacspec.org/v1.0.0/ogcapi-features#fields',
                'https://api.stacspec.org/v1.0.0/ogcapi-features#sort',
                'https://api.stacspec.org/v1.0.0/ogcapi-features#query',
                'https://api.stacspec.org/v1.0.0/item-search#fields',
                'https://api.stacspec.org/v1.0.0/item-search#sort',
                'https://api.stacspec.org/v1.0.0/item-search#query',
                'https://api.stacspec.org/v0.3.0/aggregation',
                'http://www.opengis.net/spec/ogcapi-features-1/1.0/conf/core',
                'http://www.opengis.net/spec/ogcapi-features-1/1.0/conf/oas30',
                'http://www.opengis.net/spec/ogcapi-features-1/1.0/conf/geojson'],
 'description': 'A STAC API of public datasets on AWS',
 'id': 'earth-search-aws',
 'stac_version': '1.0.0',
 'title': 'Earth Search by Element 84',
 'type': 'Catalog'}
```

### <span id="stac-catalog-plain-text-metadata">STAC Catalog plain text metadata</span>

    t.stac.catalog url=https://earth-search.aws.element84.com/v1/ format=plain -b

    ---------------------------------------------------------------------------
    Catalog: Earth Search by Element 84
    ---------------------------------------------------------------------------
    Client Id: earth-search-aws
    Client Description: A STAC API of public datasets on AWS
    Client STAC Extensions: []
    Client catalog_type: ABSOLUTE_PUBLISHED
    ---------------------------------------------------------------------------
    Collections: 9
    ---------------------------------------------------------------------------
    Collection Id | Collection Title
    ---------------------------------------------------------------------------
    sentinel-2-pre-c1-l2a: Sentinel-2 Pre-Collection 1 Level-2A
    cop-dem-glo-30: Copernicus DEM GLO-30
    naip: NAIP: National Agriculture Imagery Program
    cop-dem-glo-90: Copernicus DEM GLO-90
    landsat-c2-l2: Landsat Collection 2 Level-2
    sentinel-2-l2a: Sentinel-2 Level-2A
    sentinel-2-l1c: Sentinel-2 Level-1C
    sentinel-2-c1-l2a: Sentinel-2 Collection 1 Level-2A
    sentinel-1-grd: Sentinel-1 Level-1C Ground Range Detected (GRD)
    ---------------------------------------------------------------------------

### <span id="basic-stac-catalog-metadata">Basic STAC catalog metadata</span>

    t.stac.catalog url=https://earth-search.aws.element84.com/v1/ format=plain

    ---------------------------------------------------------------------------
    Catalog: Earth Search by Element 84
    ---------------------------------------------------------------------------
    Client Id: earth-search-aws
    Client Description: A STAC API of public datasets on AWS
    Client STAC Extensions: []
    Client catalog_type: ABSOLUTE_PUBLISHED
    ---------------------------------------------------------------------------
    Collections: 9
    ---------------------------------------------------------------------------
    Collection: Sentinel-2 Pre-Collection 1 Level-2A
    ---------------------------------------------------------------------------
    Collection Id: sentinel-2-pre-c1-l2a
    Sentinel-2 Pre-Collection 1 Level-2A (baseline < 05.00), with data and metadata matching collection sentinel-2-c1-l2a
    Extent: {'spatial': {'bbox': [[-180, -90, 180, 90]]}, 'temporal': {'interval': [['2015-06-27T10:25:31.456000Z', None]]}}
    License: proprietary
    ---------------------------------------------------------------------------
    ---------------------------------------------------------------------------
    Collection: Copernicus DEM GLO-30
    ---------------------------------------------------------------------------
    Collection Id: cop-dem-glo-30
    The Copernicus DEM is a Digital Surface Model (DSM) which represents the surface of the Earth including buildings, infrastructure and vegetation. GLO-30 Public provides limited worldwide coverage at 30 meters because a small subset of tiles covering specific countries are not yet released to the public by the Copernicus Programme.
    Extent: {'spatial': {'bbox': [[-180, -90, 180, 90]]}, 'temporal': {'interval': [['2021-04-22T00:00:00Z', '2021-04-22T00:00:00Z']]}}
    License: proprietary
    ---------------------------------------------------------------------------
    ...
    Extent: {'spatial': {'bbox': [[-180, -90, 180, 90]]}, 'temporal': {'interval': [['2014-10-10T00:28:21Z', None]]}}
    License: proprietary
    ---------------------------------------------------------------------------

## <span id="authentication">AUTHENTICATION</span>

The *t.stac.catalog* tool supports authentication with the STAC API using the *GDAL's* virtual fie system */vsi/*.

### <span id="basic-authentication">Basic Authentication</span>

        t.stac.catalog url="https://earth-search.aws.element84.com/v1/" settings="user:password"

### <span id="aws">AWS</span>

<a href="https://gdal.org/user/virtual_file_systems.html#vsis3-aws-s3-files" target="_blank">AWS S3</a>

### <span id="google-cloud-storage">Google Cloud Storage</span>

<a href="https://gdal.org/user/virtual_file_systems.html#vsigs-google-cloud-storage-files" target="_blank">Google Cloud Storage</a>

### <span id="microsoft-azure">Microsoft Azure</span>

<a href="https://gdal.org/user/virtual_file_systems.html#vsiaz-microsoft-azure-blob-files" target="_blank">Microsoft Azure</a>

### <span id="http">HTTP</span>

<a href="https://gdal.org/user/virtual_file_systems.html#vsicurl-http-https-ftp-files-random-access" target="_blank">HTTP</a>

## <span id="see-also">SEE ALSO</span>

*[t.stac.collection](https://grass.osgeo.org/grass-stable/manuals/addons/t.stac.collection.html), [t.stac.item](https://grass.osgeo.org/grass-stable/manuals/addons/t.stac.item)*

[GRASS GIS Wiki: temporal data processing](https://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## <span id="authors">AUTHORS</span>

Corey T. White  

## <span id="sponsors">Sponsors</span>

- <a href="https://openplains.com" target="_blank">OpenPlains Inc.</a>
- <a href="https://geospatial.ncsu.edu/geoforall/" target="_blank">NCSU GeoForAll Lab</a>

Center for Geospatial Analytics at North Carolina State University

## SOURCE CODE

Available at: [t.stac.catalog source code](https://github.com/OSGeo/grass-addons/tree/temporal/t.stac/t.stac.catalog) ([history](https://github.com/OSGeo/grass-addons/commits/temporal/t.stac/t.stac.catalog))

Latest change: Friday Aug 28 04:49:00 2026 in commit: 9641d81be273380ba3fcd7a38e1919a4841c56d3

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
