<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.sen2gri*** - Downloads and imports Sentinel-2 GRI L1C tiles from the Copernicus Data Space Ecosystem STAC catalogue; matching tiles are found automatically from the current computational region.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [imagery](keywords.html#imagery), [Sentinel-2](keywords.html#Sentinel-2), [GRI](keywords.html#GRI), [STAC](keywords.html#STAC), [Copernicus](keywords.html#Copernicus), [CDSE](keywords.html#CDSE)

## SYNOPSIS

<div id="name">

**r.in.sen2gri**  

</div>

**r.in.sen2gri --help**  

<div id="synopsis">

**r.in.sen2gri** \[-**lmo**\] **output**=*name* \[**stac**=*string*\] \[**collection**=*string*\] \[**start**=*YYYY-MM-DD*\] \[**end**=*YYYY-MM-DD*\] \[**tile**=*MGRS code*\[,*MGRS code*,...\]\] \[**limit**=*integer*\] \[**asset**=*string*\] \[**resample**=*string*\] \[**cache**=*string*\] \[**endpoint**=*string*\] \[**region_name**=*string*\] \[**access_key**=*string*\] \[**secret_key**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List matching catalogue items and exit (no download, no S3 credentials needed)

**-m**  
Patch all imported tiles into one raster named output

**-o**  
Overwrite existing raster maps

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
Prefix for imported raster maps; with -m the mosaic is named exactly this

**stac**=*string*  
STAC API root URL

Default: *https://stac.dataspace.copernicus.eu/v1*

**collection**=*string*  
STAC collection ID

Default: *sentinel-2-gri-l1c*

**start**=*YYYY-MM-DD*  
Start date for the STAC datetime filter

**end**=*YYYY-MM-DD*  
End date for the STAC datetime filter

**tile**=*MGRS code\[,*MGRS code*,...\]*  
Restrict results to one or more MGRS tiles, e.g. 40RDP

**limit**=*integer*  
Maximum number of items to import; 0 means no limit

Default: *10*

**asset**=*string*  
Raster asset key to download (the GRI L1C data asset is B04, red at 10 m)

Default: *B04*

**resample**=*string*  
Resampling method used by r.import

Options: *nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f, lanczos_f*

Default: *bilinear*

**cache**=*string*  
Directory for downloaded JP2 files (default: \$HOME/.cache/r.in.sen2gri)

**endpoint**=*string*  
CDSE S3 endpoint URL

Default: *https://eodata.dataspace.copernicus.eu*

**region_name**=*string*  
S3 signing region (CDSE documentation uses "default")

Default: *default*

**access_key**=*string*  
CDSE S3 access key (or set CDSE_S3_ACCESS_KEY / AWS_ACCESS_KEY_ID)

**secret_key**=*string*  
CDSE S3 secret key (or set CDSE_S3_SECRET_KEY / AWS_SECRET_ACCESS_KEY)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#output" class="toc">OUTPUT</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#a-tile-match-is-not-a-coverage-guarantee" class="toc">A tile match is not a coverage guarantee</a>
  - <a href="#credentials" class="toc">Credentials</a>
  - <a href="#cache" class="toc">Cache</a>
  - <a href="#download-method" class="toc">Download method</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.sen2gri* finds and imports Sentinel-2 Level-1C Global Reference Image (GRI) tiles from the Copernicus Data Space Ecosystem (CDSE) into the current GRASS GIS mapset. The search uses the CDSE STAC API collection [sentinel-2-gri-l1c](https://browser.stac.dataspace.copernicus.eu/collections/sentinel-2-gri-l1c?.language=en). The collection contains a 10 m B04 (red) asset for each MGRS tile, plus metadata assets.

The current computational region is converted to a WGS84 bounding box with *g.region -gb*, and that bbox is sent to the STAC `/search` endpoint. No **tile** option is needed: the MGRS tiles covering the region are selected automatically. Results may be narrowed by date (**start**, **end**) and MGRS tile (**tile**), and are sorted newest first before the **limit** is applied. Matching items are downloaded once into a cache and imported with *r.import* using `extent=region`. Because the GRI B04 pixel size is fixed at 10 m, the module sets the computational region resolution to the equivalent 10 m pixel size in the project's map units before import. For projected CRSs the conversion uses the CRS unit factor from *g.proj -g* (for example, 10 m becomes about 32.8084 US survey feet). For geographic CRSs the conversion uses the local degree-to-metre scale from *g.region -gm*. The extent is aligned with *g.region -a* so that whole pixels are retained; it may shift by up to one pixel. The **-l** listing flag does not modify the region.

## <span id="output">OUTPUT</span>

Each imported raster is named `{output}_{MGRS}_{YYYYMMDD}`, e.g. `gri_40RDP_20160827`. If the **-m** flag is given, all imported maps are additionally patched into a single raster named exactly `output`. A grey colour table is applied to each imported band.

## <span id="notes">NOTES</span>

### <span id="a-tile-match-is-not-a-coverage-guarantee">A tile match is not a coverage guarantee</span>

The STAC search matches items by MGRS tile, and a tile is matched whenever the granule's footprint touches it at all. A granule from a different relative orbit can clip the requested tile well away from the computational region, so the import — which is clipped to that region — receives only the granule's nodata fill. The result is an all-zero or all-NULL map produced by a download that was complete and a file that was perfectly valid, with nothing in the item metadata to say so.

The module detects this after each import, by reading the new map's range, and emits a warning naming the item's relative orbit and the size of its asset. A granule that covers a tile fully carries an asset of roughly 100 MB at 10 m; one that merely clips the tile may be only a few MB, which is the cheapest sign of the case.

This is a different fault from a truncated transfer, which is already detected against the asset's declared size at download time and resumed.

### <span id="credentials">Credentials</span>

The STAC catalogue itself is public, but its raster asset hrefs are `s3://` paths on the CDSE object storage and require an EODATA S3 key. Generate keys at [the CDSE S3 keys manager](https://eodata-s3keysmanager.dataspace.copernicus.eu/) and provide them either as module options (**access_key**, **secret_key**) or, preferably, as environment variables:

<div class="code">

    export CDSE_S3_ACCESS_KEY="<access key>"
    export CDSE_S3_SECRET_KEY="<secret key>"

</div>

`AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` are also accepted. The **-l** flag lists matching catalogue items without touching S3 or requiring credentials.

### <span id="cache">Cache</span>

Downloaded JP2 files are stored under **cache**, by default `$HOME/.cache/r.in.sen2gri`. If a cached file has the size advertised by STAC, it is reused, so interrupted or repeated runs do not download the same tile twice. A transfer that stops early is resumed with signed HTTP `Range` requests, up to five attempts per asset; the temporary `.part` file is removed after success or final failure.

### <span id="download-method">Download method</span>

Downloads use AWS Signature Version 4 over HTTPS directly against the CDSE S3 endpoint; no `boto3` installation is needed. The default signing region is `default`, as used in the CDSE documentation. The **endpoint** and **region_name** options allow another CDSE endpoint (for example the AMS endpoint) or a different signing region.

## <span id="examples">EXAMPLES</span>

List the GRI tiles covering the current region, newest first:

<div class="code">

    r.in.sen2gri output=gri -l

</div>

Download and import the ten newest matching tiles:

<div class="code">

    r.in.sen2gri output=gri limit=10

</div>

Import one MGRS tile and patch all results into `gri_mosaic`:

<div class="code">

    g.region vector=sharjah res=10
    r.in.sen2gri output=gri_mosaic tile=40RDP -m -o

</div>

## <span id="see-also">SEE ALSO</span>

*[g.region](g.region.html), [r.import](r.import.html), [r.patch](r.patch.html), [r.in.sentinel](r.in.sentinel.html)*

## <span id="author">AUTHOR</span>

GRASS GIS addon generated for CDSE Sentinel-2 GRI access.

## SOURCE CODE

Available at: [r.in.sen2gri source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.in.sen2gri) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.in.sen2gri))

Latest change: Sunday Nov 29 17:42:48 2026 in commit: 651f718dab0cfd25cc0786d4ec5b0dac18be16d1

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
