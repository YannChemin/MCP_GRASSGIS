# r.in.dem

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.in.dem`
> **Language**: make, python. Entry point: `r.in.dem.py`.
> **Status**: local source; not necessarily published online.

Imports a DEM covering the current region (or an explicit area) from the Copernicus GLO-30/GLO-90 global DEM (public, no account/API-key needed), reprojecting on the fly.

## Interface (from parser directives / C definitions)

Flags:

- `-n` Import at the DEM's native resolution instead of the current region's (much slower over more than a small area -- every pixel is a separate network read; default matches the region's resolution/extent, which GDAL can serve from coarser overviews and is dramatically faster)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| source | string | yes |  | copernicus_glo30 | DEM source (GLO-30 ~30m, GLO-90 ~90m; both are seamless global land coverage, including areas SRTM lacks such as high latitudes) |
| north,west,south,east | string | no |  |  | Bounding box in WGS84 degrees (north,west,south,east); default derived from the current region |
| resample | string | yes |  | bilinear | Resampling method used by r.import while reprojecting |
| cache_dir |  | no |  |  | Directory to cache the mosaic VRT/tile index in (default a temporary, run-scoped directory) |

## Source map

- `r.in.dem.py`: `cleanup@86`, `default_area@91`, `tile_name@101`, `tiles_for_area@113`, `tile_exists@125`, `main@134`

## Documentation found in the project

<!-- source: r.in.dem.html -->

## DESCRIPTION

*r.in.dem* imports a DEM covering the current region (or an explicit **area**) from the **Copernicus GLO-30/GLO-90** global DEM, published as Cloud-Optimized GeoTIFFs on the public AWS Open Data registry. Unlike most global DEM sources (SRTM via OpenTopography, etc.) this needs **no account, no API key, and no signed S3 request** -- the tiles are plain, publicly readable HTTPS objects -- so any study area on Earth can be given a real DEM with a single command, which *[r.hydro.hbv.basins](r.hydro.hbv.basins.html)* (and anything else needing elevation) can then delineate on.

Coverage is seamless over all land, including areas SRTM lacks (above 60N or below 56S) -- ocean-only 1-degree tiles simply don't exist in the bucket and are skipped with a warning, not an error, as long as at least one requested tile has land in it.

## NOTES

The module determines every 1-degree tile overlapping the requested area, checks each one actually exists (HEAD request -- ocean tiles don't), mosaics the existing ones into a GDAL VRT (`/vsicurl/`, no download of the whole tile needed up front -- *[r.import](r.import.html)* only reads the pixels it actually needs), and imports/reprojects the result into the current project.

By default the import matches the current region's extent and resolution (**extent=region**/**resolution=region** in *r.import* terms) -- GDAL can serve this from coarser overviews, so it stays fast regardless of how large the region is. Pass **-n** to import at the DEM's full native resolution instead; this is dramatically slower over more than a small area, since every output pixel then needs its own network read (a 3x2 degree area at GLO-30's native ~30m/1-arcsec resolution took around 8 minutes in testing, for reference) -- only use it when the extra detail is actually needed at the scale being worked at.

After import, *[r.colors](r.colors.html)* `color=elevation` is applied to the output automatically, so the result is ready to display without an extra step.

## EXAMPLE

<div id="cb1" class="sourceCode">

``` sourceCode
g.region n=34 s=31 e=49 w=47 res=0:06
r.in.dem output=karkheh_dem source=copernicus_glo30

r.hydro.hbv.basins elevation=karkheh_dem outlets=outlets id_column=id \
  threshold=1000 snap_radius=30 parameters_template=bounds16.csv \
  basins=basins basins_vector=basins_v
```

</div>

## SEE ALSO

*[r.colors](r.colors.html), [r.hydro.hbv](r.hydro.hbv.html), [r.hydro.hbv.basins](r.hydro.hbv.basins.html), [r.import](r.import.html), [t.in.era5](t.in.era5.html)*

## AUTHORS

Yann Chemin

<!-- source: r.in.dem.md -->

## DESCRIPTION

*r.in.dem* imports a DEM covering the current region (or an explicit
**area**) from the **Copernicus GLO-30/GLO-90** global DEM, published
as Cloud-Optimized GeoTIFFs on the public AWS Open Data registry.
Unlike most global DEM sources (SRTM via OpenTopography, etc.) this
needs **no account, no API key, and no signed S3 request** -- the tiles
are plain, publicly readable HTTPS objects -- so any study area on
Earth can be given a real DEM with a single command, which
*[r.hydro.hbv.basins](r.hydro.hbv.basins.md)* (and anything else
needing elevation) can then delineate on.

Coverage is seamless over all land, including areas SRTM lacks (above
60N or below 56S) -- ocean-only 1-degree tiles simply don't exist in
the bucket and are skipped with a warning, not an error, as long as at
least one requested tile has land in it.

## NOTES

The module determines every 1-degree tile overlapping the requested
area, checks each one actually exists (HEAD request -- ocean tiles
don't), mosaics the existing ones into a GDAL VRT (`/vsicurl/`, no
download of the whole tile needed up front --
*[r.import](r.import.md)* only reads the pixels it actually needs), and
imports/reprojects the result into the current project.

By default the import matches the current region's extent and
resolution (**extent=region**/**resolution=region** in *r.import*
terms) -- GDAL can serve this from coarser overviews, so it stays fast
regardless of how large the region is. Pass **-n** to import at the
DEM's full native resolution instead; this is dramatically slower over
more than a small area, since every output pixel then needs its own
network read (a 3x2 degree area at GLO-30's native ~30m/1-arcsec
resolution took around 8 minutes in testing, for reference) -- only use
it when the extra detail is actually needed at the scale being worked
at.

After import, *[r.colors](r.colors.md)* `color=elevation` is applied to
the output automatically, so the result is ready to display without an
extra step.

## EXAMPLE

```sh
g.region n=34 s=31 e=49 w=47 res=0:06
r.in.dem output=karkheh_dem source=copernicus_glo30

r.hydro.hbv.basins elevation=karkheh_dem outlets=outlets id_column=id \
  threshold=1000 snap_radius=30 parameters_template=bounds16.csv \
  basins=basins basins_vector=basins_v
```

## SEE ALSO

*[r.colors](r.colors.md), [r.hydro.hbv](r.hydro.hbv.md),
[r.hydro.hbv.basins](r.hydro.hbv.basins.md), [r.import](r.import.md),
[t.in.era5](t.in.era5.md)*

## AUTHORS

Yann Chemin

