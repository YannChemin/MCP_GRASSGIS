<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.emit*** - Downloads NASA EMIT L2A Surface Reflectance or L2B methane/carbon dioxide granules via NASA CMR/LP DAAC and optionally imports them, into the current GRASS project or a new one.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [EMIT](keywords.html#EMIT), [methane](keywords.html#methane), [carbon dioxide](keywords.html#carbon%20dioxide), [greenhouse gas](keywords.html#greenhouse%20gas), [download](keywords.html#download), [NASA](keywords.html#NASA), [CMR](keywords.html#CMR), [LP DAAC](keywords.html#LP%20DAAC), [metadata](keywords.html#metadata)

## SYNOPSIS

<div id="name">

**r.in.emit**  

</div>

**r.in.emit --help**  

<div id="synopsis">

**r.in.emit** \[-**lpirmcn**\] \[**short_name**=*string*\] \[**assets**=*string*\[,*string*,...\]\] \[**granules**=*string*\[,*string*,...\]\] **start**=*string* **end**=*string* \[**clouds**=*integer*\] \[**version**=*string*\] \[**output**=*string*\] \[**output_dir**=*string*\] \[**token**=*string*\] \[**gas_products**=*string*\[,*string*,...\]\] \[**composites**=*string*\[,*string*,...\]\] \[**composites_custom**=*string*\] \[**strength**=*integer*\] \[**strds**=*string*\] \[**project**=*string*\] \[**dbase**=*string*\] \[**epsg**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List matching granules and exit without downloading

**-p**  
Print the resolved search bounding box and exit

**-i**  
Import downloaded granules (reflectance with i.hyper.import as raster_3d cubes; gas products as 2D rasters and vector plume outlines)

**-r**  
Download EMIT L1B at-sensor radiance (RAD) and observation geometry (OBS) instead of surface reflectance

**-m**  
Download EMIT L2B methane (CH4) products instead of surface reflectance

**-c**  
Download EMIT L2B carbon dioxide (CO2) products instead of surface reflectance

**-n**  
Record full source-band validity in bands.validity instead of nulling bad bands (forwarded to i.hyper.import; only used with -i)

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

**short_name**=*string*  
NASA CMR collection short_name to search (EMIT L2A Estimated Surface Reflectance)

Default: *EMITL2ARFL*

**assets**=*string\[,*string*,...\]*  
Which files of each L2A granule to download (rfl = reflectance; mask = cloud, cirrus and water flags with AOD550 and water vapour; uncert = reflectance uncertainty)

Options: *rfl, mask, uncert*

Default: *rfl*

**granules**=*string\[,*string*,...\]*  
Download only granules whose name contains one of these strings (e.g. an acquisition timestamp 20231018T101620); default: every granule matching the region and dates

**start**=*string* **\[required\]**  
Start date (YYYY-MM-DD)

**end**=*string* **\[required\]**  
End date (YYYY-MM-DD)

**clouds**=*integer*  
Maximum granule cloud-cover percentage \[0, 100\]

**version**=*string*  
Collection version of each acquisition to fetch: latest (the newest version CMR offers, default), all (every version), or an explicit version number

Options: *latest, all, 001, 002*

Default: *latest*

**output**=*string*  
Prefix for downloaded file naming and imported raster_3d map names

Default: *emit*

**output_dir**=*string*  
Local directory to save downloaded EMIT granules (default: \$HOME/RSDATA/EMIT\_\<output\>)

**token**=*string*  
NASA Earthdata Bearer token (default: EARTHDATA_TOKEN env var, or a TOKEN file in output_dir)

**gas_products**=*string\[,*string*,...\]*  
Gas products to download with -m/-c

Options: *enhancement, plumes*

Default: *enhancement,plumes*

**enhancement**: Scene-wide enhancement map with sensitivity and uncertainty layers (ENH)

**plumes**: Detected plume complexes, raster plus GeoJSON outline and attributes (PLM)

**composites**=*string\[,*string*,...\]*  
Composites to generate during import (forwarded to i.hyper.import; only used with -i)

Options: *rgb, cir, swir_agriculture, swir_geology*

**composites_custom**=*string*  
Wavelengths for a custom composite, e.g. 850,1650,660 (forwarded to i.hyper.import; only used with -i)

**strength**=*integer*  
Cropping intensity for composites - upper brightness level (forwarded to i.hyper.import; only used with -i)

Default: *96*

**strds**=*string*  
Name for a space-time dataset of imported maps (requires -i): a str3ds of reflectance cubes, or with -m/-c one strds per gas product, suffixed e.g. \_ch4enh

**project**=*string*  
Name of a new GRASS project/location to create for the downloaded/imported data (default: use the project/mapset this module was launched from)

**dbase**=*string*  
GRASS database directory in which to create a new project (default: the current GISDBASE); only used with project=

**epsg**=*integer*  
EPSG code for a new project's CRS (EMIT L2A reflectance is delivered orthorectified on a WGS84 geographic grid); only used with project=

Default: *4326*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#default-operation:-update-the-current-project" class="toc">Default operation: update the current project</a>
  - <a href="#optional:-create-a-new-project-instead" class="toc">Optional: create a new project instead</a>
  - <a href="#output-naming" class="toc">Output naming</a>
  - <a href="#the-search-area" class="toc">The search area</a>
  - <a href="#greenhouse-gas-products-(-m,--c)" class="toc">Greenhouse gas products (-m, -c)</a>
  - <a href="#l1b-radiance-(-r)" class="toc">L1B radiance (-r)</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#which-files-of-a-granule-are-downloaded:-assets=" class="toc">Which files of a granule are downloaded: <strong>assets=</strong></a>
  - <a href="#full-granule-downloads,-not-cropped-cubes" class="toc">Full-granule downloads, not cropped cubes</a>
  - <a href="#collection-versions" class="toc">Collection versions</a>
  - <a href="#cloud-filtering" class="toc">Cloud filtering</a>
  - <a href="#authentication" class="toc">Authentication</a>
  - <a href="#importing-with-i.hyper.import-(-i)" class="toc">Importing with i.hyper.import (-i)</a>
  - <a href="#timestamp-support" class="toc">Timestamp support</a>
  - <a href="#space-time-3d-raster-dataset-(str3ds)-support" class="toc">Space-Time 3D Raster Dataset (STR3DS) support</a>
  - <a href="#listing-and-dry-checks" class="toc">Listing and dry-checks</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#download-only,-current-project,-no-cloud-filter" class="toc">Download only, current project, no cloud filter</a>
  - <a href="#list-available-granules-without-downloading" class="toc">List available granules without downloading</a>
  - <a href="#download-and-import-into-the-current-project,-with-a-str3ds" class="toc">Download and import into the current project, with a STR3DS</a>
  - <a href="#create-a-brand-new-project-for-the-imported-cubes" class="toc">Create a brand new project for the imported cubes</a>
  - <a href="#list-methane-products-and-l1b-radiance-over-a-site" class="toc">List methane products and L1B radiance over a site</a>
  - <a href="#download-and-import-methane-enhancement-and-plumes" class="toc">Download and import methane enhancement and plumes</a>
  - <a href="#download-only-the-detected-plume-complexes-for-methane-and-co2" class="toc">Download only the detected plume complexes for methane and CO2</a>
  - <a href="#download-and-import-l1b-radiance-for-i.hyper.methane" class="toc">Download and import L1B radiance for i.hyper.methane</a>
  - <a href="#print-the-resolved-search-bounding-box-only" class="toc">Print the resolved search bounding box only</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## DESCRIPTION

*r.in.emit* downloads NASA **EMIT** (Earth Surface Mineral Dust Source Investigation) L2A Estimated Surface Reflectance granules directly into the current GRASS GIS mapset, or a brand new GRASS project/location, by querying **NASA’s Common Metadata Repository (CMR)** and fetching matching granules straight from **LP DAAC** (no STAC cube service is involved — EMIT granules are downloaded whole, as delivered, not cropped to the region like *r.in.sentinel*’s `cubo`-based Sentinel-2 cubes).

Instead of reflectance, it can also fetch EMIT L1B at-sensor radiance (**-r**) and the EMIT L2B greenhouse gas products for methane (**-m**) and carbon dioxide (**-c**).

Requires a free [NASA Earthdata](https://urs.earthdata.nasa.gov) account and a Bearer token (Earthdata login → *User Profile* → *Generate Token*).

<div id="cb1" class="sourceCode">

``` sourceCode
g.region n=25.34 s=25.30 e=55.72 w=55.65

r.in.emit start=2024-01-01 end=2024-12-31 clouds=20 \
  output=dubai -i strds=dubai_ts
```

</div>

### Default operation: update the current project

By default, downloaded granules (and, with **-i**, imported raster_3d cubes) go straight into the GRASS project/mapset *r.in.emit* was launched from — exactly like every other `r.in.*`/`i.in.*` importer, and consistent with *r.in.sentinel*. No extra options are needed for this, the module’s default operation.

### Optional: create a new project instead

Give **project=** to create a brand new GRASS location (under **dbase=**, default the current GISDBASE) and import there instead, leaving the calling session’s own project untouched. EMIT L2A reflectance is delivered already orthorectified onto a WGS84 geographic grid via its bundled Geolocation Lookup Table (GLT), so the new project defaults to **epsg=4326** — override only if you have a specific reason to reproject immediately. If the named project already exists, it is reused (not recreated) so repeated runs accumulate into the same project. After the first successful import, the new project’s default region is set from that cube so it starts in a sane state.

### Output naming

Each granule becomes one file (and, with **-i**, one raster_3d map) named `{output}_{acquisition timestamp}`, e.g. `emit_20240619T081558` — using the full acquisition timestamp (not just the date) since a region can have more than one EMIT overpass on the same calendar day, unlike Sentinel-2’s one-scene-per-tile-per-day cadence that *r.in.sentinel* mosaics.

### The search area

The module always reads the **current** computational region (`g.region`) of the session it was launched from to determine the CMR search bounding box — reprojected to WGS84 automatically via `g.region -b`, so this works identically whether the calling project is itself geographic or projected. This is true regardless of **project=**: the *search* area always comes from the calling session’s own region, only the *output* location differs.

### Greenhouse gas products (-m, -c)

**-m** (methane, CH4) and **-c** (carbon dioxide, CO2) switch the module from reflectance to the EMIT L2B greenhouse gas collections. Both flags can be given together. **gas_products=** selects which products are fetched for each gas (both by default):

- **enhancement**: one granule per scene (`EMITL2BCH4ENH`, `EMITL2BCO2ENH`), holding three single-band GeoTIFFs: the enhancement itself (`ENH`, in ppm m), its sensitivity (`SENS`) and its uncertainty (`UNCERT`).
- **plumes**: one granule per detected plume complex (`EMITL2BCH4PLM`, `EMITL2BCO2PLM`), holding a single-band GeoTIFF of the plume and a GeoJSON outline (`PLMMETA`) carrying the plume attributes (plume ID, maximum concentration and its location, and the emission rate estimate with its uncertainty when one was made).

**short_name=** is ignored with **-m**/**-c**. Gas files are small (a few tens of MB per enhancement scene, tens of kB per plume) compared with reflectance granules.

**clouds=** filters enhancement scenes only. A plume complex exists only where the retrieval already found enough clear pixels to detect it, and its CMR cloud cover describes the whole scene rather than the plume.

With **-i**, every GeoTIFF is imported with *r.import* as an ordinary 2D raster map, not a raster_3d cube, since each holds a single band. Enhancement layers span the whole ~75 km swath and are cropped to the current region (`extent=region`); plume rasters are kept whole so that no plume is cut at the region edge. Each plume outline is imported with *v.import* as a vector map, with the plume attributes in its attribute table. Rasters get their acquisition time with *r.timestamp* and plume vectors with *v.timestamp*. Map names are `{output}_{layer}_{acquisition timestamp}`, where the layer is `ch4enh`, `ch4sens`, `ch4uncert` or `ch4plm` (`co2...` for carbon dioxide). Plume maps also end with the plume ID, since one overpass can detect several plumes, e.g. `uae_ch4plm_20240825T064423_003501`; a plume’s raster and vector maps share the same name.

With **strds=**, one space-time raster dataset (strds) is created per imported layer, named `{strds}_{layer}`, e.g. `uae_ch4enh` and `uae_ch4plm`.

### L1B radiance (-r)

**-r** downloads EMIT L1B at-sensor radiance (`EMITL1BRAD`) instead of reflectance, for processing that starts from radiance, such as methane matched-filter retrievals with *i.hyper.methane*. Each granule holds two NetCDF files, both downloaded: the radiance (`RAD`) and the observation geometry (`OBS`: solar and view angles and path length). **-r** can be combined with **-m**/**-c** in the same run.

As for reflectance, only the newest collection version of each acquisition is downloaded (see *Collection versions* below).

With **-i**, each radiance file is imported as a raster_3d cube by *i.hyper.import* with its **-r** flag, which reads only the part of the swath covering the current region (a full L1B scene needs more than 11 GB of memory to import). Map names are `{output}_rad_{acquisition timestamp}`, and **strds=** creates a str3ds named `{strds}_rad`. The OBS file is downloaded but not imported. This needs an *i.hyper.import* whose EMIT reader imports L1B radiance and has the **-r** flag; with an older one, **-r** together with **-i** stops with an error before any download starts.

## NOTES

### Which files of a granule are downloaded: **assets=**

An EMIT L2A granule is one catalogue entry carrying three NetCDF files: the reflectance, the reflectance uncertainty (`_RFLUNCERT_`) and the quality mask (`_MASK_`). **assets=** selects which of them to download, as a comma-separated list of `rfl`, `mask` and `uncert`. The default is `rfl` alone, which is what an import needs.

**assets=mask** is the useful non-default case. The mask is about 47 MB against the reflectance’s 1.7 GB, so screening a whole archive for a condition costs a fortieth of downloading it. It carries eight layers: the cloud, cirrus, water, spacecraft, dilated-cloud and aggregate flags, plus the only per-pixel `AOD550` and `H2O (g cm-2)` fields EMIT publishes — neither of which is in the reflectance cube.

Only the reflectance can be imported. Companions are downloaded and never passed to *i.hyper.import*, and the run reports how many were fetched without being imported. **-i** together with an **assets=** that selects no reflectance file warns and stops rather than creating a project and importing nothing.

Example — screen four years for cirrus without fetching a single cube:

<div class="code">

    r.in.emit assets=mask clouds=60 start=2022-08-01 end=2026-10-31 output=emit

</div>

### Full-granule downloads, not cropped cubes

Unlike *r.in.sentinel* (which requests an exact bounding-box cube via `cubo`), EMIT has no equivalent per-request cropping service at LP DAAC — each matching granule’s full reflectance NetCDF file (its actual flight-line swath extent, several hundred MB to a few GB) is downloaded as-is. By default only the reflectance (`_RFL_`) file is fetched, since *i.hyper.import*’s EMIT reader only needs the reflectance NetCDF (it carries its own GLT for georeferencing, and its own per-band `good_wavelengths` validity flags); the companion uncertainty (`_RFLUNCERT_`) and quality-mask (`_MASK_`) files are selected with **assets=**, described above.

Downloaded files are kept in **output_dir** (default `$HOME/RSDATA/EMIT_<output>`, one subdirectory per acquisition year) and are *not* re-downloaded on a later run unless `--overwrite` is given — EMIT granules are large enough that a persistent, skip-if-present local cache matters far more here than for Sentinel-2 tiles.

A transient download failure is retried with exponential backoff, up to five attempts per file, with the wait jittered so that one server outage does not make every affected granule retry in the same instant; a `Retry-After` header, when the server sends one, overrides that wait. The retried conditions are HTTP 408, 425, 429 and the 5xx family, a dropped or reset connection, and a response that stops short of its declared `Content-Length`. A permanent condition is reported at once and not retried: HTTP 401, 403 and 404 are answered the same way however often they are asked, and a full disk is not cured by waiting. A file that still fails after the last attempt is reported as `[fail]` and the run continues to the next granule, so a later run with the same arguments picks up only what is missing.

### Collection versions

EMIT L1B radiance and L2A reflectance are being reprocessed from collection version V001 to V002, and CMR returns both versions of an acquisition when both exist (V002 granule names also drop the orbit and scene suffix, e.g. `EMIT_L2A_RFL_002_20230403T143443` next to `EMIT_L2A_RFL_001_20230403T143443_2309310_003`). Only the newest version of each acquisition is listed and downloaded, for reflectance, radiance and gas enhancement scenes alike. Without this, the same multi-GB scene was downloaded twice and both copies got the same map name, so only one of them was imported. Plume complexes are not filtered by version, since several plumes share one acquisition time.

**version=** chooses which version to fetch. The default `latest` is the behaviour just described. `all` keeps every version CMR returns, which is how to compare two processings of the same scene. An explicit `001` or `002` pins the archive to one processing; if no granule carries it, the run says so and names the versions CMR does offer, rather than returning an empty result the operator has to diagnose.

The search reports the versions at both stages: `CMR offers:` lists what the query returned, and `Selected:` what survived the filter, each as a count per version (for example `V001 x 63, V002 x 90`). Comparing the two lines shows how far LP DAAC’s reprocessing has reached for the area and period searched.

The version filter runs before **clouds=**: the versions of one acquisition report different cloud cover (0 % for V002 and 15 % for V001 on 2023-04-03 over Ninove, Belgium), and the newest is the reference.

Because the two versions have different file names, the download cache matches on the **acquisition timestamp**, not on the file name. LP DAAC reprocesses one acquisition at a time, so a re-run after a reprocessing offers V002 names for scenes already held as V001; a cache keyed on the file name does not recognise them and fetches the whole granule again. On one Sharjah L1B archive that cost 22 GB over a night on an ADSL line. When a scene is already held under another version the run reports it as a `[skip]` warning naming both versions, since the archive is then left on the older processing; `--overwrite` replaces it with the offered one.

### Cloud filtering

**clouds=** filters by each granule’s CMR-reported scene cloud-cover percentage (client-side — the CMR granule search API has no server-side cloud-cover query parameter for this collection, unlike a spatial/temporal filter).

### Authentication

A Bearer token is required for every request to LP DAAC’s protected data URLs. Resolved in this order: **token=**, then the `EARTHDATA_TOKEN` environment variable, then a `TOKEN` file inside **output_dir**. Generate one at [urs.earthdata.nasa.gov](https://urs.earthdata.nasa.gov) (*User Profile* → *Generate Token*) — tokens expire, so expect to refresh this periodically.

### Importing with i.hyper.import (-i)

For reflectance, **-i** runs [i.hyper.import](i.hyper.import.md) (`product=emit`) on every downloaded granule (gas products are imported differently, see above), producing one raster_3d hyperspectral cube per granule in the target project. **composites=**, **composites_custom=**, **strength=**, and **-n** are simply forwarded to *i.hyper.import* and only take effect together with **-i**. A granule already imported (a raster_3d map of the same name already exists) is skipped unless `--overwrite` is given, mirroring the download cache’s own skip behaviour.

### Timestamp support

Every imported cube gets its real acquisition date/time set via `r3.timestamp`, read directly from the granule’s own CMR `time_start` metadata — not just the calendar date, since EMIT’s flight-line acquisitions can occur multiple times per day over the same area.

### Space-Time 3D Raster Dataset (STR3DS) support

**strds=** (requires **-i**) creates one **str3ds** — GRASS’s temporal type for a time series of 3D rasters, the raster_3d equivalent of a STRDS — via `t.create type=str3ds` + `t.register type=raster_3d`, collecting every cube imported in that run in one time-aware dataset, ready for `t.rast3d.list`, `t.rast3d.algebra`, or similar temporal-3D tools.

### Listing and dry-checks

- **-l** — list matching granules (acquisition timestamp, cloud cover, filename) and exit, no download.
- **-p** — print the resolved WGS84 search bounding box and exit.

## REQUIREMENTS

<div id="cb2" class="sourceCode">

``` sourceCode
pip install netCDF4
```

</div>

(`netCDF4` is required by *i.hyper.import*’s EMIT reader when **-i** is used; the download step itself has no extra Python dependency beyond the standard library.)

## EXAMPLES

### Download only, current project, no cloud filter

<div id="cb3" class="sourceCode">

``` sourceCode
g.region n=25.34 s=25.30 e=55.72 w=55.65
r.in.emit start=2024-01-01 end=2024-12-31 output=dubai
```

</div>

### List available granules without downloading

<div id="cb4" class="sourceCode">

``` sourceCode
g.region n=25.34 s=25.30 e=55.72 w=55.65
r.in.emit start=2022-01-01 end=2024-12-31 clouds=20 -l
```

</div>

``` text
Available granules:
2023-07-27T10:02:31+00:00  cloud_cover=10%  EMIT_L2A_RFL_001_20230727T100231_2320807_026.nc
2023-07-31T08:26:09+00:00  cloud_cover=13%  EMIT_L2A_RFL_001_20230731T082609_2321206_020.nc
2024-06-21T08:27:46+00:00  cloud_cover=5%   EMIT_L2A_RFL_001_20240621T082746_2417306_048.nc
2024-07-23T10:40:33+00:00  cloud_cover=11%  EMIT_L2A_RFL_001_20240723T104033_2420507_022.nc
```

### Download and import into the current project, with a STR3DS

<div id="cb6" class="sourceCode">

``` sourceCode
g.region n=25.34 s=25.30 e=55.72 w=55.65
r.in.emit start=2024-01-01 end=2024-12-31 clouds=30 \
  output=dubai -i strds=dubai_ts composites=rgb,swir_geology
t.rast3d.list input=dubai_ts
```

</div>

### Create a brand new project for the imported cubes

<div id="cb7" class="sourceCode">

``` sourceCode
r.in.emit start=2024-01-01 end=2024-12-31 output=dubai \
  -i project=emit_dubai_new dbase=$HOME/grassdata
```

</div>

### List methane products and L1B radiance over a site

<div id="cb8" class="sourceCode">

``` sourceCode
g.region n=25.34 s=25.30 e=55.72 w=55.65
r.in.emit start=2024-08-20 end=2024-08-31 -m -r -l
```

</div>

``` text
Available granules:
2024-08-25T06:44:23+00:00  EMITL1BRAD  cloud_cover=46%  EMIT_L1B_RAD_001_20240825T064423_2423804_027  (2 files)
2024-08-25T06:44:23+00:00  EMITL2BCH4ENH  cloud_cover=46%  EMIT_L2B_CH4ENH_002_20240825T064423_2423804_027  (3 files)
2024-08-25T06:44:23+00:00  EMITL2BCH4PLM  cloud_cover=0%  EMIT_L2B_CH4PLM_002_20240825T064423_003501  (2 files)
```

### Download and import methane enhancement and plumes

<div id="cb10" class="sourceCode">

``` sourceCode
g.region n=25.34 s=25.30 e=55.72 w=55.65
r.in.emit start=2024-08-25 end=2024-08-25 output=uae -m -i strds=uae
g.list type=raster,vector pattern="uae_*"
v.db.select map=uae_ch4plm_20240825T064423_003501
```

</div>

### Download only the detected plume complexes for methane and CO2

<div id="cb11" class="sourceCode">

``` sourceCode
r.in.emit start=2023-01-01 end=2024-12-31 output=uae -m -c \
  gas_products=plumes -i
```

</div>

### Download and import L1B radiance for i.hyper.methane

<div id="cb12" class="sourceCode">

``` sourceCode
g.region n=25.36 s=25.26 e=55.75 w=55.60
r.in.emit start=2024-08-25 end=2024-08-25 output=uae -r -i
```

</div>

### Print the resolved search bounding box only

<div id="cb13" class="sourceCode">

``` sourceCode
g.region n=25.34 s=25.30 e=55.72 w=55.65
r.in.emit start=2024-01-01 end=2024-12-31 -p
```

</div>

## SEE ALSO

*[g.proj](g.proj.md), [g.region](g.region.md), [i.hyper.import](i.hyper.import.md), [i.hyper.methane](i.hyper.methane.md), [r.import](r.import.md), [r.in.sentinel](r.in.sentinel.md), [r.timestamp](r.timestamp.md), [r3.timestamp](r3.timestamp.md), [t.create](t.create.md), [t.register](t.register.md), [v.import](v.import.md), [v.timestamp](v.timestamp.md)*

## REFERENCES

- Green, R.O. et al. (2020). *The Earth Surface Mineral Dust Source Investigation (EMIT).* IEEE Aerospace Conference.
- [EMIT project site (JPL)](https://earth.jpl.nasa.gov/emit/)
- [NASA CMR API documentation](https://cmr.earthdata.nasa.gov/search/site/docs/search/api.html)
- [LP DAAC EMIT L2A RFL product page](https://lpdaac.usgs.gov/products/emitl2arflv001/)
- Thorpe, A.K. et al. (2023). *Attribution of individual methane and carbon dioxide emission sources using EMIT observations from space.* Science Advances 9. [doi:10.1126/sciadv.adh2391](https://doi.org/10.1126/sciadv.adh2391)
- EMIT L2B product DOIs: [CH4 enhancement](https://doi.org/10.5067/EMIT/EMITL2BCH4ENH.002), [CH4 plume complexes](https://doi.org/10.5067/EMIT/EMITL2BCH4PLM.002), [CO2 enhancement](https://doi.org/10.5067/EMIT/EMITL2BCO2ENH.002), [CO2 plume complexes](https://doi.org/10.5067/EMIT/EMITL2BCO2PLM.002)

## AUTHOR

Yann Chemin

## SOURCE CODE

Available at: [r.in.emit source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.in.emit) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.in.emit))

Latest change: Sunday Dec 06 06:39:37 2026 in commit: 7da3dfda43fb72028cd0349dc1b3b4c7650e986d

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
