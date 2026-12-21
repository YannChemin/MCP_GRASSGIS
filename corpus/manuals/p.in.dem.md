<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.in.dem*** - Import and prepare a planetary DEM (single tile or mosaic).

## KEYWORDS

[Planetary](Planetary.html), [Import & Export](topic_Import_&_Export.html), [import](keywords.html#import), [DEM](keywords.html#DEM)

## SYNOPSIS

<div id="name">

**p.in.dem**  

</div>

**p.in.dem --help**  

<div id="synopsis">

**p.in.dem** \[-**frk**\] **input**=*name* **output**=*name* \[**body**=*string*\] \[**resolution**=*float*\] \[**resample**=*string*\] \[**memory**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-f**  
Fill null/void pixels after import (uses r.fill.stats)

**-r**  
Set computational region to match the output DEM

**-k**  
Keep intermediate per-tile rasters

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

**input**=*name* **\[required\]**  
Input DEM file(s): path, comma list, or glob

PDS3 .lbl/.img, ISIS3 .cub, GeoTIFF. Multiple tiles are mosaicked.

**output**=*name* **\[required\]**  
Name for the output DEM raster map

**body**=*string*  
Path to body descriptor JSON

Provides planetary radius and projection information.

**resolution**=*float*  
Target resolution in map units (metres)

If omitted the native resolution of the first tile is kept.

**resample**=*string*  
Resampling method used during reprojection and rescaling

Options: *nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f*

Default: *bilinear_f*

**memory**=*integer*  
Maximum memory to use in MB

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#multi-tile-mosaicking" class="toc">Multi-tile mosaicking</a>
  - <a href="#void-filling" class="toc">Void filling</a>
  - <a href="#unit-conversion" class="toc">Unit conversion</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.in.dem** imports one or more planetary DEM files into a GRASS GIS raster map, handling multi-tile mosaicking, void filling, and optional resampling. It is the recommended starting point for setting up a GRASS location for planetary landing-site analysis.

Supported input formats: PDS3 `.lbl`/`.img`, ISIS3 `.cub`, GeoTIFF, and any format readable by GDAL via *p.in.pds*.

### <span id="multi-tile-mosaicking">Multi-tile mosaicking</span>

When `input=` resolves to more than one file (comma-separated list or shell glob) the tiles are imported individually and merged with *r.patch*. Temporary per-tile maps are removed unless the **-k** flag is set.

### <span id="void-filling">Void filling</span>

The **-f** flag applies *r.fill.stats* after mosaicking to interpolate small NULL regions (radar shadows, data gaps). Large data voids are not extrapolated.

### <span id="unit-conversion">Unit conversion</span>

Inherited from *p.in.pds*: if the PDS label reports `UNIT = KILOMETER` the raster values are multiplied by 1000 so the output is always in **metres**.

## <span id="parameters">PARAMETERS</span>

| Parameter    | Type    | Default      | Description                                                                   |
|--------------|---------|--------------|-------------------------------------------------------------------------------|
| `input`      | file(s) | *required*   | DEM file(s): single path, comma-separated list, or glob                       |
| `output`     | raster  | *required*   | Output DEM raster map name                                                    |
| `body`       | file    | —            | Body descriptor JSON (provides radius and default projection)                 |
| `resolution` | float   | native       | Target resolution in metres                                                   |
| `resample`   | string  | `bilinear_f` | Resampling method: nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f |
| `memory`     | integer | 300          | Maximum memory for r.import in MB                                             |

## <span id="flags">FLAGS</span>

| Flag | Description                                           |
|------|-------------------------------------------------------|
| `-f` | Fill null/void pixels after import using r.fill.stats |
| `-r` | Set computational region to match the output DEM      |
| `-k` | Keep intermediate per-tile rasters                    |

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Import a single SLDEM2015 tile and set region
    p.in.dem input=SLDEM2015_128_60S_60N_000_360_FLOAT.LBL output=sldem128 -r

    # Mosaic two LOLA polar tiles and fill voids
    p.in.dem input="LOLA_5M_NPole_90_180.tif,LOLA_5M_NPole_0_90.tif" \
             output=lola_5m -f -r

    # Import at 30 m working resolution
    p.in.dem input=lola_polar_dem.cub output=lola_30m resolution=30 -r

</div>

## <span id="notes">NOTES</span>

For multi-tile mosaics, GDAL's VRT mechanism is used in memory; very large tile sets (\> 100 tiles, \> 10 GB uncompressed) may require increasing `GDAL_CACHEMAX`. Void filling uses *r.fill.stats* with inverse-distance weighting; large voids (\> 100 pixels across) may require repeated passes or manual interpolation.

## <span id="see-also">SEE ALSO</span>

*[p.in.pds](p.in.pds.html), [p.in.ancillary](p.in.ancillary.html), [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html), [r.patch](https://grass.osgeo.org/grass-stable/manuals/r.patch.html), [r.fill.stats](https://grass.osgeo.org/grass-stable/manuals/addons/r.fill.stats.html)*

## <span id="references">REFERENCES</span>

- Smith et al. (2010) The Lunar Orbiter Laser Altimeter Investigation on the Lunar Reconnaissance Orbiter Mission. *Space Science Reviews* 150, 209–241.
- Barker et al. (2016) A new lunar digital elevation model from the Lunar Orbiter Laser Altimeter. *Icarus* 273, 346–355.

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.in.dem source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.in.dem) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.in.dem))

Latest change: Saturday Jun 13 17:04:44 2026 in commit: 3a6599987904297998606f4d5095b58b112ed0e0

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
