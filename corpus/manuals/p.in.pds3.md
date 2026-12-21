<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.in.pds3*** - Import a PDS3 planetary image into GRASS raster map(s).  
Reads a PDS3 IMAGE, QUBE or SPECTRAL_QUBE product and writes one GRASS raster per band. Multi-band cubes produce maps named output.1, output.2, etc. Optionally registers the maps in a GRASS imagery group with the -g flag.

## KEYWORDS

[Planetary](Planetary.html), [Import & Export](topic_Import_&_Export.html), [import](keywords.html#import), [raster](keywords.html#raster), [PDS3](keywords.html#PDS3)

## SYNOPSIS

<div id="name">

**p.in.pds3**  

</div>

**p.in.pds3 --help**  

<div id="synopsis">

**p.in.pds3** \[-**gn**\] **input**=*string* **output**=*name* \[**object**=*string*\] \[**suffix_band**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Register output maps in a GRASS imagery group

**-n**  
Map ISIS/PDS CORE_NULL DN to GRASS NULL (default: map to NULL)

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

**input**=*string* **\[required\]**  
Path to the PDS3 label file (.lbl or combined .img/.img)

**output**=*name* **\[required\]**  
Name for output raster map (band suffix added for multi-band)

**object**=*string*  
Exact PDS3 OBJECT name to import, for labels describing more than one image object side by side (e.g. M3 L1B's LOC_IMAGE or OBS_IMAGE, alongside the default RDN_IMAGE). Default: the first IMAGE/QUBE/SPECTRAL_QUBE (or \*\_IMAGE/\*\_QUBE) object found.

**suffix_band**=*integer*  
Import one QUBE band-suffix ('backplane') sideplane as its own raster instead of the real image bands -- per-line housekeeping/calibration data, not spectral data (e.g. MEX OMEGA's index 1 is the real scanning mirror position needed by p.phocube's OMEGA camera model; see OMEGA_HK.TXT). 1-based; output is a single raster named output=.

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#labels-describing-more-than-one-image-object" class="toc">Labels describing more than one image object</a>
  - <a href="#detached-labels" class="toc">Detached labels</a>
  - <a href="#stale-%5Eimage-offsets" class="toc">Stale ^IMAGE offsets</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#data-pointers-nested-inside-object-=-file" class="toc">Data pointers nested inside <code>OBJECT = FILE</code></a>
  - <a href="#null/special-pixel-defaults" class="toc">Null/special-pixel defaults</a>
  - <a href="#qube-band-suffix-(backplane)-sideplanes" class="toc">QUBE band-suffix ("backplane") sideplanes</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.in.pds3* imports one or more bands from a PDS3 planetary image product into GRASS raster maps. It reads the PVL label (attached or detached), locates the pixel data using the `^IMAGE`, `^QUBE`, or `^SPECTRAL_QUBE` pointer, and writes one **DCELL** (64-bit floating-point) GRASS raster per band after applying the calibration scaling:

<div class="code">

    physical = OFFSET + DN × SCALING_FACTOR

</div>

Supported pixel types: UINT8, INT16, UINT16, INT32, UINT32, FLOAT32, FLOAT64. Band storage orders BSQ, BIL, and BIP are handled. Special ISIS3 DN values (`CORE_NULL`, `MISSING_CONSTANT`) are mapped to GRASS NULL.

For single-band products the output map is named **output**. For multi-band products the maps are named **output.1**, **output.2**, etc. The optional **-g** flag registers all output maps in a GRASS imagery group of the same name.

### <span id="labels-describing-more-than-one-image-object">Labels describing more than one image object</span>

Some archives' attached labels describe several image objects side by side rather than just one — e.g. JPL PDS Imaging Node M3 L1B products, whose single label carries `RDN_IMAGE` (radiance), `LOC_IMAGE` (longitude/latitude/radius), and `OBS_IMAGE` (illumination/viewing geometry), each pointing at its own companion `.IMG` file. By default *p.in.pds3* imports the first matching object found (`IMAGE`, `QUBE`, `SPECTRAL_QUBE`, or the first `*_IMAGE`/`*_QUBE` fallback match). Use **object=** to select a specific one by its exact PDS3 object name (the name used in its `^NAME` pointer keyword), e.g. `object=LOC_IMAGE`.

If no computational region has been set (default 1 × 1 XY region), *p.in.pds3* sets the region to match the image dimensions with 1:1 pixel coordinates before writing.

### <span id="detached-labels">Detached labels</span>

When the input is a `.lbl` file (detached PDS3 label), *p.in.pds3* automatically locates the companion binary data file by searching for files with the same base name and extensions `.img`, `.IMG`, `.dat`, `.DAT`, `.fit`, `.FIT` in the same directory.

### <span id="stale-^image-offsets">Stale ^IMAGE offsets</span>

Cropped or re-labelled PDS3 files sometimes carry `^IMAGE = N <BYTES>` pointers that still point into the ASCII label area. *p.in.pds3* detects this condition and scans forward to find the true start of binary pixel data.

## <span id="notes">NOTES</span>

The module uses `Rast_set_window` / `Rast_get_window` (not `G_set_window`) to ensure the GRASS raster window is consistent with the output dimensions.

OpenMP parallelism is used when reading multi-band QUBE products.

### <span id="data-pointers-nested-inside-object-=-file">Data pointers nested inside `OBJECT = FILE`</span>

Some PDS3 archives (e.g. MRO/CRISM Targeted RDR) wrap multiple data objects sharing one physical file inside an enclosing `OBJECT = FILE ... END_OBJECT = FILE` block, placing pointer keywords such as `^IMAGE` one level below the label root rather than at the top level. The label parser performs a recursive depth-first search for these pointer keywords (and for `RECORD_BYTES`) so both flat and `OBJECT = FILE`-wrapped labels resolve correctly. A label whose pointer keyword cannot be found at all (instead of merely being nested) falls back to reading the label file itself as pixel data and will fail loudly with read errors past the label's own (small) size — it does not silently produce garbage.

### <span id="null/special-pixel-defaults">Null/special-pixel defaults</span>

When a product label declares neither `CORE_NULL` nor `MISSING_CONSTANT`, the null DN is **not** defaulted to `0.0`: doing so would cause every legitimate near-zero sample (common across reflectance/I-F products) to be misclassified as a null pixel. Instead no DN is treated as special in that case, and the caller is responsible for masking any sensor-specific sentinel the label does not declare (e.g. CRISM's undeclared `65535.0` bad/saturated-pixel flag — see the `r.mapcalc` masking step in `p.in.archive`'s CRISM examples and the Mars-mineralogy chapter pipeline referenced there).

### <span id="qube-band-suffix-("backplane")-sideplanes">QUBE band-suffix ("backplane") sideplanes</span>

Some real PDS3 QUBE products (e.g. Cassini VIMS, Mars Express OMEGA) append extra "band-suffix" rows once per line, after all real bands -- per-line housekeeping/calibration sideplanes, not spectral data. For example, MEX OMEGA's band-suffix index 1 holds the real scanning mirror position (DN) at each sample within that line's scan -- the per-pixel value `p.phocube`'s OMEGA camera model needs to reconstruct cross-track pointing (see `OMEGA_HK.TXT` and the OMEGA IK's "OMEGA Pixels Geometry" section). Use **suffix_band=** (1-based) to import one such sideplane as its own raster instead of the real image bands; output is a single raster named **output=**. Values are raw (no `OFFSET`/`SCALING_FACTOR` applied, unlike the regular band import path -- suffix items are housekeeping integers, not calibrated DN).

Real archives disagree on how wide each band-suffix row is: Cassini VIMS pads each row to `(samples + suffix_sample_items)` items (per ISIS3's own `vims2isis` source), but MEX OMEGA's real archived QUBE uses exactly `samples` items per row. When the label provides `FILE_RECORDS`/`RECORD_BYTES`/`LABEL_RECORDS` with `RECORD_TYPE=FIXED_LENGTH`, *p.in.pds3* derives the true per-line byte stride from those (ground truth) instead of assuming the VIMS convention, and emits a `G_message` when the two disagree.

## <span id="examples">EXAMPLES</span>

Import a MOC-WA Mars image (attached label, UINT8):

<div class="code">

    p.in.pds3 input=ab102401.img output=moc_wa
    r.info moc_wa

</div>

Import a LOLA lunar DEM (nested label, INT16, calibrated to metres):

<div class="code">

    p.in.pds3 input=ldem_4.img output=lola_dem
    r.univar lola_dem

</div>

Import a Magellan Venus radar image (detached label):

<div class="code">

    p.in.pds3 input=ff17.lbl output=magellan_venus

</div>

Import a multi-band CRISM cube and register in an imagery group:

<div class="code">

    p.in.pds3 -g input=frt00003e12_07_if166l_trr3.img output=crism_trdr
    i.group -l group=crism_trdr

</div>

Import M3's precomputed geometry companion cubes (the same label that describes the RDN radiance cube also describes these):

<div class="code">

    p.in.pds3 -g object=LOC_IMAGE input=M3G20081118T222604_V03_L1B.LBL output=m3_loc
    p.in.pds3 -g object=OBS_IMAGE input=M3G20081118T222604_V03_L1B.LBL output=m3_obs

</div>

Import the real scanning mirror position sideplane from a MEX OMEGA QUBE (needed by `p.phocube -c instrument=OMEGA_SWIR_C/OMEGA_SWIR_L`):

<div class="code">

    p.in.pds3 input=ORB0100_0.QUB output=omega_mirror_dn suffix_band=1
    r.univar omega_mirror_dn

</div>

## <span id="references">REFERENCES</span>

- Planetary Data System Standards Reference, Rev. B. JPL D-7669 (2009). <https://pds.nasa.gov/datastandards/pds3/standards/>

- Sides, S.C. et al. (2017). The USGS Integrated Software for Imagers and Spectrometers (ISIS 3) instrument support, new capabilities, and release history. *Lunar and Planetary Science Conference* 48, abstract 2739.

## <span id="see-also">SEE ALSO</span>

*[p.in.pds4](p.in.pds4.html), [p.in.isis](p.in.isis.html), [p.out.isis](p.out.isis.html), [p.spiceinit](p.spiceinit.html), [r.in.gdal](https://grass.osgeo.org/grass-stable/manuals/r.in.gdal.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.in.pds3 source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.in.pds3) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.in.pds3))

Latest change: Tuesday Jun 23 16:42:09 2026 in commit: 1829d2f5e4fae3c19f18878ac39e84ec85f3c662

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
