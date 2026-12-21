# r.in.etopo

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.in.etopo`
> **Language**: make, python. Entry point: `r.in.etopo.py`.
> **Status**: local source; not necessarily published online.

Downloads NOAA ETOPO 2022 global topography and bathymetry (15, 30 or 60 arc-second) for an area and imports it.

## Interface (from parser directives / C definitions)

Flags:

- `-b` Bathymetry only: set cells above sea level (0 m) to null
- `-n` Import at the native ETOPO resolution and extent of the area instead of the current region
- `-l` List the files and window sizes for the area, then exit

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| resolution | string | no |  | auto | ETOPO 2022 grid |
| layer | string | no |  | surface | ETOPO 2022 layer |
| north,west,south,east | double | no | yes |  | Bounding box in WGS84 degrees (default the current region, plus one grid cell) |
| resample | string | no |  | bilinear | Resampling method of r.import |
| cache_dir |  | no |  |  | Directory to keep the downloaded windows in (GeoTIFF), reused by later runs |
| max_cells | integer | no |  | 200000000 | Largest window, in grid cells, that the module downloads |

## Source map

- `r.in.etopo.py`: `cleanup@105`, `tile_name@110`, `tiles_for@117`, `url@135`, `bed_tiles@144`, `sources@160`, `auto_resolution@176`, `default_area@190`, `open_remote@201`, `read_window@214`, `write_tif@241`, `main@266`
- `tests/conftest.py`: `etopo@31`
- `tests/etopo_test.py`: `test_tile_name@8`, `test_tiles_for@15`, `test_url@32`, `test_read_window_north_up@52`, `test_bed_tiles_live@68`

## Documentation found in the project

<!-- source: r.in.etopo.html -->

## DESCRIPTION

*r.in.etopo* downloads the NOAA ETOPO 2022 global relief model (land topography and ocean bathymetry, NOAA NCEI) for an area and imports it as a raster map. ETOPO 2022 merges GEBCO, multibeam surveys, Copernicus and other land models into seamless grids at 15, 30 and 60 arc-seconds (about 450 m, 900 m and 1.8 km), with heights in metres above the EGM2008 geoid (negative below sea level).

Only the cells of the area are transferred: the module reads index windows of the NCEI THREDDS server through OPeNDAP (no account needed). At 15 arc-seconds the grid is split in 15 x 15 degree tiles, and an area across tile edges is read from each tile and mosaicked.

### Resolution and layers

**resolution=auto** (default) picks the coarsest grid whose cells are not larger than those of the current region. **layer** chooses between:

| Layer   | Content                                                                         |
|---------|---------------------------------------------------------------------------------|
| surface | Elevation of the surface: top of the ice sheets, land, sea floor                |
| bed     | Elevation of the bedrock below the ice sheets (equal to *surface* outside them) |
| geoid   | EGM2008 geoid height above the WGS84 ellipsoid                                  |

At 15 arc-seconds the *bed* tiles exist only where ice makes the bed differ from the surface (62 of 288 tiles); elsewhere the module reads the *surface* tile, which is the bed there.

### Import

By default the window is imported on the current region (extent and resolution) with *r.import*, as *r.in.dem* does. With **-n**, it is imported at the native ETOPO resolution over the area. **-b** keeps the bathymetry only (cells above 0 m set to null). The map gets the *etopo2* colour table, its units and vertical datum.

## NOTES

The area defaults to the current region plus one grid cell. Areas crossing the antimeridian are not supported; import the two sides separately. **max_cells** (200 million by default) stops a request that would be very large (the whole world at 15 arc-seconds is 3.7 billion cells): use a coarser resolution or a smaller area. Downloaded windows are kept in **cache_dir** as GeoTIFF and reused.

ETOPO 2022 is a relief model, not a navigation chart: in shallow coastal waters its 450 m cells smooth channels, reefs and dredged areas.

## EXAMPLES

Bathymetry of the southern Arabian Gulf at native 15 arc-second resolution, land removed:

<div id="cb1" class="sourceCode">

``` sourceCode
r.in.etopo -n -b output=bathy15 resolution=15s area=26.8,54.0,24.8,57.0
r.univar bathy15
```

</div>

Relief on the current region at the matching resolution:

<div id="cb2" class="sourceCode">

``` sourceCode
g.region n=2965000 s=2745000 w=200000 e=500000 res=1000
r.in.etopo output=relief
```

</div>

## SEE ALSO

*[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html), [r.in.dem](r.in.dem.md), [r.in.srtm.region](https://grass.osgeo.org/grass-stable/manuals/addons/r.in.srtm.region.html), [t.in.hycom](t.in.hycom.md)*

## REFERENCES

- NOAA National Centers for Environmental Information (2022). ETOPO 2022 15 Arc-Second Global Relief Model. doi:10.25921/fd45-gt74.

## AUTHORS

Yann Chemin

<!-- source: r.in.etopo.md -->

## DESCRIPTION

*r.in.etopo* downloads the NOAA ETOPO 2022 global relief model (land
topography and ocean bathymetry, NOAA NCEI) for an area and imports it as
a raster map. ETOPO 2022 merges GEBCO, multibeam surveys, Copernicus and
other land models into seamless grids at 15, 30 and 60 arc-seconds
(about 450 m, 900 m and 1.8 km), with heights in metres above the
EGM2008 geoid (negative below sea level).

Only the cells of the area are transferred: the module reads index
windows of the NCEI THREDDS server through OPeNDAP (no account needed).
At 15 arc-seconds the grid is split in 15 x 15 degree tiles, and an area
across tile edges is read from each tile and mosaicked.

### Resolution and layers

**resolution=auto** (default) picks the coarsest grid whose cells are not
larger than those of the current region. **layer** chooses between:

| Layer | Content |
|---|---|
| surface | Elevation of the surface: top of the ice sheets, land, sea floor |
| bed | Elevation of the bedrock below the ice sheets (equal to *surface* outside them) |
| geoid | EGM2008 geoid height above the WGS84 ellipsoid |

At 15 arc-seconds the *bed* tiles exist only where ice makes the bed
differ from the surface (62 of 288 tiles); elsewhere the module reads the
*surface* tile, which is the bed there.

### Import

By default the window is imported on the current region (extent and
resolution) with *r.import*, as *r.in.dem* does. With **-n**, it is
imported at the native ETOPO resolution over the area. **-b** keeps the
bathymetry only (cells above 0 m set to null). The map gets the *etopo2*
colour table, its units and vertical datum.

## NOTES

The area defaults to the current region plus one grid cell. Areas crossing
the antimeridian are not supported; import the two sides separately.
**max_cells** (200 million by default) stops a request that would be very
large (the whole world at 15 arc-seconds is 3.7 billion cells): use a
coarser resolution or a smaller area. Downloaded windows are kept in
**cache_dir** as GeoTIFF and reused.

ETOPO 2022 is a relief model, not a navigation chart: in shallow coastal
waters its 450 m cells smooth channels, reefs and dredged areas.

## EXAMPLES

Bathymetry of the southern Arabian Gulf at native 15 arc-second
resolution, land removed:

```sh
r.in.etopo -n -b output=bathy15 resolution=15s area=26.8,54.0,24.8,57.0
r.univar bathy15
```

Relief on the current region at the matching resolution:

```sh
g.region n=2965000 s=2745000 w=200000 e=500000 res=1000
r.in.etopo output=relief
```

## SEE ALSO

*[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html),
[r.in.dem](r.in.dem.md),
[r.in.srtm.region](https://grass.osgeo.org/grass-stable/manuals/addons/r.in.srtm.region.html),
[t.in.hycom](t.in.hycom.md)*

## REFERENCES

- NOAA National Centers for Environmental Information (2022). ETOPO 2022
  15 Arc-Second Global Relief Model. doi:10.25921/fd45-gt74.

## AUTHORS

Yann Chemin

