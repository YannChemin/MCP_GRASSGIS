# r.in.viirs

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/r.in.viirs`
> **Language**: make, python. Entry point: `r.in.viirs.py`.
> **Status**: local source; not necessarily published online.

Queries, downloads and imports VIIRS Day/Night Band radiance (Suomi-NPP, NOAA-20, NOAA-21) from the NOAA Open Data Dissemination buckets on AWS, cropped to the current region.

## Interface (from parser directives / C definitions)

Flags:

- `-l` List the granules covering the region and exit without importing
- `-p` Print the region bounds used for the query and exit
- `-t` Do not register the imported maps in Space-Time Raster Datasets

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| satellite | string | no | yes | npp,j01 | Satellites to query: npp (Suomi-NPP), j01 (NOAA-20), j02 (NOAA-21) |
| start | string | yes | no |  | Start date (YYYY-MM-DD, UTC) |
| end | string | yes | no |  | End date (YYYY-MM-DD, UTC, inclusive) |
| pass | string | no | no | night | Overpass to import: night (descending, about 01:30 local), day (ascending, about 13:30 local) or both |
| layers | string | no | yes | dnb | Layers to import: dnb (radiance, nW cm-2 sr-1), qf (DNB SDR quality flags), lunar_zenith, satellite_zenith, solar_zenith (degrees) |
| resolution | double | no | no | 750 | Output resolution in metres (the DNB pixel is about 742 m on a side) |
| method | string | no | no | nearest | Swath-to-grid resampling (max keeps sub-pixel light spikes) |
| output | string | no | no | viirs | Prefix for output raster map names |
| strds | string | no | no | viirs | Prefix for Space-Time Raster Dataset names (one STRDS per layer, created or extended) |
| bucket | string | no | no | https://noaa-nesdis-{sat}-pds.s3.amazonaws.com | Bucket URL template; {sat} becomes snpp, n20 or n21 |

## Source map

- `r.in.viirs.py`: `parse_granule@189`, `list_day@211`, `wrap180@238`, `ring_x@243`, `point_in_ring@260`, `_segments_cross@273`, `ring_covers@284`, `nominal_time@301`, `find_overpasses@342`, `region_bounds@457`, `crop_window@471`, `read_granule@488`, `warp_to_region@538`, `grass_date@607`, `import_map@613`, `_res_of@627`, `main@634`
- `tests/r_in_viirs_test.py`: `test_parse_granule@29`, `test_parse_granule_crossing_midnight@41`, `test_parse_granule_rejects_other_files@46`, `test_point_in_ring_across_dateline@50`, `test_ring_covers_region_inside@58`, `test_ring_covers_partial_overlap@62`, `test_ring_misses_region@70`, `test_nominal_time_is_local_solar@76`, `test_crop_window_with_margin@84`, `test_crop_window_outside_and_fill@93`, `test_grass_date_is_english@99`, `test_ring_on_far_side_does_not_cover@105`, `test_ring_x_keeps_antimeridian_ring_whole@114`, `test_wrap180@120`

## Documentation found in the project

<!-- source: r.in.viirs.html -->

## DESCRIPTION

*r.in.viirs* queries, downloads and imports VIIRS Day/Night Band (DNB) granules of Suomi-NPP, NOAA-20 and NOAA-21 into the current GRASS GIS project. The data come from the NOAA Open Data Dissemination (NODD) buckets on Amazon Web Services, which need no account. The swath is cropped to the current region and gridded onto it in the project coordinate reference system, so only the region is kept, never the granule files.

<div id="cb1" class="sourceCode">

``` sourceCode
g.region n=9551000 s=9431000 w=276000 e=396000 res=750

# List the night overpasses over the region, without importing.
r.in.viirs -l start=2026-08-01 end=2026-08-31

# Import radiance and lunar zenith angle for both satellites.
r.in.viirs start=2026-08-01 end=2026-08-31 satellite=npp,j01 \
  layers=dnb,lunar_zenith method=max
```

</div>

The DNB is a panchromatic band (500-900 nm) sensitive enough to record city lights, gas flares, fires and the lights of fishing boats at night. Its pixels are about 742 m on a side at all scan angles.

### Finding the granules

The buckets hold about 1000 granules (85 s each) per satellite and day. *r.in.viirs* does not open them all. The satellites are on sun-synchronous orbits that cross the equator at about 01:30 (night, descending) and 13:30 (day, ascending) local solar time, so the overpass time over the region centre is predicted from its longitude. The module then reads the G-Ring polygon (the corners of the granule) of the granule nearest that time, which costs a few HTTP range requests and no data, and steps along the pass or to the next orbit until a G-Ring intersects the region. One night or day is resolved in two to six such reads per satellite.

Dates are **local solar dates of the overpass**: with `pass=night`, the date 2026-08-31 at 55°E gives the pass of about 01:30 local time on 31 August, which is 21:48 UTC on 30 August.

### Layers

- **dnb**: radiance in nW cm-2 sr-1 (the SDR values in W cm-2 sr-1 multiplied by 1e9, the unit of the EOG VIIRS Boat Detection product). Fill values become null.
- **qf**: DNB SDR quality flags (`QF1_VIIRSDNBSDR`), always gridded with nearest neighbour.
- **lunar_zenith**, **satellite_zenith**, **solar_zenith**: angles in degrees, from the geolocation granule.

Each overpass gives one map per layer, named `<output>_<satellite>_<YYYYmmddTHHMMSS>_<layer>` after the UTC mid time of the overpass. The granules of one overpass that overlap the region are mosaicked first.

### Time stamps and space-time datasets

Every map gets the UTC mid time of its overpass as its time stamp (*r.timestamp*). By default the maps are also registered in one space-time raster dataset per layer, `<strds>_<layer>` (`viirs_dnb`, `viirs_lunar_zenith`, ...). An existing dataset is extended, so a long series can be imported in several runs; with **--overwrite** it is created again. The **-t** flag skips the registration.

### Metadata

*r.support* records the satellite, the pass, the bucket, the granule files and the moon illumination of the overpass (percent of the lunar disc lit), which the analysis of night lights always needs: detections of lit boats fall by about 95 % around full moon (Elvidge et al. 2018).

### Resampling

The swath is gridded with the GDAL geolocation-array transformer. **method=nearest** keeps the radiances unchanged; **method=max** keeps point sources such as boat lights when the output cells are larger than the DNB pixel; **method=average** smooths. The default resolution is 750 m; at finer resolutions the cells repeat the DNB pixels.

## NOTES

The module reads the HDF5 granules over HTTP and transfers only the datasets it needs. The datasets are compressed as a single block, so each read fetches the whole array of the granule (about 3 MB each for latitude, longitude and radiance; 15 to 20 MB per granule for the DNB alone). The **-l** flag lists overpasses without reading any array.

The NODD buckets are a near-real-time and archive service of NOAA. The default bucket template is `https://noaa-nesdis-{sat}-pds.s3.amazonaws.com` with `{sat}` replaced by `snpp`, `n20` or `n21`; the **bucket** option accepts a mirror with the same layout.

Python dependencies: numpy, h5py, fsspec with aiohttp, and the GDAL Python bindings.

Progress is reported through the GRASS percentage messages, which tools such as [MetaMonitor](https://github.com/YannChemin/MetaMonitor) pick up.

## EXAMPLES

Night radiance over Port Victoria (Seychelles) for one week, gridded at 750 m with the maximum rule, in a UTM zone 40S project:

<div id="cb2" class="sourceCode">

``` sourceCode
g.region n=9551000 s=9431000 w=276000 e=396000 res=750
r.in.viirs start=2026-08-25 end=2026-08-31 satellite=npp,j01,j02 \
  layers=dnb,lunar_zenith method=max output=syc
t.rast.list syc_dnb
```

</div>

Print the longitude/latitude bounds used for the query:

<div id="cb3" class="sourceCode">

``` sourceCode
r.in.viirs -p start=2026-08-31 end=2026-08-31
```

</div>

## REFERENCES

- Elvidge, C. D., Zhizhin, M., Baugh, K., Hsu, F.-C. (2015). Automatic boat identification system for VIIRS low light imaging data. *Remote Sensing*, 7(3), 3020-3036.
- Elvidge, C. D., Ghosh, T., Baugh, K., Zhizhin, M., Hsu, F.-C., et al. (2018). Rating the effectiveness of fishery closures with Visible Infrared Imaging Radiometer Suite boat detection data. *Frontiers in Marine Science*, 5, 132.
- NOAA Open Data Dissemination program, JPSS VIIRS SDR on AWS.

## SEE ALSO

*[i.landsat.toar](https://grass.osgeo.org/grass-stable/manuals/i.landsat.toar.html), [r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html), [r.in.ecostress](https://github.com/YannChemin/r.in.ecostress), [r.in.landsat](https://github.com/YannChemin/r.in.landsat), [r.in.sentinel](https://github.com/YannChemin/r.in.sentinel), [r.timestamp](https://grass.osgeo.org/grass-stable/manuals/r.timestamp.html), [t.register](https://grass.osgeo.org/grass-stable/manuals/t.register.html)*

## AUTHORS

Yann Chemin

<!-- source: r.in.viirs.md -->

## DESCRIPTION

*r.in.viirs* queries, downloads and imports VIIRS Day/Night Band (DNB)
granules of Suomi-NPP, NOAA-20 and NOAA-21 into the current GRASS GIS
project. The data come from the NOAA Open Data Dissemination (NODD)
buckets on Amazon Web Services, which need no account. The swath is
cropped to the current region and gridded onto it in the project
coordinate reference system, so only the region is kept, never the
granule files.

```sh
g.region n=9551000 s=9431000 w=276000 e=396000 res=750

# List the night overpasses over the region, without importing.
r.in.viirs -l start=2026-08-01 end=2026-08-31

# Import radiance and lunar zenith angle for both satellites.
r.in.viirs start=2026-08-01 end=2026-08-31 satellite=npp,j01 \
  layers=dnb,lunar_zenith method=max
```

The DNB is a panchromatic band (500-900 nm) sensitive enough to record
city lights, gas flares, fires and the lights of fishing boats at night.
Its pixels are about 742 m on a side at all scan angles.

### Finding the granules

The buckets hold about 1000 granules (85 s each) per satellite and day.
*r.in.viirs* does not open them all. The satellites are on
sun-synchronous orbits that cross the equator at about 01:30 (night,
descending) and 13:30 (day, ascending) local solar time, so the
overpass time over the region centre is predicted from its longitude.
The module then reads the G-Ring polygon (the corners of the granule) of
the granule nearest that time, which costs a few HTTP range requests
and no data, and steps along the pass or to the next orbit until a
G-Ring intersects the region. One night or day is resolved in two to six
such reads per satellite.

Dates are **local solar dates of the overpass**: with `pass=night`, the
date 2026-08-31 at 55°E gives the pass of about 01:30 local time on
31 August, which is 21:48 UTC on 30 August.

### Layers

- **dnb**: radiance in nW cm-2 sr-1 (the SDR values in W cm-2 sr-1
  multiplied by 1e9, the unit of the EOG VIIRS Boat Detection product).
  Fill values become null.
- **qf**: DNB SDR quality flags (`QF1_VIIRSDNBSDR`), always gridded with
  nearest neighbour.
- **lunar_zenith**, **satellite_zenith**, **solar_zenith**: angles in
  degrees, from the geolocation granule.

Each overpass gives one map per layer, named
`<output>_<satellite>_<YYYYmmddTHHMMSS>_<layer>` after the UTC mid time
of the overpass. The granules of one overpass that overlap the region
are mosaicked first.

### Time stamps and space-time datasets

Every map gets the UTC mid time of its overpass as its time stamp
(*r.timestamp*). By default the maps are also registered in one space-time
raster dataset per layer, `<strds>_<layer>` (`viirs_dnb`,
`viirs_lunar_zenith`, ...). An existing dataset is extended, so a long
series can be imported in several runs; with **--overwrite** it is
created again. The **-t** flag skips the registration.

### Metadata

*r.support* records the satellite, the pass, the bucket, the granule
files and the moon illumination of the overpass (percent of the lunar disc lit), which the
analysis of night lights always needs: detections of lit boats fall by
about 95 % around full moon (Elvidge et al. 2018).

### Resampling

The swath is gridded with the GDAL geolocation-array transformer.
**method=nearest** keeps the radiances unchanged; **method=max** keeps
point sources such as boat lights when the output cells are larger than
the DNB pixel; **method=average** smooths. The default resolution is
750 m; at finer resolutions the cells repeat the DNB pixels.

## NOTES

The module reads the HDF5 granules over HTTP and transfers only the
datasets it needs. The datasets are compressed as a single block, so
each read fetches the whole array of the granule (about 3 MB each for
latitude, longitude and radiance; 15 to 20 MB per granule for the DNB
alone). The **-l** flag lists overpasses without reading any array.

The NODD buckets are a near-real-time and archive service of NOAA. The
default bucket template is `https://noaa-nesdis-{sat}-pds.s3.amazonaws.com`
with `{sat}` replaced by `snpp`, `n20` or `n21`; the **bucket** option
accepts a mirror with the same layout.

Python dependencies: numpy, h5py, fsspec with aiohttp, and the GDAL
Python bindings.

Progress is reported through the GRASS percentage messages, which tools
such as [MetaMonitor](https://github.com/YannChemin/MetaMonitor) pick up.

## EXAMPLES

Night radiance over Port Victoria (Seychelles) for one week, gridded at
750 m with the maximum rule, in a UTM zone 40S project:

```sh
g.region n=9551000 s=9431000 w=276000 e=396000 res=750
r.in.viirs start=2026-08-25 end=2026-08-31 satellite=npp,j01,j02 \
  layers=dnb,lunar_zenith method=max output=syc
t.rast.list syc_dnb
```

Print the longitude/latitude bounds used for the query:

```sh
r.in.viirs -p start=2026-08-31 end=2026-08-31
```

## REFERENCES

- Elvidge, C. D., Zhizhin, M., Baugh, K., Hsu, F.-C. (2015). Automatic
  boat identification system for VIIRS low light imaging data. *Remote
  Sensing*, 7(3), 3020-3036.
- Elvidge, C. D., Ghosh, T., Baugh, K., Zhizhin, M., Hsu, F.-C., et al.
  (2018). Rating the effectiveness of fishery closures with Visible
  Infrared Imaging Radiometer Suite boat detection data. *Frontiers in
  Marine Science*, 5, 132.
- NOAA Open Data Dissemination program, JPSS VIIRS SDR on AWS.

## SEE ALSO

*[i.landsat.toar](https://grass.osgeo.org/grass-stable/manuals/i.landsat.toar.html),
[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html),
[r.in.ecostress](https://github.com/YannChemin/r.in.ecostress),
[r.in.landsat](https://github.com/YannChemin/r.in.landsat),
[r.in.sentinel](https://github.com/YannChemin/r.in.sentinel),
[r.timestamp](https://grass.osgeo.org/grass-stable/manuals/r.timestamp.html),
[t.register](https://grass.osgeo.org/grass-stable/manuals/t.register.html)*

## AUTHORS

Yann Chemin

