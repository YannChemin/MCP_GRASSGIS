<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.in.pds*** - Import a PDS3/PDS4/ISIS3 planetary file into a GRASS raster map.

## KEYWORDS

[Planetary](Planetary.html), [Import & Export](topic_Import_&_Export.html), [import](keywords.html#import), [PDS](keywords.html#PDS), [ISIS](keywords.html#ISIS)

## SYNOPSIS

<div id="name">

**p.in.pds**  

</div>

**p.in.pds --help**  

<div id="synopsis">

**p.in.pds** \[-**ckr**\] **input**=*name* \[**image**=*string*\] **output**=*name* \[**band**=*integer*\] \[**isis3**=*string*\] \[**target**=*string*\] \[**scale**=*float*\] \[**resample**=*string*\] \[**memory**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Run cam2map before import (for raw camera-geometry ISIS cubes)

**-k**  
Keep intermediate ISIS cube and GeoTIFF files (for debugging)

**-r**  
Set computational region to match imported map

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
Input PDS3/PDS4/ISIS3 file (.lbl, .img, .cub, .xml)

For .img files the companion .lbl is located automatically.

**image**=*string*  
Detached image file (PDS3 only)

Use when the image binary is in a different directory than the label.

**output**=*name* **\[required\]**  
Name for the output GRASS raster map

**band**=*integer*  
Band number to import (1-based)

For multi-band ISIS cubes or PDS4 products.

Default: *1*

**isis3**=*string*  
Path to ISIS3 bin directory

Fallback when GDAL cannot open the file. Defaults to \$ISISROOT/bin.

**target**=*string*  
ISIS3 target body name (for cam2map, e.g. MOON, MARS)

Only needed when the -c flag is used.

**scale**=*float*  
Multiplicative scale factor (0 = auto-detect from PDS UNIT keyword)

Use to convert units, e.g. km to m: scale=1000. 0 = auto.

Default: *0*

**resample**=*string*  
Resampling method for reprojection

Options: *nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f*

Default: *bilinear_f*

**nearest**: nearest neighbour (categorical data)

**bilinear**: bilinear interpolation

**bicubic**: bicubic interpolation

**lanczos**: Lanczos filter

**bilinear_f**: bilinear with fallback

**bicubic_f**: bicubic with fallback

**memory**=*integer*  
Maximum memory to use in MB

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#companion-label-files-(.lbl)" class="toc">Companion label files (.LBL)</a>
  - <a href="#unit-conversion" class="toc">Unit conversion</a>
  - <a href="#isis3-environment" class="toc">ISIS3 environment</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.in.pds** imports a planetary data file in PDS3, PDS4, or ISIS3 cube format into a GRASS GIS raster map. It is the primary data-ingestion tool of the `p.*` planetary landing-site evaluation toolkit.

The module resolves the input format and chooses the most direct import path:

1.  **GDAL fast path** (preferred): GDAL 3.x includes native drivers for PDS3 (`PDS`), PDS4 (`PDS4`), ISIS3 cubes (`ISIS3`), and ISIS2 cubes (`ISIS2`). When GDAL can open the file the module calls *r.import* directly, preserving float32 precision and applying the CRS embedded in the label.

2.  **ISIS3 fallback path**: If GDAL cannot open the file (uncommon with GDAL ≥ 3.4) or if the **-c** flag is set to project raw camera data, the module runs the ISIS3 pipeline: `pds2isis` → (optionally `cam2map`) → GDAL ISIS3 driver → *r.import*.

### <span id="companion-label-files-(.lbl)">Companion label files (.LBL)</span>

PDS3 binary images (`.img`, `.IMG`) carry their metadata in a separate ASCII label file (`.lbl`, `.LBL`). GDAL's PDS driver reads the label, not the binary image. When the user supplies an `.img` filename the module looks for the companion `.lbl` automatically (same base name, same directory).

### <span id="unit-conversion">Unit conversion</span>

Several standard planetary DEMs express height in kilometres (SLDEM2015, LOLA RDR, MOLA GDR). **p.in.pds** reads the `UNIT` keyword from the PDS label and multiplies raster values by 1000 so that the output is always in **metres**. Set `scale=1` to suppress auto-scaling.

### <span id="isis3-environment">ISIS3 environment</span>

The ISIS3 fallback requires the `pds2isis` (and optionally `cam2map`) executables. The module searches for them in `$ISISROOT/bin` then `$PATH`. Override with the `isis3=` parameter.

## <span id="parameters">PARAMETERS</span>

| Parameter | Type    | Default    | Description                                                          |
|-----------|---------|------------|----------------------------------------------------------------------|
| `input`   | file    | *required* | Input PDS3 .lbl/.img, ISIS3 .cub, or PDS4 .xml file                  |
| `output`  | raster  | *required* | Name for the output GRASS raster map                                 |
| `band`    | integer | 1          | Band number for multi-band products                                  |
| `scale`   | float   | 0 (auto)   | Multiplicative scale factor; 0 = auto-detect from label UNIT keyword |
| `target`  | string  | —          | Target body name for ISIS3 cam2map (e.g. MOON)                       |
| `isis3`   | path    | —          | Path to ISIS3 bin directory if not in PATH                           |

## <span id="flags">FLAGS</span>

| Flag | Description                                             |
|------|---------------------------------------------------------|
| `-c` | Force ISIS3 cam2map projection of raw camera data       |
| `-k` | Keep intermediate files (ISIS cube, etc.) for debugging |
| `-r` | Set computational region to match the imported raster   |

## <span id="notes">NOTES</span>

The GRASS location must already use the correct planetary body CRS before importing. Use *p.in.dem* to set up the location from a body-descriptor JSON, or create it manually with *g.proj*.

Multi-band products (e.g., multi-spectral ISIS cubes) are imported one band at a time using the `band=` parameter.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Import SLDEM2015 (PDS3 .LBL/.IMG, km → m auto-conversion)
    p.in.pds input=SLDEM2015_128_60S_60N_000_360_FLOAT.LBL output=sldem128

    # Import a .IMG whose companion .LBL is in the same directory
    p.in.pds input=SLDEM2015_256_60S_60N_000_360_FLOAT.IMG output=sldem256

    # Import a single-band ISIS3 cube
    p.in.pds input=lola_polar_dem.cub output=lola_spole

    # Import band 2 of a multi-band ISIS3 cube
    p.in.pds input=kaguya_sp.cub band=2 output=kaguya_feo

    # Import raw LRO NAC image and project it (cam2map)
    p.in.pds -c input=M123456789L.img output=lronac_ortho target=MOON

    # Import MOLA GDR without km → m conversion
    p.in.pds input=megt90n000fb.lbl output=mola_dem scale=1

</div>

## <span id="see-also">SEE ALSO</span>

*[p.in.dem](p.in.dem.html), [p.in.ancillary](p.in.ancillary.html), [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html), [r.in.gdal](https://grass.osgeo.org/grass-stable/manuals/r.in.gdal.html)*

## <span id="references">REFERENCES</span>

- Barker et al. (2016) A new lunar digital elevation model from the Lunar Orbiter Laser Altimeter. *Icarus* 273, 346–355.
- ISIS3 documentation: <https://isis.astrogeology.usgs.gov/>
- GDAL PDS/ISIS drivers: <https://gdal.org/drivers/raster/pds.html>

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.in.pds source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.in.pds) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.in.pds))

Latest change: Sunday Jun 28 17:57:22 2026 in commit: 2ef2df347128d0ff9db6143d0155c63721a1af42

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
