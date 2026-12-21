# i.vessel.velocity

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.vessel.velocity`
> **Language**: make, python. Entry point: `i.vessel.velocity.py`.
> **Status**: local source; not necessarily published online.

Estimates vessel speed and heading from the inter-band displacement of a multispectral push-broom image (Sentinel-2 MSI by default).

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| blue |  |  |  |  | Blue band (Sentinel-2 B02) |
| green |  |  |  |  | Green band (Sentinel-2 B03) |
| red |  |  |  |  | Red band (Sentinel-2 B04) |
| nir |  |  |  |  | Near-infrared band (Sentinel-2 B08) |
| time_lags | double | no | yes | 0,0.527,1.005,0.264 | Acquisition time of the blue, green, red and NIR bands, in seconds after the earliest (default: Sentinel-2 MSI, ESA) |
| band_order | string | no |  | nominal | reversed negates the time lags (red band first, blue band last), as on the Sentinel-2 detectors whose filter order is inverted |
| length_column |  | no |  |  | Column with the vessel length in metres (sets the measurement window; default 20 m) |
| orient_column |  | no |  |  | Column with the hull axis as a bearing from grid north, 0-180 degrees (for the axis check) |
| vx,vy | double | no | yes |  | Systematic apparent velocity to subtract, east and north components in m/s (calibration of the inter-band registration) |
| method | string | no |  | both | Position of the vessel in each band |
| sigma | double | no |  | 3 | A vessel is moving when its speed exceeds this many standard errors |
| min_speed | double | no |  | 2 | A vessel is moving only above this speed, in knots |
| spectra | string | no |  |  | Directory for the drift-corrected multispectral signatures (one .npz per vessel and spectra.csv) |
| wavelengths | double | no | yes | 492.4,559.8,664.6,832.8 | Centre wavelength of the blue, green, red and NIR bands, in nanometres |

## Source map

- `i.vessel.velocity.py`: `barycentres@201`, `fit_velocity@246`, `pair_velocity@267`, `reconstruct_signature@290`, `spectral_angle@349`, `outline_image@363`, `register@389`, `outline_shifts@412`, `wake_strips@432`, `measure@457`, `sql_value@589`, `main@597`
- `tests/i_vessel_velocity_test.py`: `scene@36`, `points@72`, `run@82`, `ds@92`, `test_fit_velocity_exact@103`, `test_moving_and_stationary@112`, `test_bias_is_subtracted@129`, `test_point_near_edge@139`, `test_wrong_number_of_lags@149`, `test_input_left_unchanged@158`, `test_speed_and_heading_sweep@169`, `test_band_order_reversed@183`, `test_outline_method@195`, `test_both_methods_agree_on_a_clean_hull@207`, `test_band_dependent_patch_on_a_still_hull@218`, `test_pair_velocity_uses_first_and_last_band@232`, `test_baseline_columns@243`, `test_spectra_written_and_hull_recovered@256`

## Documentation found in the project

<!-- source: i.vessel.velocity.html -->

## DESCRIPTION

*i.vessel.velocity* estimates the speed and heading of vessels from a single multispectral image of a push-broom sensor, by default the Sentinel-2 MSI. The MSI records each band at a slightly different time: the green band (B03) 0.527 s, the red band (B04) 1.005 s and the near-infrared band (B08) 0.264 s after the blue band (B02). The bands of a Level-2A product are orthorectified for the ground, so a static target sits at the same place in every band, while a moving vessel shifts by its velocity times the time lag (Heiselberg 2019). A vessel at 10 knots moves about 5 m, half a 10 m pixel, between B02 and B04.

For each point of the **input** vector map, usually the barycentres of detected vessels, the module:

1.  reads a small window of the four bands around the point;
2.  subtracts the local sea background (median of a ring around the hull) and locates the hull in each band in two independent ways (**method**):
    - *barycentre*: the barycentre of the bright blob, each pixel weighted by the square of its contrast so that the hull outweighs its wake, whose foam stays where it was made;
    - *outline*: the hull silhouette, a saturated map of the absolute contrast with the sea (0 below 15 % of the peak, 1 above 50 %), so that the inside of the hull is flat whatever its brightness pattern; each band's silhouette is registered on the near-infrared one by least squares, to a fraction of a pixel;
3.  fits position against acquisition time by least squares, which gives the velocity components, the standard error of the speed from the scatter of the four positions, and the heading as a bearing from grid north. With **method=both** (default), the velocity is the outline's and the barycentre is an independent check: the `agree` column says whether the two differ by less than two combined standard errors (at least 1 knot);
4.  compares the heading with the hull axis, if **orient_column** is given: a vessel under way moves along its long axis;
5.  for a moving vessel, compares the mean near-infrared brightness on a strip one to three hull lengths behind it with the same strip ahead: the wake trails behind, so a larger value behind supports the direction of the heading.

The **output** map is a copy of the input with these columns added:

| Column                             | Content                                                              |
|------------------------------------|----------------------------------------------------------------------|
| `n_bands`                          | bands in which the vessel was found (3 or 4 to measure)              |
| `snr_min`                          | lowest peak signal-to-noise ratio over the bands                     |
| `vx_ms`, `vy_ms`                   | velocity, east and north, m/s                                        |
| `speed_kn`, `speed_se_kn`          | speed and its standard error, knots                                  |
| `heading_deg`                      | heading, degrees clockwise from grid north                           |
| `axis_diff_deg`                    | angle between heading and hull axis, 0-90 degrees                    |
| `moving`                           | 1 when the speed exceeds **sigma** standard errors and **min_speed** |
| `bary_vx`, `bary_vy`, `bary_se_kn` | barycentre velocity (m/s) and speed error (knots)                    |
| `outl_vx`, `outl_vy`, `outl_se_kn` | outline velocity (m/s) and speed error (knots)                       |
| `agree`                            | 1 when barycentre and outline agree (**method=both**)                |
| `wake_behind`, `wake_ahead`        | NIR brightness behind and ahead (moving vessels)                     |
| `kin_status`                       | `ok`, `few_bands` (found in fewer than 3 bands) or `edge`            |

The measurement window holds the hull plus three hull lengths on each side; points whose window leaves the computational region are flagged `edge`. The region must match the band grid.

## NOTES

**Validate before use.** On synthetic scenes of moving hulls with wakes, the outline recovers the speed within about 8 % (7 % low on average) and the heading within a few degrees; a still hull whose superstructure is bright in the near infrared only reads 3.9 knots with the barycentre and 1.8 with the outline. On real Sentinel-2 Level-2A scenes (658 vessels off the Seychelles and the Comoros), the two methods agree for about 90 % of the vessels. Vessels at anchor give an error floor: about 5 knots with the outline and 6 with the barycentre, and for hulls of 60 m or more 4.9 against 7.5 knots, as the barycentre of a large hull is pulled by superstructure, deck and shadow that are not equally bright in every band. That floor is about three times `speed_se_kn` and is not shared by the vessels of a scene, so it is not a band registration offset that **bias** could remove. In practice, only speeds above about 12 knots, with `agree` = 1, can be read as motion; most readings above 30 knots come with `agree` = 0. The wake check does not confirm the sense of the heading at 10 m: it came out at chance on the real vessels. Calibrate on vessels of known motion (AIS) before relying on the output.

The precision of the fit itself is set by the barycentre of a hull a few pixels long: on 25-40 m vessels its standard error is typically 1-3 knots.

The time lags of the MSI vary by up to 2 % across and along the swath (Binet et al. 2022), which is small next to this precision. The registration between the bands is not: the Sentinel-2 requirement is 0.3 pixel at the 3-sigma level and ESA measures 0.07-0.22 pixel for the band pairs (Sentinel-2 Data Quality Report), and 0.2 pixel, 2 m, read as a displacement over 1 s, is about 4 knots. A systematic apparent velocity found on stationary vessels of the same orbit and satellite (for example ships at anchor) can be removed with **bias**. Registration measured on land is not a substitute: the contrast of vegetation and terrain shadows differs between the visible and near-infrared bands and shifts their apparent position.

The heading is relative to grid north; the difference from true north (the meridian convergence of the projection) is a fraction of a degree near the central meridian of a UTM zone.

**Band order depends on the detector.** The MSI focal plane is a row of twelve staggered detectors, and the order of the spectral filters is inverted between odd and even detectors (Binet et al. 2022), so the sign of every inter-band delay flips from one detector to the next. The ESA values in **time_lags** are absolute values. With the wrong sign, the speed is right but the heading is off by 180 degrees: the arrow points into the wake. On the Sentinel-2C scene of 19 February 2026 over the Maldives, every vessel with a visible wake on detector 6 showed the red band (B04) about 1 s *before* the blue band (B02); **band_order**=reversed gives their true heading. Find the detector of a vessel with the detector footprint mask (`MSK_DETFOO` of the product, or the per-detector viewing angle grids of the granule metadata `MTD_TL.xml`), and run the module once per band order. The drift-corrected chips and signatures do not depend on the band order: negating the time lags negates the velocity, and the shift of each band, velocity times time from the reference, stays the same. This sign change may also explain why the wake check came out at chance on the real vessels above, which were taken across several detectors.

Other sensors with a known inter-band delay can be used by giving their bands and **time_lags**, in the order blue, green, red, near-infrared.

## EXAMPLES

Speed and heading of the vessels detected in one Sentinel-2 scene, imported with *r.in.sentinel*:

<div id="cb1" class="sourceCode">

``` sourceCode
r.in.sentinel -o collection=sentinel-2-l2a bands=B02,B03,B04,B08 \
  start=2024-10-20 end=2024-10-21 resolution=10 output=s2
g.region raster=s2_20241020_B08

i.vessel.velocity input=vessels blue=s2_20241020_B02 green=s2_20241020_B03 \
  red=s2_20241020_B04 nir=s2_20241020_B08 output=vessels_velocity \
  length_column=length_m orient_column=orient_deg

v.db.select vessels_velocity columns=cat,speed_kn,speed_se_kn,heading_deg,moving \
  where="moving = 1"
```

</div>

## REFERENCES

- Heiselberg, H. (2019). Aircraft and ship velocity determination in Sentinel-2 multispectral images. *Sensors*, 19(13), 2873. [doi:10.3390/s19132873](https://doi.org/10.3390/s19132873)
- Binet, R., Bergsma, E., Poulain, V. (2022). Accurate Sentinel-2 inter-band time delays. *ISPRS Annals of the Photogrammetry, Remote Sensing and Spatial Information Sciences*, V-1-2022, 57-66. [doi:10.5194/isprs-annals-V-1-2022-57-2022](https://doi.org/10.5194/isprs-annals-V-1-2022-57-2022)
- ESA, Sentinel-2 MSI technical guide: MSI instrument (inter-band temporal offsets).

## SEE ALSO

*[i.landsat.toar](https://grass.osgeo.org/grass-stable/manuals/i.landsat.toar.html), [r.in.sentinel](https://github.com/YannChemin/r.in.sentinel), [v.db.select](https://grass.osgeo.org/grass-stable/manuals/v.db.select.html), [v.to.db](https://grass.osgeo.org/grass-stable/manuals/v.to.db.html)*

## AUTHORS

Yann Chemin

<!-- source: i.vessel.velocity.md -->

## DESCRIPTION

*i.vessel.velocity* estimates the speed and heading of vessels from a
single multispectral image of a push-broom sensor, by default the
Sentinel-2 MSI. The MSI records each band at a slightly different time:
the green band (B03) 0.527 s, the red band (B04) 1.005 s and the
near-infrared band (B08) 0.264 s after the blue band (B02). The bands of
a Level-2A product are orthorectified for the ground, so a static target
sits at the same place in every band, while a moving vessel shifts by its
velocity times the time lag (Heiselberg 2019). A vessel at 10 knots moves
about 5 m, half a 10 m pixel, between B02 and B04.

For each point of the **input** vector map, usually the barycentres of
detected vessels, the module:

1. reads a small window of the four bands around the point;
2. subtracts the local sea background (median of a ring around the hull)
   and locates the hull in each band in two independent ways (**method**):
   - *barycentre*: the barycentre of the bright blob, each pixel weighted
     by the square of its contrast so that the hull outweighs its wake,
     whose foam stays where it was made;
   - *outline*: the hull silhouette, a saturated map of the absolute
     contrast with the sea (0 below 15 % of the peak, 1 above 50 %), so
     that the inside of the hull is flat whatever its brightness pattern;
     each band's silhouette is registered on the near-infrared one by
     least squares, to a fraction of a pixel;
3. fits position against acquisition time by least squares, which gives
   the velocity components, the standard error of the speed from the
   scatter of the four positions, and the heading as a bearing from grid
   north. With **method=both** (default), the velocity is the outline's
   and the barycentre is an independent check: the `agree` column says
   whether the two differ by less than two combined standard errors (at
   least 1 knot);
4. compares the heading with the hull axis, if **orient_column** is given:
   a vessel under way moves along its long axis;
5. for a moving vessel, compares the mean near-infrared brightness on a
   strip one to three hull lengths behind it with the same strip ahead:
   the wake trails behind, so a larger value behind supports the direction
   of the heading.

The **output** map is a copy of the input with these columns added:

| Column | Content |
|---|---|
| `n_bands` | bands in which the vessel was found (3 or 4 to measure) |
| `snr_min` | lowest peak signal-to-noise ratio over the bands |
| `vx_ms`, `vy_ms` | velocity, east and north, m/s |
| `speed_kn`, `speed_se_kn` | speed and its standard error, knots |
| `heading_deg` | heading, degrees clockwise from grid north |
| `axis_diff_deg` | angle between heading and hull axis, 0-90 degrees |
| `moving` | 1 when the speed exceeds **sigma** standard errors and **min_speed** |
| `bary_vx`, `bary_vy`, `bary_se_kn` | barycentre velocity (m/s) and speed error (knots) |
| `outl_vx`, `outl_vy`, `outl_se_kn` | outline velocity (m/s) and speed error (knots) |
| `agree` | 1 when barycentre and outline agree (**method=both**) |
| `wake_behind`, `wake_ahead` | NIR brightness behind and ahead (moving vessels) |
| `kin_status` | `ok`, `few_bands` (found in fewer than 3 bands) or `edge` |

The measurement window holds the hull plus three hull lengths on each
side; points whose window leaves the computational region are flagged
`edge`. The region must match the band grid.

## NOTES

**Validate before use.** On synthetic scenes of moving hulls with wakes,
the outline recovers the speed within about 8 % (7 % low on average) and
the heading within a few degrees; a still hull whose superstructure is
bright in the near infrared only reads 3.9 knots with the barycentre and
1.8 with the outline. On real Sentinel-2 Level-2A scenes (658 vessels off
the Seychelles and the Comoros), the two methods agree for about 90 % of
the vessels. Vessels at anchor give an error floor: about 5 knots with
the outline and 6 with the barycentre, and for hulls of 60 m or more 4.9
against 7.5 knots, as the barycentre of a large hull is pulled by
superstructure, deck and shadow that are not equally bright in every band.
That floor is about three times `speed_se_kn` and is not shared by the
vessels of a scene, so it is not a band registration offset that **bias**
could remove. In practice, only speeds above about 12 knots, with
`agree` = 1, can be read as motion; most readings above 30 knots come
with `agree` = 0. The wake check does not confirm the sense of the
heading at 10 m: it came out at chance on the real vessels. Calibrate on
vessels of known motion (AIS) before relying on the output.

The precision of the fit itself is set by the barycentre of a hull a few
pixels long: on 25-40 m vessels its standard error is typically 1-3
knots.

The time lags of the MSI vary by up to 2 % across and along the swath
(Binet et al. 2022), which is small next to this precision. The
registration between the bands is not: the Sentinel-2 requirement is
0.3 pixel at the 3-sigma level and ESA measures 0.07-0.22 pixel for the
band pairs (Sentinel-2 Data Quality Report), and 0.2 pixel, 2 m, read as
a displacement over 1 s, is about 4 knots. A systematic apparent velocity found on stationary vessels of
the same orbit and satellite (for example ships at anchor) can be removed
with **bias**. Registration measured on land is not a substitute: the
contrast of vegetation and terrain shadows differs between the visible
and near-infrared bands and shifts their apparent position.

The heading is relative to grid north; the difference from true north
(the meridian convergence of the projection) is a fraction of a degree
near the central meridian of a UTM zone.

**Band order depends on the detector.** The MSI focal plane is a row of
twelve staggered detectors, and the order of the spectral filters is
inverted between odd and even detectors (Binet et al. 2022), so the sign
of every inter-band delay flips from one detector to the next. The ESA
values in **time_lags** are absolute values. With the wrong sign, the
speed is right but the heading is off by 180 degrees: the arrow points
into the wake. On the Sentinel-2C scene of 19 February 2026 over the
Maldives, every vessel with a visible wake on detector 6 showed the
red band (B04) about 1 s *before* the blue band (B02); **band_order**=reversed
gives their true heading. Find the detector of a vessel with the
detector footprint mask (`MSK_DETFOO` of the product, or the
per-detector viewing angle grids of the granule metadata `MTD_TL.xml`),
and run the module once per band order. The drift-corrected chips and
signatures do not depend on the band order: negating the time lags
negates the velocity, and the shift of each band, velocity times time
from the reference, stays the same. This sign change may also explain why
the wake check came out at chance on the real vessels above, which
were taken across several detectors.

Other sensors with a known inter-band delay can be used by giving their
bands and **time_lags**, in the order blue, green, red, near-infrared.

## EXAMPLES

Speed and heading of the vessels detected in one Sentinel-2 scene,
imported with *r.in.sentinel*:

```sh
r.in.sentinel -o collection=sentinel-2-l2a bands=B02,B03,B04,B08 \
  start=2024-10-20 end=2024-10-21 resolution=10 output=s2
g.region raster=s2_20241020_B08

i.vessel.velocity input=vessels blue=s2_20241020_B02 green=s2_20241020_B03 \
  red=s2_20241020_B04 nir=s2_20241020_B08 output=vessels_velocity \
  length_column=length_m orient_column=orient_deg

v.db.select vessels_velocity columns=cat,speed_kn,speed_se_kn,heading_deg,moving \
  where="moving = 1"
```

## REFERENCES

- Heiselberg, H. (2019). Aircraft and ship velocity determination in
  Sentinel-2 multispectral images. *Sensors*, 19(13), 2873.
  [doi:10.3390/s19132873](https://doi.org/10.3390/s19132873)
- Binet, R., Bergsma, E., Poulain, V. (2022). Accurate Sentinel-2
  inter-band time delays. *ISPRS Annals of the Photogrammetry, Remote
  Sensing and Spatial Information Sciences*, V-1-2022, 57-66.
  [doi:10.5194/isprs-annals-V-1-2022-57-2022](https://doi.org/10.5194/isprs-annals-V-1-2022-57-2022)
- ESA, Sentinel-2 MSI technical guide: MSI instrument (inter-band
  temporal offsets).

## SEE ALSO

*[i.landsat.toar](https://grass.osgeo.org/grass-stable/manuals/i.landsat.toar.html),
[r.in.sentinel](https://github.com/YannChemin/r.in.sentinel),
[v.db.select](https://grass.osgeo.org/grass-stable/manuals/v.db.select.html),
[v.to.db](https://grass.osgeo.org/grass-stable/manuals/v.to.db.html)*

## AUTHORS

Yann Chemin

