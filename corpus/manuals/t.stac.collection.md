<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.stac.collection*** - Get STAC API collection metadata

## KEYWORDS

[temporal](temporal.html), [STAC](topic_STAC.html), [collection](keywords.html#collection), [metadata](keywords.html#metadata)

## SYNOPSIS

<div id="name">

**t.stac.collection**  

</div>

**t.stac.collection --help**  

<div id="synopsis">

**t.stac.collection** \[-**bp**\] **url**=*string* **collection_id**=*string* \[**request_method**=*string*\] \[**settings**=*name*\] \[**format**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**collection_id**=*string* **\[required\]**  
Collection ID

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
- <a href="#notes" class="toc">NOTES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#get-the-item-metadata-from-a-stac-api." class="toc">Get the item metadata from a STAC API.</a>
  - <a href="#get-the-asset-metadata-from-a-stac-api." class="toc">Get the asset metadata from a STAC API.</a>
  - <a href="#dpwnload-the-asset-from-a-stac-api." class="toc">Dpwnload the asset from a STAC API.</a>
  - <a href="#stac-catalog-plain-text-metadata" class="toc">STAC Catalog plain text metadata</a>
  - <a href="#basic-stac-catalog-metadata" class="toc">Basic STAC catalog metadata</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>
- <a href="#sponsors" class="toc">Sponsors</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.stac.collection* is a tool for exploring SpatioTemporal Asset Catalog (STAC) collection metadata. The tool is based on the [PySTAC_Client (0.8)](https://pystac-client.readthedocs.io/en/stable/) library and allows you to search items in a STAC Catalog. The search can be done by specifying the item ID, collection ID, datatime or by using a search query. The full list of search parameters and documentation can be found at [PySTAC_Client ItemSearch](https://pystac-client.readthedocs.io/en/stable/api.html#item-search).

## <span id="notes">NOTES</span>

The *t.stac.item* tool is part of the [t.stac](https://grass.osgeo.org/grass-stable/manuals/t.stac.html) temporal data processing framework. The tool requries that the data provider has implement the STAC API and conforms to *Item Search* specification.

## <span id="requirements">REQUIREMENTS</span>

- [PySTAC (1.10.x)](https://pystac.readthedocs.io/en/stable/installation.html)
- [PySTAC_Client (0.8)](https://pystac-client.readthedocs.io/en/stable/)
- tqdm (4.66.x)
- numpy (1.26.x)

## <span id="examples">EXAMPLES</span>

### <span id="get-the-item-metadata-from-a-stac-api.">Get the item metadata from a STAC API.</span>

``` code
    t.stac.catalog url="https://earth-search.aws.element84.com/v1/"
    t.stac.collection url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a"
    t.stac.item -i url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" item_id="S2B_36QWD_20220301_0_L2A"
```

### <span id="get-the-asset-metadata-from-a-stac-api.">Get the asset metadata from a STAC API.</span>

``` code
    t.stac.catalog url="https://earth-search.aws.element84.com/v1/"
    t.stac.collection url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a"
    t.stac.item -a url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" item_id="S2B_36QWD_20220301_0_L2A"
```

### <span id="dpwnload-the-asset-from-a-stac-api.">Dpwnload the asset from a STAC API.</span>

``` code
    t.stac.catalog url="https://earth-search.aws.element84.com/v1/"
    t.stac.collection url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a"
    t.stac.item -d url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" item_id="S2B_36QWD_20220301_0_L2A"
```

GRASS Jupyter Notebooks can be used to visualize the catalog metadata.

``` code
    from grass import gs
    catalog = gs.parse_command('t.stac.catalog', url="https://earth-search.aws.element84.com/v1/")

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

    t.stac.catalog url=https://earth-search.aws.element84.com/v1/ format=plain

    # Output
        Client Id: earth-search-aws
        Client Title: Earth Search by Element 84
        Client Description: A STAC API of public datasets on AWS
        Client STAC Extensions: []
        Client Extra Fields: {'type': 'Catalog', 'conformsTo': ['https://api.stacspec.org/v1.0.0/core', 'https://api.stacspec.org/v1.0.0/collections', 'https://api.stacspec.org/v1.0.0/ogcapi-features', 'https://api.stacspec.org/v1.0.0/item-search', 'https://api.stacspec.org/v1.0.0/ogcapi-features#fields', 'https://api.stacspec.org/v1.0.0/ogcapi-features#sort', 'https://api.stacspec.org/v1.0.0/ogcapi-features#query', 'https://api.stacspec.org/v1.0.0/item-search#fields', 'https://api.stacspec.org/v1.0.0/item-search#sort', 'https://api.stacspec.org/v1.0.0/item-search#query', 'https://api.stacspec.org/v0.3.0/aggregation', 'http://www.opengis.net/spec/ogcapi-features-1/1.0/conf/core', 'http://www.opengis.net/spec/ogcapi-features-1/1.0/conf/oas30', 'http://www.opengis.net/spec/ogcapi-features-1/1.0/conf/geojson']}
        Client catalog_type: ABSOLUTE_PUBLISHED
        ---------------------------------------------------------------------------
        Collections: 9
        sentinel-2-pre-c1-l2a: Sentinel-2 Pre-Collection 1 Level-2A
        Sentinel-2 Pre-Collection 1 Level-2A (baseline < 05.00), with data and metadata matching collection sentinel-2-c1-l2a
        Extent: {'spatial': {'bbox': [[-180, -90, 180, 90]]}, 'temporal': {'interval': [['2015-06-27T10:25:31.456000Z', None]]}}
        License: proprietary
        ---------------------------------------------------------------------------
        cop-dem-glo-30: Copernicus DEM GLO-30
        The Copernicus DEM is a Digital Surface Model (DSM) which represents the surface of the Earth including buildings, infrastructure and vegetation. GLO-30 Public provides limited worldwide coverage at 30 meters because a small subset of tiles covering specific countries are not yet released to the public by the Copernicus Programme.
        Extent: {'spatial': {'bbox': [[-180, -90, 180, 90]]}, 'temporal': {'interval': [['2021-04-22T00:00:00Z', '2021-04-22T00:00:00Z']]}}
        License: proprietary
        ---------------------------------------------------------------------------
        naip: NAIP: National Agriculture Imagery Program
        The [National Agriculture Imagery Program](https://www.fsa.usda.gov/programs-and-services/aerial-photography/imagery-programs/naip-imagery/) (NAIP) provides U.S.-wide, high-resolution aerial imagery, with four spectral bands (R, G, B, IR).  NAIP is administered by the [Aerial Field Photography Office](https://www.fsa.usda.gov/programs-and-services/aerial-photography/) (AFPO) within the [US Department of Agriculture](https://www.usda.gov/) (USDA).  Data are captured at least once every three years for each state.  This dataset represents NAIP data from 2010-present, in [cloud-optimized GeoTIFF](https://www.cogeo.org/) format.
        Extent: {'spatial': {'bbox': [[-160, 17, -67, 50]]}, 'temporal': {'interval': [['2010-01-01T00:00:00Z', '2022-12-31T00:00:00Z']]}}
        License: proprietary
        ---------------------------------------------------------------------------
        cop-dem-glo-90: Copernicus DEM GLO-90
        The Copernicus DEM is a Digital Surface Model (DSM) which represents the surface of the Earth including buildings, infrastructure and vegetation. GLO-90 provides worldwide coverage at 90 meters.
        Extent: {'spatial': {'bbox': [[-180, -90, 180, 90]]}, 'temporal': {'interval': [['2021-04-22T00:00:00Z', '2021-04-22T00:00:00Z']]}}
        License: proprietary
        ---------------------------------------------------------------------------
        landsat-c2-l2: Landsat Collection 2 Level-2
        Atmospherically corrected global Landsat Collection 2 Level-2 data from the Thematic Mapper (TM) onboard Landsat 4 and 5, the Enhanced Thematic Mapper Plus (ETM+) onboard Landsat 7, and the Operational Land Imager (OLI) and Thermal Infrared Sensor (TIRS) onboard Landsat 8 and 9.
        Extent: {'spatial': {'bbox': [[-180, -90, 180, 90]]}, 'temporal': {'interval': [['1982-08-22T00:00:00Z', None]]}}
        License: proprietary
        ---------------------------------------------------------------------------
        sentinel-2-l2a: Sentinel-2 Level-2A
        Global Sentinel-2 data from the Multispectral Instrument (MSI) onboard Sentinel-2
        Extent: {'spatial': {'bbox': [[-180, -90, 180, 90]]}, 'temporal': {'interval': [['2015-06-27T10:25:31.456000Z', None]]}}
        License: proprietary
        ---------------------------------------------------------------------------
        sentinel-2-l1c: Sentinel-2 Level-1C
        Global Sentinel-2 data from the Multispectral Instrument (MSI) onboard Sentinel-2
        Extent: {'spatial': {'bbox': [[-180, -90, 180, 90]]}, 'temporal': {'interval': [['2015-06-27T10:25:31.456000Z', None]]}}
        License: proprietary
        ---------------------------------------------------------------------------
        sentinel-2-c1-l2a: Sentinel-2 Collection 1 Level-2A
        Sentinel-2 Collection 1 Level-2A, data from the Multispectral Instrument (MSI) onboard Sentinel-2
        Extent: {'spatial': {'bbox': [[-180, -90, 180, 90]]}, 'temporal': {'interval': [['2015-06-27T10:25:31.456000Z', None]]}}
        License: proprietary
        ---------------------------------------------------------------------------
        sentinel-1-grd: Sentinel-1 Level-1C Ground Range Detected (GRD)
        Sentinel-1 is a pair of Synthetic Aperture Radar (SAR) imaging satellites launched in 2014 and 2016 by the European Space Agency (ESA). Their 6 day revisit cycle and ability to observe through clouds makes this dataset perfect for sea and land monitoring, emergency response due to environmental disasters, and economic applications. This dataset represents the global Sentinel-1 GRD archive, from beginning to the present, converted to cloud-optimized GeoTIFF format.
        Extent: {'spatial': {'bbox': [[-180, -90, 180, 90]]}, 'temporal': {'interval': [['2014-10-10T00:28:21Z', None]]}}
        License: proprietary
        ---------------------------------------------------------------------------

### <span id="basic-stac-catalog-metadata">Basic STAC catalog metadata</span>

        t.stac.catalog url=https://earth-search.aws.element84.com/v1/ format=plain -b

        # Output
        Client Id: earth-search-aws
        Client Title: Earth Search by Element 84
        Client Description: A STAC API of public datasets on AWS
        Client STAC Extensions: []
        Client Extra Fields: {'type': 'Catalog', 'conformsTo': ['https://api.stacspec.org/v1.0.0/core', 'https://api.stacspec.org/v1.0.0/collections', 'https://api.stacspec.org/v1.0.0/ogcapi-features', 'https://api.stacspec.org/v1.0.0/item-search', 'https://api.stacspec.org/v1.0.0/ogcapi-features#fields', 'https://api.stacspec.org/v1.0.0/ogcapi-features#sort', 'https://api.stacspec.org/v1.0.0/ogcapi-features#query', 'https://api.stacspec.org/v1.0.0/item-search#fields', 'https://api.stacspec.org/v1.0.0/item-search#sort', 'https://api.stacspec.org/v1.0.0/item-search#query', 'https://api.stacspec.org/v0.3.0/aggregation', 'http://www.opengis.net/spec/ogcapi-features-1/1.0/conf/core', 'http://www.opengis.net/spec/ogcapi-features-1/1.0/conf/oas30', 'http://www.opengis.net/spec/ogcapi-features-1/1.0/conf/geojson']}
        Client catalog_type: ABSOLUTE_PUBLISHED
        ---------------------------------------------------------------------------

## <span id="see-also">SEE ALSO</span>

*[t.stac.catalog](https://grass.osgeo.org/grass-stable/manuals/addons/t.stac.catalog.html), [t.stac.item](https://grass.osgeo.org/grass-stable/manuals/addons/t.stac.item.html)*

## <span id="authors">AUTHORS</span>

Corey T. White  

## <span id="sponsors">Sponsors</span>

- <a href="https://openplains.com" target="_blank">OpenPlains Inc.</a>
- <a href="https://geospatial.ncsu.edu/geoforall/" target="_blank">NCSU GeoForAll Lab</a>

Center for Geospatial Analytics at North Carolina State University

## SOURCE CODE

Available at: [t.stac.collection source code](https://github.com/OSGeo/grass-addons/tree/temporal/t.stac/t.stac.collection) ([history](https://github.com/OSGeo/grass-addons/commits/temporal/t.stac/t.stac.collection))

Latest change: Friday Aug 28 04:49:00 2026 in commit: 9641d81be273380ba3fcd7a38e1919a4841c56d3

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
