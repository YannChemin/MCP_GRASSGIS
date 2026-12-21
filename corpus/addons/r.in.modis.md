# r.in.modis

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.in.modis`
> **Language**: make, python. Entry point: `r.in.modis.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports any MODIS product available on the Microsoft Planetary Computer STAC catalogue (surface reflectance, vegetation indices, land surface temperature, snow cover, burned area, and more) -- no account, API key, or signed request needed. Companion to r.in.sentinel and r.in.dem.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Apply cloud masking using the sur_refl_state_500m QA band's cloud-state bits (MOD09A1/MOD09Q1 only; mask out 'cloudy' and 'mixed', requires sur_refl_state_500m among the downloaded bands). Other MODIS products' own QA bands (e.g. VI_Quality, QC_Day, pixel_reliability) have different bit layouts -- download them as regular bands with -c omitted and interpret them yourself.
- `-l` List available dates/scenes and exit without downloading
- `-j` Write per-band metadata JSON to $MAPSET/cell_misc/<map>/description.json

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| collection | string | no | no | modis-09A1-061 | Any MODIS STAC collection ID on Planetary Computer, e.g. modis-09A1-061 (surface reflectance 8-day 500m, default), modis-09Q1-061 (surface reflectance 8-day 250m), modis-13A1-061/modis-13Q1-061 (vegetation indices 16-day), modis-11A1-061/modis-11A2-061 (land surface temperature daily/8-day), modis-10A1-061/modis-10A2-061 (snow cover daily/8-day), modis-14A1-061/modis-14A2-061 (thermal anomalies/fire), modis-64A1-061 (burned area monthly), modis-15A2H-061/modis-15A3H-061 (LAI/FPAR), modis-16A3GF-061 (MOD16 evapotranspiration/latent heat flux, yearly gap-filled 500m -- set bands=ET_500m,LE_500m,PET_500m,PLE_500m,ET_QC_500m), modis-17A2H-061/modis-17A2HGF-061/modis-17A3HGF-061 (gross/net primary productivity), modis-21A2-061 (LST/emissivity), modis-43A4-061 (NBAR daily). Run with -l to list scenes for any collection before downloading. |
| bands | string | no | yes | sur_refl_b01,sur_refl_b02,sur_refl_b03,sur_refl_b04,sur_refl_b06,sur_refl_b07,sur_refl_state_500m | STAC asset names to download for the chosen collection. The default is specific to modis-09A1-061 (red/NIR/blue/green/SWIR1/SWIR2 + the state_500m QA/cloud band, matching flood_extent_fusion/modis_flood_index.py's EVI/LSWI/DVEL inputs) -- override this for any other collection (see that collection's Planetary Computer page for its asset names, or run with -l first). |
| start | string | yes | no |  | Start date (YYYY-MM-DD) |
| end | string | yes | no |  | End date (YYYY-MM-DD) |
| resolution | integer | no |  | 500 | Spatial resolution in meters (500 for -09A1, 250 for -09Q1) |
| output |  |  |  |  | Basename prefix for output raster maps (one per band per date: <output>_<YYYYMMDD>_<band>) |
| stac | string | no |  | https://planetarycomputer.microsoft.com/api/stac/v1 | STAC endpoint URL |

## Source map

- `r.in.modis.py`: `get_region_center_latlon@108`, `download_cube@134`, `apply_state_cloud_mask@192`, `import_band_to_grass@217`, `write_band_metadata@288`, `main@308`

## Documentation found in the project

<!-- source: r.in.modis.html -->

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

<!-- source: r.in.modis.md -->

## DESCRIPTION

*r.in.modis* downloads and imports MODIS products from the **Microsoft
Planetary Computer STAC catalogue**, which needs **no account, API key,
or signed request**. By default it fetches **MODIS surface
reflectance** (MOD09A1, 8-day composite, 500m -- the exact product used
by the Jamuna parametric flood insurance improvement project's
EVI/LSWI/DVEL flood classifier), but any MODIS collection of the
catalogue works (see NOTES). It is the MODIS sibling of
*[r.in.sentinel](r.in.sentinel.md)* (Sentinel-1/2) and
*[r.in.dem](r.in.dem.md)* (Copernicus DEM), sharing the same
`cubo`-based Planetary Computer download path and authentication-free
design.

The module determines the current GRASS region's center lat/lon and
approximate edge size, requests a MODIS data cube for the given date
range and bands via `cubo.create()`, optionally cloud-masks using the
`sur_refl_state_500m` QA band's cloud-state bits (**-c**), and imports
one raster map per band per date, named `<output>_<YYYYMMDD>_<band>`,
via *[r.import](r.import.md)*.

Values arrive in physical units: `cubo` applies the scale factor that
each STAC asset declares, so MOD09A1 reflectance comes back as 0-1, not
as raw digital numbers. Discrete bands (QA and state bit flags,
day-of-year, tile identifiers) are detected from their integer values
and imported as integer maps.

The **-l** flag lists the available dates and scenes for the region
and exits without downloading. The **-j** flag writes per-band metadata
as JSON to `$MAPSET/cell_misc/<map>/description.json`.

## NOTES

Default **bands** cover red (`sur_refl_b01`), NIR (`sur_refl_b02`),
blue (`sur_refl_b03`), green (`sur_refl_b04`), and two SWIR bands
(`sur_refl_b06`, `sur_refl_b07`), plus the QA/cloud band
`sur_refl_state_500m` -- matching exactly the inputs the EVI/LSWI/DVEL
hierarchical flood classifier needs (NIR, RED, BLUE for EVI; NIR, SWIR
for LSWI).

Use **collection=modis-09Q1-061** for the 250m, red/NIR-only product
instead of the default 500m 7-band product.

**collection**/**bands** are not hardcoded to MOD09A1 -- any MODIS
collection on the Planetary Computer STAC catalogue works, e.g.
`modis-16A3GF-061` (MOD16 evapotranspiration/latent heat flux, yearly
gap-filled, 500m) with `bands=ET_500m,LE_500m,PET_500m,PLE_500m,ET_QC_500m`.
The **-c** cloud-mask flag is specific to MOD09's `sur_refl_state_500m`
bit layout and does not apply to other products' QA bands (e.g. MOD16's
`ET_QC_500m`) -- download them as regular bands and interpret them
yourself.

## EXAMPLES

MOD09A1 surface reflectance with cloud masking:

```sh
g.region n=26.3 s=24.1 w=89.2 e=90.1 res=500
r.in.modis output=modis_jamuna start=2026-01-01 end=2026-02-15 -c
```

MOD16 evapotranspiration (yearly gap-filled):

```sh
g.region n=26.3 s=24.1 w=89.2 e=90.1 res=500
r.in.modis output=modis_et collection=modis-16A3GF-061 \
  bands=ET_500m,LE_500m,PET_500m,PLE_500m,ET_QC_500m \
  start=2025-01-01 end=2025-12-31
```

## REQUIREMENTS

- [cubo](https://pypi.org/project/cubo/) Python library
  (`pip install cubo`)
- [pystac-client](https://pypi.org/project/pystac-client/), only needed
  for the **-l** listing flag

## SEE ALSO

*[r.import](r.import.md), [r.in.dem](r.in.dem.md),
[r.in.sentinel](r.in.sentinel.md)*

## AUTHORS

Yann Chemin

