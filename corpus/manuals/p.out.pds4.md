<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.out.pds4*** - Export a GRASS raster map to a PDS4 GeoTIFF + companion XML label.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [PDS4](keywords.html#PDS4), [GeoTIFF](keywords.html#GeoTIFF), [planetary](keywords.html#planetary), [cartography](keywords.html#cartography)

## SYNOPSIS

<div id="name">

**p.out.pds4**  

</div>

**p.out.pds4 --help**  

<div id="synopsis">

**p.out.pds4** **input**=*name* **output**=*string* \[**body**=*string*\] \[**title**=*string*\] \[**lid**=*string*\] \[**type**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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
Input GRASS raster map to export

**output**=*string* **\[required\]**  
Output file base path (without extension; .tif and .xml will be added)

**body**=*string*  
Target planetary body name (used for radii and CRS label)

Default: *mars*

**title**=*string*  
Product title for the PDS4 label

**lid**=*string*  
PDS4 Logical Identifier (LID) excluding urn:nasa:pds: prefix

**type**=*string*  
GDAL output data type

Options: *Byte, Int16, UInt16, Int32, Float32, Float64*

Default: *Float32*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#output-files" class="toc">OUTPUT FILES</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.out.pds4* exports a GRASS raster map as a PDS4 data product: a GeoTIFF data file and a companion XML label conforming to the PDS4 Information Model (IM 1.21) with the PDS4 Cartography (cart) local data dictionary.

The GeoTIFF is written with a planetary-body CRS (PROJ spherical lat/lon using the body's equatorial and polar radii from the bodies/ JSON database). The XML label records the bounding coordinates, pixel resolution, geodetic model, and — when a `planetary.json` metadata sidecar is present for the input map — the sensor, mission, and observational time.

## <span id="output-files">OUTPUT FILES</span>

Two files are written, sharing the same base path:

- **`<output>.tif`** — GeoTIFF raster, DEFLATE-compressed, tiled. Data type selected by `type=` (default Float32). NODATA = NaN for floating-point; −9999 for integer types.
- **`<output>.xml`** — PDS4 `Product_Ancillary` label referencing the TIF.

## <span id="parameters">PARAMETERS</span>

| Parameter | Default  | Description                                                   |
|-----------|----------|---------------------------------------------------------------|
| `input=`  | required | GRASS raster map to export                                    |
| `output=` | required | Output file base path (no extension)                          |
| `body=`   | mars     | Target planetary body (radii source)                          |
| `title=`  | auto     | Product title for the PDS4 label                              |
| `lid=`    | auto     | PDS4 Logical Identifier (after `urn:nasa:pds:`)               |
| `type=`   | Float32  | GDAL data type (Byte, Int16, UInt16, Int32, Float32, Float64) |

## <span id="notes">NOTES</span>

- `body=` must match a file in `$GISBASE/bodies/` (e.g. `mars`, `moon`, `mercury`, `venus`, `titan`, `ceres`, `enceladus`, `europa`).
- The PDS4 LID is auto-generated from the map name when `lid=` is not set. For archival submissions supply a valid LID following your archive's bundle/collection naming convention.
- Requires `python3-gdal` (`from osgeo import gdal, osr`) for the planetary CRS injection step. Without it the GeoTIFF is still written (with the GRASS location CRS), but a warning is issued.
- The `cart:Cartography` block assumes a geographic (lat/lon) output region. Projected outputs (sinusoidal, stereo, etc.) are written correctly as GeoTIFF but the PDS4 `cart:Geographic` block will show pixel sizes in degree-equivalent units — edit the label manually for projected submittals.

## <span id="examples">EXAMPLES</span>

Export a CRISM-derived olivine band depth map for Mars:

<div class="code">

    p.out.pds4 input=crism_bd_olivine output=/data/archive/crism_bd_olivine \
        body=mars title="CRISM olivine band depth, Nili Fossae"

</div>

Export a Moon M3 IBD1000 map:

<div class="code">

    p.out.pds4 input=m3_ibd1000 output=/data/archive/m3_ibd1000 \
        body=moon title="M3 IBD1000 — Sinus Iridum region"

</div>

## <span id="see-also">SEE ALSO</span>

*p.in.pds4*, *p.in.pds3*, *p.mineral.indices*, *r.out.gdal*

## SOURCE CODE

Available at: [p.out.pds4 source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.out.pds4) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.out.pds4))

Latest change: Monday Jun 29 16:44:15 2026 in commit: f417d5583314c8fe1d4e93554fafaff3c257ebb4

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
