# r.in.sen2gri

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.in.sen2gri`
> **Language**: make, python. Entry point: `r.in.sen2gri.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports Sentinel-2 GRI L1C tiles from the Copernicus Data Space Ecosystem STAC catalogue; matching tiles are found automatically from the current computational region.

## Interface (from parser directives / C definitions)

Flags:

- `-l` List matching catalogue items and exit (no download, no S3 credentials needed)
- `-m` Patch all imported tiles into one raster named output
- `-o` Overwrite existing raster maps

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes | no |  | Prefix for imported raster maps; with -m the mosaic is named exactly this |
| stac | string | no | no | https://stac.dataspace.copernicus.eu/v1 | STAC API root URL |
| collection | string | no | no | sentinel-2-gri-l1c | STAC collection ID |
| YYYY-MM-DD | string | no | no |  | Start date for the STAC datetime filter |
| YYYY-MM-DD | string | no | no |  | End date for the STAC datetime filter |
| MGRS code | string | no | yes |  | Restrict results to one or more MGRS tiles, e.g. 40RDP |
| limit | integer | no | no | 10 | Maximum number of items to import; 0 means no limit |
| asset | string | no | no | B04 | Raster asset key to download (the GRI L1C data asset is B04, red at 10 m) |
| resample | string | no | no | bilinear | Resampling method used by r.import |
| cache | string | no | no |  | Directory for downloaded JP2 files (default: $HOME/.cache/r.in.sen2gri) |
| endpoint | string | no | no | https://eodata.dataspace.copernicus.eu | CDSE S3 endpoint URL |
| region_name | string | no | no | default | S3 signing region (CDSE documentation uses "default") |
| access_key | string | no | no |  | CDSE S3 access key (or set CDSE_S3_ACCESS_KEY / AWS_ACCESS_KEY_ID) |
| secret_key | string | no | no |  | CDSE S3 secret key (or set CDSE_S3_SECRET_KEY / AWS_SECRET_ACCESS_KEY) |

## Source map

- `r.in.sen2gri.py`: `http_get_json@188`, `parse_iso_datetime@208`, `region_bbox@224`, `datetime_filter@241`, `stac_search@268`, `mgrs_code@299`, `item_datetime@308`, `date_stamp@317`, `bbox_intersects@322`, `select_items@329`, `sanitize_name@358`, `item_map_name@363`, `sign_s3_request@379`, `download_file@450`, `resolve_credentials@468`, `set_region_pixel_size@485`, `download_asset@555`, `relative_orbit@644`, `warn_if_no_data_in_region@653`, `asset_key_of@715`, `raster_exists@723`, `main@727`

## Documentation found in the project

<!-- source: r.in.sen2gri.html -->

## DESCRIPTION

*r.in.sen2gri* finds and imports Sentinel-2 Level-1C Global Reference Image (GRI) tiles from the Copernicus Data Space Ecosystem (CDSE) into the current GRASS GIS mapset. The search uses the CDSE STAC API collection [sentinel-2-gri-l1c](https://browser.stac.dataspace.copernicus.eu/collections/sentinel-2-gri-l1c?.language=en). The collection contains a 10 m B04 (red) asset for each MGRS tile, plus metadata assets.

The current computational region is converted to a WGS84 bounding box with *g.region -gb*, and that bbox is sent to the STAC `/search` endpoint. No **tile** option is needed: the MGRS tiles covering the region are selected automatically. Results may be narrowed by date (**start**, **end**) and MGRS tile (**tile**), and are sorted newest first before the **limit** is applied. Matching items are downloaded once into a cache and imported with *r.import* using `extent=region`. Because the GRI B04 pixel size is fixed at 10 m, the module sets the computational region resolution to the equivalent 10 m pixel size in the project's map units before import. For projected CRSs the conversion uses the CRS unit factor from *g.proj -g* (for example, 10 m becomes about 32.8084 US survey feet). For geographic CRSs the conversion uses the local degree-to-metre scale from *g.region -gm*. The extent is aligned with *g.region -a* so that whole pixels are retained; it may shift by up to one pixel. The **-l** listing flag does not modify the region.

## OUTPUT

Each imported raster is named `{output}_{MGRS}_{YYYYMMDD}`, e.g. `gri_40RDP_20160827`. If the **-m** flag is given, all imported maps are additionally patched into a single raster named exactly `output`. A grey colour table is applied to each imported band.

## NOTES

### A tile match is not a coverage guarantee

The STAC search matches items by MGRS tile, and a tile is matched whenever the granule's footprint touches it at all. A granule from a different relative orbit can clip the requested tile well away from the computational region, so the import — which is clipped to that region — receives only the granule's nodata fill. The result is an all-zero or all-NULL map produced by a download that was complete and a file that was perfectly valid, with nothing in the item metadata to say so.

The module detects this after each import, by reading the new map's range, and emits a warning naming the item's relative orbit and the size of its asset. A granule that covers a tile fully carries an asset of roughly 100 MB at 10 m; one that merely clips the tile may be only a few MB, which is the cheapest sign of the case.

This is a different fault from a truncated transfer, which is already detected against the asset's declared size at download time and resumed.

### Credentials

The STAC catalogue itself is public, but its raster asset hrefs are `s3://` paths on the CDSE object storage and require an EODATA S3 key. Generate keys at [the CDSE S3 keys manager](https://eodata-s3keysmanager.dataspace.copernicus.eu/) and provide them either as module options (**access_key**, **secret_key**) or, preferably, as environment variables:

<div class="code">

    export CDSE_S3_ACCESS_KEY="<access key>"
    export CDSE_S3_SECRET_KEY="<secret key>"

</div>

`AWS_ACCESS_KEY_ID` and `AWS_SECRET_ACCESS_KEY` are also accepted. The **-l** flag lists matching catalogue items without touching S3 or requiring credentials.

### Cache

Downloaded JP2 files are stored under **cache**, by default `$HOME/.cache/r.in.sen2gri`. If a cached file has the size advertised by STAC, it is reused, so interrupted or repeated runs do not download the same tile twice. A transfer that stops early is resumed with signed HTTP `Range` requests, up to five attempts per asset; the temporary `.part` file is removed after success or final failure.

### Download method

Downloads use AWS Signature Version 4 over HTTPS directly against the CDSE S3 endpoint; no `boto3` installation is needed. The default signing region is `default`, as used in the CDSE documentation. The **endpoint** and **region_name** options allow another CDSE endpoint (for example the AMS endpoint) or a different signing region.

## EXAMPLES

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

## SEE ALSO

*[g.region](g.region.html), [r.import](r.import.html), [r.patch](r.patch.html), [r.in.sentinel](r.in.sentinel.html)*

## AUTHOR

GRASS GIS addon generated for CDSE Sentinel-2 GRI access.

<!-- source: r.in.sen2gri.md -->

# r.in.sen2gri

Finds and imports Sentinel-2 Level-1C Global Reference Image (GRI) tiles
from the Copernicus Data Space Ecosystem (CDSE) STAC catalogue into the
current GRASS GIS mapset.

The search uses the
[sentinel-2-gri-l1c](https://browser.stac.dataspace.copernicus.eu/collections/sentinel-2-gri-l1c?.language=en)
collection. The current computational region is converted to a WGS84
bbox and sent to the STAC `/search` endpoint. The MGRS tiles covering
that region are therefore selected automatically; `tile` is only an
optional override. Matching items are sorted newest first, downloaded
from CDSE S3 into a local cache, and imported with `r.import` using the
current region extent. Because the GRI B04 pixel size is fixed at 10 m,
the module sets the computational region resolution to the equivalent
10 m pixel size in the project's map units. Feet and other projected
units are converted using the CRS unit factor; geographic CRSs use the
local degree-to-metre scale. The extent is aligned to whole pixels with
`g.region -a`, so it may shift by up to one pixel. `-l` does not modify
the region.

## Notes

### A tile match is not a coverage guarantee

The STAC search matches items by MGRS tile, and a tile is matched whenever
the granule's footprint touches it at all. A granule from a different
relative orbit can clip the requested tile well away from the computational
region, so the import — which is clipped to that region — receives only the
granule's nodata fill. The result is an all-zero or all-NULL map produced by
a download that was complete and a file that was perfectly valid, with
nothing in the item metadata to say so.

The module detects this after each import, by reading the new map's range,
and emits a warning naming the item's relative orbit and the size of its
asset. A granule that covers a tile fully carries an asset of roughly 100 MB
at 10 m; one that merely clips the tile may be only a few MB, which is the
cheapest sign of the case.

This is a different fault from a truncated transfer, which is already
detected against the asset's declared size at download time and resumed.

## Requirements

- A CDSE account and EODATA S3 keys, generated at
  <https://eodata-s3keysmanager.dataspace.copernicus.eu/>
- Python 3 only; no `boto3` or `pystac_client` dependency

## Usage

```sh
# List tiles covering the current region (no credentials needed)
r.in.sen2gri output=gri -l

# Import the 10 newest tiles
export CDSE_S3_ACCESS_KEY="<access key>"
export CDSE_S3_SECRET_KEY="<secret key>"
r.in.sen2gri output=gri limit=10

# One MGRS tile, patched into a single raster
r.in.sen2gri output=gri_mosaic tile=40RDP -m -o
```

Output maps are named `{output}_{MGRS}_{YYYYMMDD}`. With `-m`, an
additional mosaic named exactly `output` is created.

Downloaded JP2 files are cached in `$HOME/.cache/r.in.sen2gri` unless
`cache` is set. Truncated transfers are resumed with signed HTTP `Range`
requests, up to five attempts per asset; the temporary `.part` file is
removed after success or final failure.

