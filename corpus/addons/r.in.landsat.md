# r.in.landsat

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.in.landsat`
> **Language**: make, python. Entry point: `r.in.landsat.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports Landsat Collection 2 Level-2 (surface reflectance + surface temperature) imagery using the cubo library via Microsoft Planetary Computer.

## Interface (from parser directives / C definitions)

Flags:

- `-c` Null out cloud/cloud-shadow pixels using the qa_pixel QA band (auto-added if not listed)
- `-l` List available dates/scenes and exit without downloading
- `-p` Print region info and exit
- `-r` Create true-color RGB composite with r.composite after import (auto-adds red, green, blue if not listed)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| collection | string | no | no | landsat-c2-l2 | STAC collection ID (Planetary Computer) |
| bands | string | no | yes | coastal,blue,green,red,nir08,swir16,swir22,lwir11,qa_pixel | Bands to download (Planetary Computer asset names). coastal/blue/green/red/nir08/swir16/swir22 map to OLI bands 1-7; lwir11 is the atmospherically-corrected Surface Temperature band (K); qa_pixel is the bitmask cloud/shadow/snow/water QA band. |
| start | string | yes | no |  | Start date (YYYY-MM-DD) |
| end | string | yes | no |  | End date (YYYY-MM-DD) |
| resolution | integer | no | no | 30 | Spatial resolution in meters |
| clouds | integer | no | no |  | Maximum cloud cover percentage [0, 100] |
| platform | string | no | no | any | Restrict to a specific Landsat platform, or any (Landsat 8+9 Collection 2 share the same band/asset naming used here) |
| output | string | no | no | landsat | Prefix for output raster map names |
| stac | string | no | no | https://planetarycomputer.microsoft.com/api/stac/v1 | STAC endpoint URL |
| strds | string | no | no |  | Prefix for Space-Time Raster Dataset names (one STRDS per band, e.g. strds=l8 → l8_red, l8_lwir11 …) |

## Source map

- `r.in.landsat.py`: `wrap180@180`, `get_region_center_latlon@187`, `download_cube@225`, `import_band_to_grass@266`, `apply_qa_cloud_mask@304`, `main@332`
- `tests/r_in_landsat_test.py`: `landsat@17`, `test_wrap180@24`, `test_centre_of_geographic_region_across_antimeridian@30`

## Documentation found in the project

<!-- source: r.in.landsat.html -->

## DESCRIPTION

*r.in.landsat* downloads Landsat Collection 2 Level-2 imagery (surface reflectance + surface temperature) directly into the current GRASS GIS project using the [cubo](https://github.com/ESDS-Leipzig/cubo) Python library, from **Microsoft Planetary Computer** (no credentials required). Each acquisition date is imported as individual raster maps and grouped with *i.group*, following the same pattern as [r.in.sentinel](https://github.com/YannChemin/r.in.sentinel).

    g.region n=0.52 s=0.48 e=33.34 w=33.28 res=30

    r.in.landsat start=2025-01-01 end=2025-07-01 clouds=70 \
      output=l8 -c strds=l8

### Bands

Default bands are the Planetary Computer `landsat-c2-l2` asset names: `coastal, blue, green, red, nir08, swir16, swir22` (surface reflectance, OLI bands 1-7), `lwir11` (surface temperature, already atmospherically corrected - no separate LST retrieval needed), and `qa_pixel` (bitmask QA band).

### Physical units

Unlike *r.in.sentinel* (which leaves Sentinel-2 as raw DN, since its STAC metadata carries no scale/offset transform), bands here arrive already in physical units: reflectance bands as \[0-1\] and `lwir11` as Kelvin. Planetary Computer’s `landsat-c2-l2` STAC items carry the USGS Collection 2 Level 2 scale/offset as `raster:bands` metadata, and `cubo`/`stackstac` applies it while building the cube - no additional rescaling is done (or needed) by this module. `qa_pixel` is left as an integer bitmask.

### Cloud masking

The **c** flag nulls out pixels where QA_PIXEL bit 3 (cloud) or bit 4 (cloud shadow) is set, in every band for that date (auto-adds `qa_pixel` to the band list if not already requested).

### Output naming

Raster maps are named `{output}_{YYYYMMDD}_{band}`, e.g. `l8_20250222_lwir11`. One *i.group* per acquisition date: `{output}_{YYYYMMDD}`.

### Space-Time Raster Dataset (STRDS)

Pass **strds**=*prefix* to additionally register one STRDS per band (`{prefix}_{band}`, e.g. `l8_red`, `l8_lwir11`). Only maps confirmed to exist in the current project after import are registered - a band that failed to import for a given date is silently excluded from its STRDS rather than breaking `t.register` for the whole run.

## NOTES

Landsat 8/9 revisit is 16 days each (8 days combined, since both share the `landsat-c2-l2` collection) - expect far sparser dates than Sentinel-1/2 over the same period.

## SEE ALSO

*[r.in.sentinel](r.in.sentinel.md), [i.albedo](i.albedo.md), [i.emissivity](i.emissivity.md), [i.eb.netrad](i.eb.netrad.md), [i.eb.soilheatflux](i.eb.soilheatflux.md), [i.eb.hsebal95](i.eb.hsebal95.md), [i.eb.evapfr](i.eb.evapfr.md), [i.biomass](i.biomass.md)*

## AUTHOR

Yann Chemin

<!-- source: r.in.landsat.md -->

## DESCRIPTION

*r.in.landsat* downloads Landsat Collection 2 Level-2 imagery (surface
reflectance + surface temperature) directly into the current GRASS GIS
project using the [cubo](https://github.com/ESDS-Leipzig/cubo) Python
library, from **Microsoft Planetary Computer** (no credentials
required). Each acquisition date is imported as individual raster maps
and grouped with *i.group*, following the same pattern as
[r.in.sentinel](https://github.com/YannChemin/r.in.sentinel).

```
g.region n=0.52 s=0.48 e=33.34 w=33.28 res=30

r.in.landsat start=2025-01-01 end=2025-07-01 clouds=70 \
  output=l8 -c strds=l8
```

### Bands

Default bands are the Planetary Computer `landsat-c2-l2` asset names:
`coastal, blue, green, red, nir08, swir16, swir22` (surface
reflectance, OLI bands 1-7), `lwir11` (surface temperature, already
atmospherically corrected - no separate LST retrieval needed), and
`qa_pixel` (bitmask QA band).

### Physical units

Unlike *r.in.sentinel* (which leaves Sentinel-2 as raw DN, since its
STAC metadata carries no scale/offset transform), bands here arrive
already in physical units: reflectance bands as [0-1] and `lwir11` as
Kelvin. Planetary Computer's `landsat-c2-l2` STAC items carry the USGS
Collection 2 Level 2 scale/offset as `raster:bands` metadata, and
`cubo`/`stackstac` applies it while building the cube - no additional
rescaling is done (or needed) by this module. `qa_pixel` is left as an
integer bitmask.

### Cloud masking

The **c** flag nulls out pixels where QA_PIXEL bit 3 (cloud) or bit 4
(cloud shadow) is set, in every band for that date (auto-adds
`qa_pixel` to the band list if not already requested).

### Output naming

Raster maps are named `{output}_{YYYYMMDD}_{band}`, e.g.
`l8_20250222_lwir11`. One *i.group* per acquisition date:
`{output}_{YYYYMMDD}`.

### Space-Time Raster Dataset (STRDS)

Pass **strds**=*prefix* to additionally register one STRDS per band
(`{prefix}_{band}`, e.g. `l8_red`, `l8_lwir11`). Only maps confirmed to
exist in the current project after import are registered - a band
that failed to import for a given date is silently excluded from its
STRDS rather than breaking `t.register` for the whole run.

## NOTES

Landsat 8/9 revisit is 16 days each (8 days combined, since both share
the `landsat-c2-l2` collection) - expect far sparser dates than
Sentinel-1/2 over the same period.

## SEE ALSO

*[r.in.sentinel](r.in.sentinel.md), [i.albedo](i.albedo.md),
[i.emissivity](i.emissivity.md), [i.eb.netrad](i.eb.netrad.md),
[i.eb.soilheatflux](i.eb.soilheatflux.md),
[i.eb.hsebal95](i.eb.hsebal95.md), [i.eb.evapfr](i.eb.evapfr.md),
[i.biomass](i.biomass.md)*

## AUTHOR

Yann Chemin

