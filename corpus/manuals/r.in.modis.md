<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.modis*** - Downloads and imports any MODIS product available on the Microsoft Planetary Computer STAC catalogue (surface reflectance, vegetation indices, land surface temperature, snow cover, burned area, and more) -- no account, API key, or signed request needed. Companion to r.in.sentinel and r.in.dem.

## KEYWORDS

[Import](Import.html), [imagery](topic_imagery.html), [satellite](keywords.html#satellite), [MODIS](keywords.html#MODIS), [reflectance](keywords.html#reflectance), [vegetation index](keywords.html#vegetation%20index), [land surface temperature](keywords.html#land%20surface%20temperature), [download](keywords.html#download), [STAC](keywords.html#STAC), [Planetary Computer](keywords.html#Planetary%20Computer), [cloud](keywords.html#cloud), [flood](keywords.html#flood)

## SYNOPSIS

<div id="name">

**r.in.modis**  

</div>

**r.in.modis --help**  

<div id="synopsis">

**r.in.modis** \[-**clj**\] \[**collection**=*string*\] \[**bands**=*string*\[,*string*,...\]\] **start**=*string* **end**=*string* \[**resolution**=*integer*\] **output**=*basename* \[**stac**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Apply cloud masking using the sur_refl_state_500m QA band's cloud-state bits (MOD09A1/MOD09Q1 only; mask out 'cloudy' and 'mixed', requires sur_refl_state_500m among the downloaded bands). Other MODIS products' own QA bands (e.g. VI_Quality, QC_Day, pixel_reliability) have different bit layouts -- download them as regular bands with -c omitted and interpret them yourself.

**-l**  
List available dates/scenes and exit without downloading

**-j**  
Write per-band metadata JSON to \$MAPSET/cell_misc/

/description.json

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

**collection**=*string*  
Any MODIS STAC collection ID on Planetary Computer, e.g. modis-09A1-061 (surface reflectance 8-day 500m, default), modis-09Q1-061 (surface reflectance 8-day 250m), modis-13A1-061/modis-13Q1-061 (vegetation indices 16-day), modis-11A1-061/modis-11A2-061 (land surface temperature daily/8-day), modis-10A1-061/modis-10A2-061 (snow cover daily/8-day), modis-14A1-061/modis-14A2-061 (thermal anomalies/fire), modis-64A1-061 (burned area monthly), modis-15A2H-061/modis-15A3H-061 (LAI/FPAR), modis-16A3GF-061 (MOD16 evapotranspiration/latent heat flux, yearly gap-filled 500m -- set bands=ET_500m,LE_500m,PET_500m,PLE_500m,ET_QC_500m), modis-17A2H-061/modis-17A2HGF-061/modis-17A3HGF-061 (gross/net primary productivity), modis-21A2-061 (LST/emissivity), modis-43A4-061 (NBAR daily). Run with -l to list scenes for any collection before downloading.

Default: *modis-09A1-061*

**bands**=*string\[,*string*,...\]*  
STAC asset names to download for the chosen collection. The default is specific to modis-09A1-061 (red/NIR/blue/green/SWIR1/SWIR2 + the state_500m QA/cloud band, matching flood_extent_fusion/modis_flood_index.py's EVI/LSWI/DVEL inputs) -- override this for any other collection (see that collection's Planetary Computer page for its asset names, or run with -l first).

Default: *sur_refl_b01,sur_refl_b02,sur_refl_b03,sur_refl_b04,sur_refl_b06,sur_refl_b07,sur_refl_state_500m*

**start**=*string* **\[required\]**  
Start date (YYYY-MM-DD)

**end**=*string* **\[required\]**  
End date (YYYY-MM-DD)

**resolution**=*integer*  
Spatial resolution in meters (500 for -09A1, 250 for -09Q1)

Default: *500*

**output**=*basename* **\[required\]**  
Basename prefix for output raster maps (one per band per date: \<output\>\_\<YYYYMMDD\>\_\<band\>)

**stac**=*string*  
STAC endpoint URL

Default: *https://planetarycomputer.microsoft.com/api/stac/v1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## DESCRIPTION

*r.in.modis* downloads and imports MODIS products from the **Microsoft Planetary Computer STAC catalogue**, which needs **no account, API key, or signed request**. By default it fetches **MODIS surface reflectance** (MOD09A1, 8-day composite, 500m -- the exact product used by the Jamuna parametric flood insurance improvement project's EVI/LSWI/DVEL flood classifier), but any MODIS collection of the catalogue works (see NOTES). It is the MODIS sibling of *[r.in.sentinel](r.in.sentinel.html)* (Sentinel-1/2) and *[r.in.dem](r.in.dem.html)* (Copernicus DEM), sharing the same `cubo`-based Planetary Computer download path and authentication-free design.

The module determines the current GRASS region's center lat/lon and approximate edge size, requests a MODIS data cube for the given date range and bands via `cubo.create()`, optionally cloud-masks using the `sur_refl_state_500m` QA band's cloud-state bits (**-c**), and imports one raster map per band per date, named `<output>_<YYYYMMDD>_<band>`, via *[r.import](r.import.html)*.

Values arrive in physical units: `cubo` applies the scale factor that each STAC asset declares, so MOD09A1 reflectance comes back as 0-1, not as raw digital numbers. Discrete bands (QA and state bit flags, day-of-year, tile identifiers) are detected from their integer values and imported as integer maps.

The **-l** flag lists the available dates and scenes for the region and exits without downloading. The **-j** flag writes per-band metadata as JSON to `$MAPSET/cell_misc/<map>/description.json`.

## NOTES

Default **bands** cover red (`sur_refl_b01`), NIR (`sur_refl_b02`), blue (`sur_refl_b03`), green (`sur_refl_b04`), and two SWIR bands (`sur_refl_b06`, `sur_refl_b07`), plus the QA/cloud band `sur_refl_state_500m` -- matching exactly the inputs the EVI/LSWI/DVEL hierarchical flood classifier needs (NIR, RED, BLUE for EVI; NIR, SWIR for LSWI).

Use **collection=modis-09Q1-061** for the 250m, red/NIR-only product instead of the default 500m 7-band product.

**collection**/**bands** are not hardcoded to MOD09A1 -- any MODIS collection on the Planetary Computer STAC catalogue works, e.g. `modis-16A3GF-061` (MOD16 evapotranspiration/latent heat flux, yearly gap-filled, 500m) with `bands=ET_500m,LE_500m,PET_500m,PLE_500m,ET_QC_500m`. The **-c** cloud-mask flag is specific to MOD09's `sur_refl_state_500m` bit layout and does not apply to other products' QA bands (e.g. MOD16's `ET_QC_500m`) -- download them as regular bands and interpret them yourself.

## EXAMPLES

MOD09A1 surface reflectance with cloud masking:

<div id="cb1" class="sourceCode">

``` sourceCode
g.region n=26.3 s=24.1 w=89.2 e=90.1 res=500
r.in.modis output=modis_jamuna start=2026-01-01 end=2026-02-15 -c
```

</div>

MOD16 evapotranspiration (yearly gap-filled):

<div id="cb2" class="sourceCode">

``` sourceCode
g.region n=26.3 s=24.1 w=89.2 e=90.1 res=500
r.in.modis output=modis_et collection=modis-16A3GF-061 \
  bands=ET_500m,LE_500m,PET_500m,PLE_500m,ET_QC_500m \
  start=2025-01-01 end=2025-12-31
```

</div>

## REQUIREMENTS

- [cubo](https://pypi.org/project/cubo/) Python library (`pip install cubo`)
- [pystac-client](https://pypi.org/project/pystac-client/), only needed for the **-l** listing flag

## SEE ALSO

*[r.import](r.import.html), [r.in.dem](r.in.dem.html), [r.in.sentinel](r.in.sentinel.html)*

## AUTHORS

Yann Chemin

## SOURCE CODE

Available at: [r.in.modis source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.in.modis) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.in.modis))

Latest change: Thursday Aug 20 07:37:38 2026 in commit: 3cddc967fa8cf8072ae26fdee660f3186311cbb0

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
