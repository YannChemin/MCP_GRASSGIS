<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.sentinel*** - Downloads and imports Sentinel-1 SAR and Sentinel-2 optical imagery using the cubo library via Microsoft Planetary Computer or Google Earth Engine.

## KEYWORDS

[Import](Import.html), [imagery](topic_imagery.html), [satellite](keywords.html#satellite), [Sentinel](keywords.html#Sentinel), [Sentinel-1](keywords.html#Sentinel-1), [Sentinel-2](keywords.html#Sentinel-2), [SAR](keywords.html#SAR), [radar](keywords.html#radar), [download](keywords.html#download), [STAC](keywords.html#STAC), [Planetary Computer](keywords.html#Planetary%20Computer), [cloud](keywords.html#cloud), [metadata](keywords.html#metadata)

## SYNOPSIS

<div id="name">

**r.in.sentinel**  

</div>

**r.in.sentinel --help**  

<div id="synopsis">

**r.in.sentinel** \[-**gcslmjprdo**\] \[**collection**=*string*\] \[**bands**=*string*\[,*string*,...\]\] **start**=*string* **end**=*string* \[**resolution**=*integer*\] \[**clouds**=*integer*\] \[**output**=*string*\] \[**stac**=*string*\] \[**metadata**=*string*\] \[**strds**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Use Google Earth Engine instead of Planetary Computer

**-c**  
Apply cloud masking using SCL band (Sentinel-2 L2A only)

**-s**  
Apply spectral cloud index masking (uses B02, B04, B08/B8A; fallback for L1C or when SCL not available)

**-l**  
List available dates/scenes and exit without downloading

**-m**  
Apply cloud masking using i.sentinel.mask (requires B02,B03,B04,B08,B8A,B11,B12; auto-added)

**-j**  
Write per-band metadata JSON to \$MAPSET/cell_misc/

/description.json

**-p**  
Print region info and exit

**-r**  
Create true-color RGB composite with r.composite after import (auto-adds B02, B03, B04 if not listed)

**-d**  
Convert Sentinel-1 backscatter (vv/vh/hh/hv) from linear power to dB (10\*log10); no effect on Sentinel-2 or the angle band

**-o**  
Remove the Sentinel-2 L2A radiometric offset (DN - 1000 for processing baseline \>= 04.00), harmonising with older products; no effect on SCL, Sentinel-1 or GEE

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

**collection**=*string*  
STAC collection or GEE asset ID. Sentinel-2: sentinel-2-l2a (PC) / COPERNICUS/S2_SR_HARMONIZED (GEE). Sentinel-1: sentinel-1-rtc (PC) / COPERNICUS/S1_GRD (GEE).

Default: *sentinel-2-l2a*

**bands**=*string\[,*string*,...\]*  
Bands to download. Sentinel-2 default: B02,B03,B04,B08,B8A,B11,B12,SCL. Sentinel-1 default (auto-detected): vv,vh.

Default: *B02,B03,B04,B08,B8A,B11,B12,SCL*

**start**=*string* **\[required\]**  
Start date (YYYY-MM-DD)

**end**=*string* **\[required\]**  
End date (YYYY-MM-DD)

**resolution**=*integer*  
Spatial resolution in meters

Default: *10*

**clouds**=*integer*  
Maximum cloud cover percentage \[0, 100\]

**output**=*string*  
Prefix for output raster map names

Default: *sentinel2*

**stac**=*string*  
STAC endpoint URL

Default: *https://planetarycomputer.microsoft.com/api/stac/v1*

**metadata**=*string*  
Directory in which per-band metadata JSON files are saved (alternative to -j)

**strds**=*string*  
Prefix for Space-Time Raster Dataset names (one STRDS per band, e.g. strds=s2 → s2_B04, s2_B08 …)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#output-naming" class="toc">Output naming</a>
  - <a href="#backends" class="toc">Backends</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#cloud-removal" class="toc">Cloud removal</a>
  - <a href="#region-and-resolution" class="toc">Region and resolution</a>
  - <a href="#per-band-metadata-json" class="toc">Per-band metadata JSON</a>
  - <a href="#space-time-raster-dataset-(strds)" class="toc">Space-Time Raster Dataset (STRDS)</a>
  - <a href="#listing-scenes" class="toc">Listing scenes</a>
  - <a href="#sentinel-2-l2a-radiometric-offset" class="toc">Sentinel-2 L2A radiometric offset</a>
  - <a href="#mosaicking-of-overlapping-acquisitions" class="toc">Mosaicking of overlapping acquisitions</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
  - <a href="#proj-version-warning" class="toc">PROJ version warning</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#download-sentinel-2-l2a-for-one-month-(planetary-computer)" class="toc">Download Sentinel-2 L2A for one month (Planetary Computer)</a>
  - <a href="#list-available-scenes-without-downloading" class="toc">List available scenes without downloading</a>
  - <a href="#download-with-scl-cloud-masking" class="toc">Download with SCL cloud masking</a>
  - <a href="#download-with-spectral-cloud-index-masking-(l1c)" class="toc">Download with spectral cloud index masking (L1C)</a>
  - <a href="#use-a-custom-stac-endpoint" class="toc">Use a custom STAC endpoint</a>
  - <a href="#download-with-i.sentinel.mask-cloud-masking-(auto-adds-required-bands)" class="toc">Download with i.sentinel.mask cloud masking (auto-adds required bands)</a>
  - <a href="#import-directly-into-a-space-time-raster-dataset" class="toc">Import directly into a Space-Time Raster Dataset</a>
  - <a href="#download-with-metadata-json-written-to-the-standard-grass-location" class="toc">Download with metadata JSON written to the standard GRASS location</a>
  - <a href="#use-google-earth-engine-backend" class="toc">Use Google Earth Engine backend</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.sentinel* downloads Sentinel-2 imagery directly into the current GRASS GIS mapset using the [cubo](https://github.com/ESDS-Leipzig/cubo) Python library. Data is fetched from **Microsoft Planetary Computer** (default, no credentials required) or **Google Earth Engine** (**-g** flag, credentials required). Each acquisition date is imported as individual raster maps and grouped with *i.group*.

The module reads the current computational region to determine the centre coordinates (latitude/longitude) and the approximate download extent. Both latlong and projected locations are supported.

### <span id="output-naming">Output naming</span>

Raster maps are named `{output}_{YYYYMMDD}_{band}`, e.g. `sentinel2_20230615_B04`. One *i.group* group is created per acquisition date: `{output}_{YYYYMMDD}`.

### <span id="backends">Backends</span>

**Microsoft Planetary Computer** (default)  
Collection `sentinel-2-l2a` provides Sentinel-2 Level-2A surface reflectance. No account is required. The **stac** option allows pointing to any STAC-compliant endpoint.

**Google Earth Engine**  
Use the **-g** flag and set **collection** to the GEE asset ID, e.g. `COPERNICUS/S2_SR_HARMONIZED`. GEE credentials must be configured beforehand (`earthengine authenticate`).

## <span id="notes">NOTES</span>

### <span id="cloud-removal">Cloud removal</span>

Two cloud removal methods are available and are mutually exclusive.

#### SCL-based masking (`-c` flag)

Recommended for Sentinel-2 L2A data. Uses the Scene Classification Layer (SCL band) to keep only pixels classified as:

| SCL value | Class         |
|-----------|---------------|
| 4         | Vegetation    |
| 5         | Not vegetated |
| 6         | Water         |
| 11        | Snow / Ice    |

All other classes (clouds, shadows, saturated pixels, no-data) are set to NULL. The SCL band is automatically added to the download list when **-c** is requested.

#### Spectral Cloud Score Index (`-s` flag)

Fallback method suitable for L1C data or when the SCL band is unavailable. Computes a Cloud Score Index (CSI) from the Blue, Red, and NIR bands:

<div class="code">

    CSI = (B02 + B04) / (2 * B08 + eps)

</div>

Pixels are flagged as cloud when `CSI > 0.35` **and** `B02 > 0.175` (scaled reflectance). Requires **B02**, **B04**, and at least one of **B08** or **B8A**.

### <span id="region-and-resolution">Region and resolution</span>

The computational region centre is projected to WGS84 to serve as the cubo cube centre. The download edge size is derived from the larger of the NS or EW region extent. After download, each band slice is imported with *r.import* using `extent=region`, which reprojects and clips to the current computational region automatically.

### <span id="per-band-metadata-json">Per-band metadata JSON</span>

With the **-j** flag the module writes a `description.json` file for each imported raster map to the standard GRASS location `$MAPSET/cell_misc/<map_name>/description.json`. Alternatively, the **metadata** option allows specifying a directory where the files are saved (`<metadata_dir>/<map_name>/description.json`). The two options are mutually exclusive.

Each JSON file records:

| Key                           | Description                                                |
|-------------------------------|------------------------------------------------------------|
| `collection`                  | STAC collection name                                       |
| `band`                        | Band identifier (e.g. `B04`)                               |
| `date`                        | Acquisition date (`YYYYMMDD`)                              |
| `start_date` / `end_date`     | Query date range                                           |
| `epsg`                        | EPSG code of the downloaded data                           |
| `resolution_m`                | Spatial resolution in metres                               |
| `stac_endpoint`               | STAC endpoint URL (null for GEE)                           |
| `gee`                         | `true` when downloaded from Google Earth Engine            |
| `cloud_cover_max`             | Maximum cloud cover filter applied                         |
| `scl_masked`                  | Whether SCL cloud masking was applied                      |
| `spectral_masked`             | Whether spectral CSI masking was applied                   |
| `boa_offset_removed`          | Whether the Sentinel-2 L2A offset was removed (**o** flag) |
| `n_tiles_mosaicked`           | Number of overlapping tiles merged                         |
| `central_lat` / `central_lon` | Region centre in WGS84                                     |

### <span id="space-time-raster-dataset-(strds)">Space-Time Raster Dataset (STRDS)</span>

When the **strds** option is set, the module creates one STRDS per downloaded band and registers all imported maps into it after the import loop. The STRDS names follow the pattern `{strds}_{band}`, e.g. `s2_B04`, `s2_B08`, `s2_SCL`.

Temporal registration uses the acquisition timestamp already embedded in each raster map by `r.timestamp` (format `DD Mon YYYY HH:MM:SS.ffffff`), so no additional timestamp file is required. The `-i` flag of `t.register` reads these stored timestamps automatically.

This makes the imported data immediately usable with TGRASS tools such as `t.rast.series`, `t.rast.algebra`, and `t.rast.list`.

#### Cloud masking with i.sentinel.mask (`-m` flag)

The **-m** flag invokes *i.sentinel.mask* automatically for each acquired date. The following bands are required by *i.sentinel.mask* and are added to the download list automatically if not already requested:

| Role   | Band |
|--------|------|
| blue   | B02  |
| green  | B03  |
| red    | B04  |
| nir    | B08  |
| nir8a  | B8A  |
| swir11 | B11  |
| swir12 | B12  |

Solar zenith and azimuth angles needed by *i.sentinel.mask* are fetched automatically from the STAC item properties (`s2:mean_solar_zenith`, `s2:mean_solar_azimuth`) and written to `cell_misc/<map>/description.json` for each imported band. *i.sentinel.mask* is then called with the `-s` (rescale from DN to reflectance) and `-c` (cloud-only, no shadow) flags.

After masking, cloudy pixels are set to NULL in every imported band for that date using `r.mapcalc`. The resulting cloud mask raster (`{output}_{YYYYMMDD}_cloud_mask`) is kept, included in the *i.group* group, given a timestamp via `r.timestamp`, and registered in the STRDS if the **strds** option is set.

If solar angle metadata is unavailable for a given date (GEE backend, or STAC item without sun-angle properties), masking is skipped for that date with a warning.

### <span id="listing-scenes">Listing scenes</span>

With the **-l** flag the module prints one date per line to stdout and exits without importing anything. With the STAC backend the listing is a metadata-only search over the same box the download would cover (the **clouds** filter applies); no imagery is read. With **g** (GEE) the cube is still built to list its dates.

### <span id="sentinel-2-l2a-radiometric-offset">Sentinel-2 L2A radiometric offset</span>

Since processing baseline 04.00 (products from 25 January 2022), Sentinel-2 L2A digital numbers include an offset (`BOA_ADD_OFFSET = -1000`): surface reflectance is `(DN - 1000) / 10000`. Planetary Computer serves the DNs unchanged, so without correction normalised indices such as NDVI are biased and older and newer products are not comparable. The **o** flag subtracts 1000 from every reflectance band of the affected items (read from the `s2:processing_baseline` item property, or from the acquisition date if the property is missing) and clips at 0; the **SCL** band is never modified. The correction is recorded in the map history and, with **j** or **metadata**, as `boa_offset_removed` in `description.json`. It has no effect on Sentinel-1 or on GEE's already harmonised `COPERNICUS/S2_SR_HARMONIZED`.

<div class="code">

    r.in.sentinel -c -o start=2025-01-01 end=2025-12-31 output=s2 strds=s2

</div>

### <span id="mosaicking-of-overlapping-acquisitions">Mosaicking of overlapping acquisitions</span>

Acquisitions of the same date are mosaicked (first valid pixel wins) only when they belong to the same satellite pass (within one hour of the first acquisition of the day). Other passes of that day, e.g. the ascending Sentinel-1 pass on a day that also has a descending one, are not used to fill gaps, so each imported map has a single viewing geometry and its timestamp matches its data.

## <span id="requirements">REQUIREMENTS</span>

The following Python packages must be installed:

<div class="code">

    pip install cubo rasterio rioxarray

</div>

For GEE support:

<div class="code">

    pip install earthengine-api
    earthengine authenticate

</div>

### <span id="proj-version-warning">PROJ version warning</span>

**PROJ \>= 7.0 is required** (released March 2020).

This module writes UTM GeoTIFFs whose CRS is resolved from an EPSG code via `rasterio.crs.CRS.from_epsg()`. That lookup hits the `proj.db` SQLite authority database introduced in PROJ 6 and fully stabilised in PROJ 7. With an older PROJ the database may be absent, incomplete, or bundled inside GDAL under a different path, causing `r.import` to fail with a CRS-related error or silently create an unnamed / unknown projection in the temporary reprojection location, which then produces incorrect or null output after `r.proj`.

Check your installed version with:

<div class="code">

    proj --version
    python3 -c "import pyproj; print(pyproj.proj_version_str)"

</div>

PROJ 9.x (the current generation, available in most distributions since 2022) is recommended for best accuracy and datum-shift support. Rasterio \>= 1.3 and GDAL \>= 3.5 are also recommended to ensure they are linked against a PROJ 7+ library.

## <span id="examples">EXAMPLES</span>

### <span id="download-sentinel-2-l2a-for-one-month-(planetary-computer)">Download Sentinel-2 L2A for one month (Planetary Computer)</span>

<div class="code">

    g.region n=47.73 s=47.68 e=-2.85 w=-2.93
    r.in.sentinel collection=sentinel-2-l2a bands=B02,B03,B04,B08,B8A,B11,B12,SCL \
        start=2023-07-01 end=2023-07-31 clouds=20 output=s2_plumergat

</div>

### <span id="list-available-scenes-without-downloading">List available scenes without downloading</span>

<div class="code">

    r.in.sentinel collection=sentinel-2-l2a start=2023-07-01 end=2023-07-31 \
        output=dummy flags=l

</div>

### <span id="download-with-scl-cloud-masking">Download with SCL cloud masking</span>

<div class="code">

    r.in.sentinel collection=sentinel-2-l2a \
        bands=B02,B03,B04,B08,B8A,B11,B12,SCL \
        start=2023-08-01 end=2023-08-31 clouds=50 \
        output=s2_masked flags=c

</div>

### <span id="download-with-spectral-cloud-index-masking-(l1c)">Download with spectral cloud index masking (L1C)</span>

<div class="code">

    r.in.sentinel collection=sentinel-2-l1c \
        bands=B02,B04,B08 \
        start=2023-09-01 end=2023-09-30 \
        output=s2_l1c flags=s

</div>

### <span id="use-a-custom-stac-endpoint">Use a custom STAC endpoint</span>

<div class="code">

    r.in.sentinel collection=sentinel-2-l2a \
        stac=https://earth-search.aws.element84.com/v1 \
        bands=B04,B08 start=2023-06-01 end=2023-06-30 output=s2_aws

</div>

### <span id="download-with-i.sentinel.mask-cloud-masking-(auto-adds-required-bands)">Download with i.sentinel.mask cloud masking (auto-adds required bands)</span>

<div class="code">

    g.region n=47.73 s=47.68 e=-2.85 w=-2.93
    r.in.sentinel collection=sentinel-2-l2a \
        bands=B02,B04,B08 \
        start=2023-07-01 end=2023-07-31 clouds=30 \
        output=s2 flags=m
    # B03, B8A, B11, B12 are added automatically; cloud_mask maps are created
    # per date and cloudy pixels are nulled in all bands.

</div>

### <span id="import-directly-into-a-space-time-raster-dataset">Import directly into a Space-Time Raster Dataset</span>

<div class="code">

    g.region n=47.73 s=47.68 e=-2.85 w=-2.93
    r.in.sentinel collection=sentinel-2-l2a \
        bands=B02,B03,B04,B08,B8A,B11,B12,SCL \
        start=2023-07-01 end=2023-07-31 clouds=20 \
        output=s2 strds=s2_ts flags=c
    # Result: STRDS s2_ts_B02, s2_ts_B04, ..., s2_ts_SCL
    t.rast.list input=s2_ts_B04

</div>

### <span id="download-with-metadata-json-written-to-the-standard-grass-location">Download with metadata JSON written to the standard GRASS location</span>

<div class="code">

    r.in.sentinel collection=sentinel-2-l2a bands=B02,B03,B04,B08,SCL \
        start=2023-07-01 end=2023-07-31 clouds=20 \
        output=s2_plumergat flags=j

</div>

### <span id="use-google-earth-engine-backend">Use Google Earth Engine backend</span>

<div class="code">

    r.in.sentinel collection=COPERNICUS/S2_SR_HARMONIZED \
        bands=B2,B3,B4,B8 \
        start=2023-07-01 end=2023-07-31 \
        output=s2_gee flags=g

</div>

## <span id="see-also">SEE ALSO</span>

*[i.group](i.group.html), [r.import](r.import.html), [r.in.gdal](r.in.gdal.html), [g.region](g.region.html), [i.sentinel.mask](i.sentinel.mask.html), [t.create](t.create.html), [t.register](t.register.html), [t.rast.series](t.rast.series.html), [t.rast.algebra](t.rast.algebra.html)*

## <span id="references">REFERENCES</span>

- Montero, D. et al. (2023). *A standardized catalogue of spectral indices to advance the use of remote sensing in Earth system research.* Scientific Data.
- [cubo documentation](https://github.com/ESDS-Leipzig/cubo)
- [Microsoft Planetary Computer STAC](https://planetarycomputer.microsoft.com/api/stac/v1)
- [Sentinel-2 SCL classification](https://sentinels.copernicus.eu/web/sentinel/technical-guides/sentinel-2-msi/level-2a/algorithm-overview)

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [r.in.sentinel source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.in.sentinel) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.in.sentinel))

Latest change: Thursday Oct 22 13:14:51 2026 in commit: 7a3c080ffdcdab2f46a62695460c050087bd2c01

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
