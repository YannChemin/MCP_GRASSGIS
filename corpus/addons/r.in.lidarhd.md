# r.in.lidarhd

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.in.lidarhd`
> **Language**: make, python. Entry point: `r.in.lidarhd.py`.
> **Status**: local source; not necessarily published online.

Downloads and imports IGN LiDAR HD GeoTIFF tiles (MNT/MNS/MNH) covering the current region.

## Interface (from parser directives / C definitions)

Flags:

- `-l` List tiles intersecting the region and exit (no download, no import)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| type | string | yes |  | mnt | IGN LiDAR HD derived raster product to download |
| directory | string | yes |  | $HOME/RSDATA/LidarHD | Local cache directory for downloaded GeoTIFF tiles (not re-downloaded if already present) |
| resample | string | yes |  | nearest | Resampling method used by r.import when reprojection is needed |
| resolution | string | yes |  | estimated | Resolution handling passed to r.import |
| resolution_value | double | no |  |  | Resolution value in map units (used only with resolution=value) |
| memory | integer | yes |  | 300 | Maximum memory to be used by r.import (in MB) |

## Source map

- `r.in.lidarhd.py`: `reproject_corners@121`, `get_region_bbox_lambert93@147`, `check_metropole_coverage@165`, `extract_filename@178`, `geometry_bounds@191`, `overlaps@215`, `parse_wfs_features@227`, `query_wfs_tiles@244`, `download_tile@286`, `ensure_tiles_cached@302`, `build_vrt@326`, `main@341`
- `tests/test_r_in_lidarhd.py`: `_load_module@13`, `test_overlaps_excludes_edge_touching_tiles@31`, `test_overlaps_excludes_float_noise_touching_tiles@35`, `test_overlaps_detects_real_overlap@39`, `test_extract_filename_from_query_param@43`, `test_extract_filename_falls_back_to_coordonnees_nw@51`, `test_geometry_bounds_multipolygon@57`, `test_parse_wfs_features_filters_non_overlapping_tiles@65`

## Documentation found in the project

<!-- source: r.in.lidarhd.html -->

## DESCRIPTION

*r.in.lidarhd* downloads GeoTIFF tiles of the French IGN *LiDAR HD* derived raster products (**MNT** — Digital Terrain Model, **MNS** — Digital Surface Model, **MNH** — Digital Height Model) covering the current computational region, and imports them as a single raster map into the current project.

The current region is reprojected to RGF93 / Lambert-93 (EPSG:2154), the coordinate reference system used by the IGN *Géoplateforme* WFS tile index (`IGNF_LIDAR-HD_METADONNEE:metadata`). Tiles intersecting the reprojected extent are looked up in the index, downloaded (if missing) into the **directory** cache, mosaicked into a temporary VRT with `gdalbuildvrt`, and imported with *r.import*, which reprojects on the fly if the current project is not already in EPSG:2154.

Only metropolitan France is currently supported.

### Download cache

Tiles are downloaded into **directory** (default `$HOME/RSDATA/LidarHD`) using the file names supplied by IGN. Before downloading a tile, *r.in.lidarhd* checks whether a file of that name already exists in the cache directory; if so, the tile is reused without a new download. This avoids repeated downloads of the same 1 km x 1 km tiles across multiple invocations or projects covering the same area. Downloaded tiles are never deleted by the module.

### Listing tiles

With the **-l** flag, *r.in.lidarhd* only lists the tiles that intersect the current region (name and download URL) and exits; no download or import is performed.

## EXAMPLES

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

## NOTES

The IGN LiDAR HD MNT/MNS are natively distributed at 0.5 m resolution, MNH availability follows the same tiling. Native tile extent is 1 km x 1 km in Lambert-93.

## SEE ALSO

*[r.import](r.import.html), [r.in.gdal](r.in.gdal.html), [r.in.lidar](r.in.lidar.html)*

The [IGN LiDAR HD program](https://geoservices.ign.fr/lidarhd) and its [MNT LiDAR HD dataset](https://cartes.gouv.fr/rechercher-une-donnee/dataset/IGNF_MNT-LIDAR-HD).

## AUTHORS

Yann Chemin

<!-- source: r.in.lidarhd.md -->

# r.in.lidarhd

## DESCRIPTION

*r.in.lidarhd* downloads GeoTIFF tiles of the French IGN *LiDAR HD*
derived raster products (**MNT** — Digital Terrain Model, **MNS** —
Digital Surface Model, **MNH** — Digital Height Model) covering the
current computational region, and imports them as a single raster map
into the current project.

The current region is reprojected to RGF93 / Lambert-93 (EPSG:2154),
the coordinate reference system used by the IGN *Géoplateforme* WFS
tile index (`IGNF_LIDAR-HD_METADONNEE:metadata`). Tiles intersecting
the reprojected extent are looked up in the index, downloaded (if
missing) into the **directory** cache, mosaicked into a temporary VRT
with `gdalbuildvrt`, and imported with *r.import*, which reprojects
on the fly if the current project is not already in EPSG:2154.

Only metropolitan France is currently supported.

### Download cache

Tiles are downloaded into **directory** (default
`$HOME/RSDATA/LidarHD`) using the file names supplied by IGN. Before
downloading a tile, *r.in.lidarhd* checks whether a file of that name
already exists in the cache directory; if so, the tile is reused
without a new download. This avoids repeated downloads of the same 1
km x 1 km tiles across multiple invocations or projects covering the
same area. Downloaded tiles are never deleted by the module.

### Listing tiles

With the **-l** flag, *r.in.lidarhd* only lists the tiles that
intersect the current region (name and download URL) and exits; no
download or import is performed.

## EXAMPLES

List MNT tiles covering the current region:

```sh
r.in.lidarhd -l output=dummy type=mnt
```

Download (as needed) and import the MNT covering the current region:

```sh
g.region n=6861000 s=6860000 e=650000 w=649000 res=0.5
r.in.lidarhd output=mnt_lidarhd type=mnt
```

Import the MNS at a fixed 1 m output resolution:

```sh
r.in.lidarhd output=mns_lidarhd type=mns resolution=value resolution_value=1
```

## NOTES

The IGN LiDAR HD MNT/MNS are natively distributed at 0.5 m
resolution, MNH availability follows the same tiling. Native tile
extent is 1 km x 1 km in Lambert-93.

## SEE ALSO

*[r.import](r.import.html), [r.in.gdal](r.in.gdal.html),
[r.in.lidar](r.in.lidar.html)*

The [IGN LiDAR HD program](https://geoservices.ign.fr/lidarhd) and its
[MNT LiDAR HD dataset](https://cartes.gouv.fr/rechercher-une-donnee/dataset/IGNF_MNT-LIDAR-HD).

## AUTHORS

Yann Chemin

