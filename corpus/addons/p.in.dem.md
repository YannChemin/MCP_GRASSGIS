# p.in.dem

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.in.dem`
> **Language**: make, python. Entry point: `p.in.dem.py`.
> **Status**: local source; not necessarily published online.

Import and prepare a planetary DEM (single tile or mosaic).

## Interface (from parser directives / C definitions)

Flags:

- `-f` Fill null/void pixels after import (uses r.fill.stats)
- `-r` Set computational region to match the output DEM
- `-k` Keep intermediate per-tile rasters

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | PDS3 .lbl/.img, ISIS3 .cub, GeoTIFF. Multiple tiles are mosaicked. |
| body | string | no |  |  | Provides planetary radius and projection information. |
| resolution | double | no |  |  | If omitted the native resolution of the first tile is kept. |
| resample | string | no |  | bilinear_f | Resampling method used during reprojection and rescaling |
| memory | integer | no |  | 300 | Maximum memory to use in MB |

## Source map

- `p.in.dem.py`: `_cleanup@96`, `resolve_inputs@104`, `import_one@119`, `auto_scale_km@143`, `main@159`

## Documentation found in the project

<!-- source: p.in.dem.html -->

## DESCRIPTION

*p.in.dem* imports one or more planetary DEM files into a GRASS GIS raster map, handling multi-tile mosaicking, void filling, and optional resampling to a target resolution. It is the recommended starting point for setting up a GRASS location for planetary landing-site analysis.

Supported input formats: PDS3 `.lbl`/`.img`, ISIS3 `.cub`, GeoTIFF, and any format readable by GDAL via *p.in.pds*.

### Multi-tile mosaicking

When `input=` resolves to more than one file (comma-separated list or shell glob) the tiles are imported individually and merged with *r.patch* in order from east to west. Temporary per-tile maps are removed unless the **-k** flag is set.

### Void filling

The **-f** flag applies *r.fill.stats* after mosaicking to interpolate small NULL regions (radar shadows, data gaps). The fill is limited to areas with a neighbourhood of valid data; large data voids are not extrapolated.

### Unit conversion

The module inherits unit auto-detection from *p.in.pds*: if the PDS label reports `UNIT = KILOMETER` the raster values are multiplied by 1000 so the output is always in **metres**.

## PARAMETERS

| Parameter  | Type    | Default    | Description                                                                   |
|------------|---------|------------|-------------------------------------------------------------------------------|
| input      | file(s) | *required* | DEM file(s): single path, comma-separated list, or shell glob                 |
| output     | raster  | *required* | Output DEM raster map name                                                    |
| body       | file    | —          | Body descriptor JSON (provides radius and default projection)                 |
| resolution | double  | native     | Target resolution in metres; native tile resolution used if omitted           |
| resample   | string  | bilinear_f | Resampling method: nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f |
| memory     | integer | 300        | Maximum memory for r.import in MB                                             |

## FLAGS

| Flag | Description                                           |
|------|-------------------------------------------------------|
| -f   | Fill null/void pixels after import using r.fill.stats |
| -r   | Set the computational region to match the output DEM  |
| -k   | Keep intermediate per-tile rasters                    |

## NOTES

For the LOLA South Polar DEM at 5 m resolution the two standard tiles (`LOLA_5M_NPole_90_180.tif` and `LOLA_5M_NPole_0_90.tif`) can be merged with a single call:

<div class="code">

    p.in.dem input="LOLA_5M*.tif" output=lola_5m -r

</div>

The GRASS location CRS must be compatible with the DEM. For lunar polar DEMs this is typically South Polar Stereographic (IAU 30111 or custom definition with sphere radius 1737400 m).

## EXAMPLES

### Import a single SLDEM2015 tile

<div class="code">

    p.in.dem input=SLDEM2015_128_60S_60N_000_360_FLOAT.LBL output=sldem128 -r

</div>

### Mosaic two LOLA tiles and fill voids

<div class="code">

    p.in.dem input="LOLA_5M_NPole_90_180.tif,LOLA_5M_NPole_0_90.tif" \
             output=lola_5m -f -r

</div>

### Import at 30 m working resolution

<div class="code">

    p.in.dem input=lola_polar_dem.cub output=lola_30m resolution=30 resample=bilinear_f -r

</div>

## SEE ALSO

*[p.in.pds](p.in.pds.html), [p.in.ancillary](p.in.ancillary.html), [r.import](r.import.html), [r.patch](r.patch.html), [r.fill.stats](r.fill.stats.html)*

## REFERENCES

- Smith et al. (2010) The Lunar Orbiter Laser Altimeter Investigation on the Lunar Reconnaissance Orbiter Mission. *Space Science Reviews* 150, 209–241.
- Barker et al. (2016) A new lunar digital elevation model from the Lunar Orbiter Laser Altimeter. *Icarus* 273, 346–355.

## AUTHOR

Yann Chemin

<!-- source: p.in.dem.md -->

# p.in.dem — Import and prepare a planetary DEM into GRASS GIS

## DESCRIPTION

**p.in.dem** imports one or more planetary DEM files into a GRASS GIS raster
map, handling multi-tile mosaicking, void filling, and optional resampling.
It is the recommended starting point for setting up a GRASS location for
planetary landing-site analysis.

Supported input formats: PDS3 `.lbl`/`.img`, ISIS3 `.cub`, GeoTIFF, and any
format readable by GDAL via *p.in.pds*.

### Multi-tile mosaicking

When `input=` resolves to more than one file (comma-separated list or shell
glob) the tiles are imported individually and merged with *r.patch*. Temporary
per-tile maps are removed unless the **-k** flag is set.

### Void filling

The **-f** flag applies *r.fill.stats* after mosaicking to interpolate small
NULL regions (radar shadows, data gaps). Large data voids are not
extrapolated.

### Unit conversion

Inherited from *p.in.pds*: if the PDS label reports `UNIT = KILOMETER` the
raster values are multiplied by 1000 so the output is always in **metres**.

## PARAMETERS

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `input` | file(s) | *required* | DEM file(s): single path, comma-separated list, or glob |
| `output` | raster | *required* | Output DEM raster map name |
| `body` | file | — | Body descriptor JSON (provides radius and default projection) |
| `resolution` | float | native | Target resolution in metres |
| `resample` | string | `bilinear_f` | Resampling method: nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f |
| `memory` | integer | 300 | Maximum memory for r.import in MB |

## FLAGS

| Flag | Description |
|------|-------------|
| `-f` | Fill null/void pixels after import using r.fill.stats |
| `-r` | Set computational region to match the output DEM |
| `-k` | Keep intermediate per-tile rasters |

## EXAMPLES

```bash
# Import a single SLDEM2015 tile and set region
p.in.dem input=SLDEM2015_128_60S_60N_000_360_FLOAT.LBL output=sldem128 -r

# Mosaic two LOLA polar tiles and fill voids
p.in.dem input="LOLA_5M_NPole_90_180.tif,LOLA_5M_NPole_0_90.tif" \
         output=lola_5m -f -r

# Import at 30 m working resolution
p.in.dem input=lola_polar_dem.cub output=lola_30m resolution=30 -r
```

## SEE ALSO

*p.in.pds*, *p.in.ancillary*, *r.import*, *r.patch*, *r.fill.stats*

## REFERENCES

- Smith et al. (2010) The Lunar Orbiter Laser Altimeter Investigation on the
  Lunar Reconnaissance Orbiter Mission. *Space Science Reviews* 150, 209–241.
- Barker et al. (2016) A new lunar digital elevation model from the Lunar
  Orbiter Laser Altimeter. *Icarus* 273, 346–355.

## AUTHOR

Yann Chemin

