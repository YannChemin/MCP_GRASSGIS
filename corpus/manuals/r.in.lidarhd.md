<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.lidarhd*** - Downloads and imports IGN LiDAR HD GeoTIFF tiles (MNT/MNS/MNH) covering the current region.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [LiDAR](keywords.html#LiDAR), [France](keywords.html#France), [download](keywords.html#download)

## SYNOPSIS

<div id="name">

**r.in.lidarhd**  

</div>

**r.in.lidarhd --help**  

<div id="synopsis">

**r.in.lidarhd** \[-**l**\] **output**=*name* **type**=*string* **directory**=*string* **resample**=*string* **resolution**=*string* \[**resolution_value**=*float*\] **memory**=*integer* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List tiles intersecting the region and exit (no download, no import)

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

**output**=*name* **\[required\]**  
Name for output raster map

**type**=*string* **\[required\]**  
IGN LiDAR HD derived raster product to download

Options: *mnt, mns, mnh*

Default: *mnt*

**mnt**: Digital Terrain Model (bare-earth)

**mns**: Digital Surface Model (first return)

**mnh**: Digital Height Model (MNS - MNT)

**directory**=*string* **\[required\]**  
Local cache directory for downloaded GeoTIFF tiles (not re-downloaded if already present)

Default: *\$HOME/RSDATA/LidarHD*

**resample**=*string* **\[required\]**  
Resampling method used by r.import when reprojection is needed

Options: *nearest, bilinear, bicubic, lanczos, bilinear_f, bicubic_f, lanczos_f*

Default: *nearest*

**resolution**=*string* **\[required\]**  
Resolution handling passed to r.import

Options: *estimated, value*

Default: *estimated*

**resolution_value**=*float*  
Resolution value in map units (used only with resolution=value)

**memory**=*integer* **\[required\]**  
Maximum memory to be used by r.import (in MB)

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#download-cache" class="toc">Download cache</a>
  - <a href="#listing-tiles" class="toc">Listing tiles</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.lidarhd* downloads GeoTIFF tiles of the French IGN *LiDAR HD* derived raster products (**MNT** — Digital Terrain Model, **MNS** — Digital Surface Model, **MNH** — Digital Height Model) covering the current computational region, and imports them as a single raster map into the current project.

The current region is reprojected to RGF93 / Lambert-93 (EPSG:2154), the coordinate reference system used by the IGN *Géoplateforme* WFS tile index (`IGNF_LIDAR-HD_METADONNEE:metadata`). Tiles intersecting the reprojected extent are looked up in the index, downloaded (if missing) into the **directory** cache, mosaicked into a temporary VRT with `gdalbuildvrt`, and imported with *r.import*, which reprojects on the fly if the current project is not already in EPSG:2154.

Only metropolitan France is currently supported.

### <span id="download-cache">Download cache</span>

Tiles are downloaded into **directory** (default `$HOME/RSDATA/LidarHD`) using the file names supplied by IGN. Before downloading a tile, *r.in.lidarhd* checks whether a file of that name already exists in the cache directory; if so, the tile is reused without a new download. This avoids repeated downloads of the same 1 km x 1 km tiles across multiple invocations or projects covering the same area. Downloaded tiles are never deleted by the module.

### <span id="listing-tiles">Listing tiles</span>

With the **-l** flag, *r.in.lidarhd* only lists the tiles that intersect the current region (name and download URL) and exits; no download or import is performed.

## <span id="examples">EXAMPLES</span>

List MNT tiles covering the current region:

<div class="code">

    r.in.lidarhd -l output=dummy type=mnt

</div>

Download (as needed) and import the MNT covering the current region:

<div class="code">

    g.region n=6861000 s=6860000 e=650000 w=649000 res=0.5
    r.in.lidarhd output=mnt_lidarhd type=mnt

</div>

Import the MNS at a fixed 1 m output resolution:

<div class="code">

    r.in.lidarhd output=mns_lidarhd type=mns resolution=value resolution_value=1

</div>

## <span id="notes">NOTES</span>

The IGN LiDAR HD MNT/MNS are natively distributed at 0.5 m resolution, MNH availability follows the same tiling. Native tile extent is 1 km x 1 km in Lambert-93.

## <span id="see-also">SEE ALSO</span>

*[r.import](r.import.html), [r.in.gdal](r.in.gdal.html), [r.in.lidar](r.in.lidar.html)*

The [IGN LiDAR HD program](https://geoservices.ign.fr/lidarhd) and its [MNT LiDAR HD dataset](https://cartes.gouv.fr/rechercher-une-donnee/dataset/IGNF_MNT-LIDAR-HD).

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [r.in.lidarhd source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.in.lidarhd) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.in.lidarhd))

Accessed: Wednesday Dec 02 18:26:48 2026

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
