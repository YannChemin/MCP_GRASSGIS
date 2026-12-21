<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.stac.item*** - Downloads and imports data from a STAC API server.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [STAC](keywords.html#STAC), [temporal](keywords.html#temporal)

## SYNOPSIS

<div id="name">

**t.stac.item**  

</div>

**t.stac.item --help**  

<div id="synopsis">

**t.stac.item** \[-**miadp**\] **url**=*string* **collection_id**=*string* \[**request_method**=*string*\] \[**settings**=*name*\] \[**max_items**=*integer*\] \[**limit**=*integer*\] \[**ids**=*string*\] \[**bbox**=*float*\[,*float*,...\]\] \[**intersects**=*name*\] \[**datetime**=*string*\] \[**query**=*string*\] \[**filter**=*string*\] \[**asset_keys**=*string*\[,*string*,...\]\] \[**item_roles**=*string*\[,*string*,...\]\] \[**filter_lang**=*string*\] \[**sortby**=*string*\] \[**format**=*string*\] \[**strds_output**=*name*\] \[**items_vector**=*string*\] \[**method**=*string*\] \[**resolution**=*string*\] \[**resolution_value**=*float*\] \[**extent**=*string*\] \[**nprocs**=*integer*\] \[**memory**=*memory in MB*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Collection Search Item Summary

**-i**  
Item metadata

**-a**  
Asset metadata

**-d**  
Dowload and import assets

**-p**  
Pretty print the JSON output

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
STAC API Client URL

**collection_id**=*string* **\[required\]**  
Collection Id.

**request_method**=*string*  
The HTTP method to use when making a request to the service.

Options: *GET, POST*

Default: *POST*

**settings**=*name*  
Full path to settings file (user, password)

'-' for standard input

**max_items**=*integer*  
The maximum number of items to return from the search, even if there are more matching results.

Default: *1000*

**limit**=*integer*  
A recommendation to the service as to the number of items to return per page of results. Defaults to 100.

Default: *100*

**ids**=*string*  
List of one or more Item ids to filter on.

**bbox**=*float\[,*float*,...\]*  
The bounding box of the request in WGS84 (example \[-72.5,40.5,-72,41\]). (default is current region)

**intersects**=*name*  
Name of input vector map

Results filtered to only those intersecting the geometry.

**datetime**=*string*  
Datetime Filter

Either a single datetime or datetime range used to filter results.

**query**=*string*  
List or JSON of query parameters as per the STAC API query extension.

**filter**=*string*  
JSON of query parameters as per the STAC API filter extension

**asset_keys**=*string\[,*string*,...\]*  
Asset Keys

List of one or more asset keys to filter item downloads.

**item_roles**=*string\[,*string*,...\]*  
Item roles

List of one or more item roles to filter by.

**filter_lang**=*string*  
Language variant used in the filter body. If filter is a dictionary or not provided, defaults to cql2-json. If filter is a string, defaults to cql2-text.

Options: *cql2-json, cql2-text*

**sortby**=*string*  
A single field or list of fields to sort the response by

**format**=*string*  
Output format

Options: *json, plain*

Default: *json*

**strds_output**=*name*  
STRDS Output

Spatial Temporal Raster Dataset Registration File

**items_vector**=*string*  
Name of vector containing STAC item boundaries and metadata.

**method**=*string*  
Resampling method to use for reprojection (required if location projection not longlat)

Options: *nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f, lanczos_f*

Default: *nearest*

**nearest**: nearest neighbor

**bilinear**: bilinear interpolation

**bicubic**: bicubic interpolation

**lanczos**: lanczos filter

**bilinear_f**: bilinear interpolation with fallback

**bicubic_f**: bicubic interpolation with fallback

**lanczos_f**: lanczos filter with fallback

**resolution**=*string*  
Resolution of output raster map (default: estimated)

Options: *estimated, value, region*

Default: *estimated*

**estimated**: estimated resolution

**value**: user-specified resolution

**region**: current region resolution

**resolution_value**=*float*  
Resolution of output raster map (use with option resolution=value)

**extent**=*string*  
Output raster map extent

Options: *input, region*

Default: *input*

**input**: extent of input map

**region**: extent of current region

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#get-the-item-metadata-from-a-stac-api." class="toc">Get the item metadata from a STAC API.</a>
  - <a href="#get-the-asset-metadata-from-a-stac-api." class="toc">Get the asset metadata from a STAC API.</a>
  - <a href="#use-datetime-filter" class="toc">Use datetime filter</a>
  - <a href="#use-query-option" class="toc">Use query option</a>
  - <a href="#dpwnload-the-asset-from-a-stac-api." class="toc">Dpwnload the asset from a STAC API.</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>
- <a href="#sponsors" class="toc">Sponsors</a>

</div>

## <span id="description">DESCRIPTION</span>

*t.stac.item* is a tool for exploring and importing SpatioTemporal Asset Catalog item metadata and assets into GRASS. The tool is based on the [PySTAC_Client (0.8)](https://pystac-client.readthedocs.io/en/stable/) library and allows you to search items in a STAC Catalog. The search can be done by specifying the item ID, collection ID, datatime or by using a search query. The full list of search parameters and documentation can be found at [PySTAC_Client ItemSearch](https://pystac-client.readthedocs.io/en/stable/api.html#item-search).

## <span id="notes">NOTES</span>

The *t.stac.item* tool is part of the [t.stac](https://grass.osgeo.org/grass-stable/manuals/t.stac.html) temporal data processing framework. The tool requries that the data provider has implement the STAC API and conforms to *Item Search* specification.

To avoid overwhelming STAC providers, the number of concurrent downloads requested with **nprocs** is capped at 8. Transient HTTP failures during download are retried up to 3 times with a 2 second delay using GDAL's `GDAL_HTTP_MAX_RETRY` and `GDAL_HTTP_RETRY_DELAY` options; values already set in the environment take precedence.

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
    t.stac.item -a url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" item_id="S2B_36QWD_20220301_0_L2A"
```

### <span id="use-datetime-filter">Use datetime filter</span>

``` code
    t.stac.item url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" datetime=2017-06-10/2017-06-11
```

### <span id="use-query-option">Use query option</span>

``` code
    t.stac.item url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" query='{"eo:cloud_cover":{"lt":10}}'
```

To read more about \`query\` option please look at \[pystac_client documentation\](https://pystac-client.readthedocs.io/en/stable/tutorials/cql2-filter.html)

### <span id="dpwnload-the-asset-from-a-stac-api.">Dpwnload the asset from a STAC API.</span>

``` code
    t.stac.item -d url="https://earth-search.aws.element84.com/v1/" collection_id="sentinel-2-l2a" item_id="S2B_36QWD_20220301_0_L2A"
```

## <span id="see-also">SEE ALSO</span>

*[t.stac.collection](https://grass.osgeo.org/grass-stable/manuals/t.stac.collection.html), [t.stac.catalog](https://grass.osgeo.org/grass-stable/manuals/t.stac.catalog.html)*

[GRASS GIS Wiki: temporal data processing](https://grasswiki.osgeo.org/wiki/Temporal_data_processing)

## <span id="authors">AUTHORS</span>

Corey T. White  

## <span id="sponsors">Sponsors</span>

- <a href="https://openplains.com" target="_blank">OpenPlains Inc.</a>
- <a href="https://geospatial.ncsu.edu/geoforall/" target="_blank">NCSU GeoForAll Lab</a>

Center for Geospatial Analytics at North Carolina State University

## SOURCE CODE

Available at: [t.stac.item source code](https://github.com/OSGeo/grass-addons/tree/temporal/t.stac/t.stac.item) ([history](https://github.com/OSGeo/grass-addons/commits/temporal/t.stac/t.stac.item))

Latest change: Friday Aug 28 04:49:00 2026 in commit: 9641d81be273380ba3fcd7a38e1919a4841c56d3

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
