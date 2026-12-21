# i.hyper.cloudremoval

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.cloudremoval`
> **Language**: make, python. Entry point: `i.hyper.cloudremoval.py`.
> **Status**: local source; not necessarily published online.

Removes clouds, cloud shadows, cirrus and haze from hyperspectral imagery

## Interface (from parser directives / C definitions)

Flags:

- `-p` Do not use the photon path length (water vapour, O2-A) on top-of-atmosphere input
- `-t` Do not detect thin cloud (Fmask potential cloud test)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| mask |  | no |  |  | Output bitmask raster: 1 cloud, 2 shadow, 4 water, 8 snow/ice, 16 cirrus, 32 haze, 64 filled, 128 ice-phase cloud |
| hot |  | no |  |  | Output haze optimized transform (HOT) raster, in reflectance |
| operation | string | no | yes | fill | Corrections to apply after detection, in this order |
| fill_method | string | no | yes | null | How cloud and shadow pixels are removed, tried in order; pixels left over become NULL |
| reference |  | no |  |  | Co-registered cube of another date, used by fill_method=reference |
| input_mask |  | no |  |  | Cloud mask to use instead of the spectral cloud and shadow tests (e.g. the quality map of i.hyper.atcorr -m) |
| mask_bits | integer | no |  | 3 | Bits of input_mask to use: bit 1 is cloud, bit 2 is shadow; a 0/1 mask needs bit 1 |
| quantity | string | no |  |  | Radiometric quantity of the input (default: from the i.hyper metadata) |
| input_scale | double | no |  |  | Factor turning input values into reflectance, or radiance into W/(m2 sr um) (default: from the metadata units) |
| sun_zenith | double | no |  |  | Solar zenith angle in degrees (default: from metadata or the acquisition time) |
| sun_azimuth | double | no |  |  | Solar azimuth in degrees clockwise from north (default: from metadata or the acquisition time) |
| min,max | double | no | yes | 500,4000 | Range of cloud heights above ground in metres, for the shadow projection |
| cloud_blue | double | no |  | 0.25 | Cloud if 470 nm reflectance is above this and NDVI below cloud_ndvi |
| cloud_ndvi | double | no |  | 0.2 | Maximum NDVI of a cloud pixel |
| cloud_nir | double | no |  | 0.6 | Cloud if 860 nm reflectance is above this |
| cirrus_threshold | double | no |  | 0.010 | Cirrus if 1380 nm reflectance is above this (top-of-atmosphere input only) |
| cirrus_cloud | double | no |  | 0.040 | Opaque cirrus cloud if 1380 nm reflectance is above this |
| shadow_dark | double | no |  | 0.04 | Dark-pixel threshold at 470, 660 and 860 nm for shadows |
| thin_blue | double | no |  | 0.08 | Thin cloud grows by buffer pixels only into pixels with 470 nm reflectance above this |
| wv_margin | double | no |  | 0.04 | Top-of-atmosphere input: thin cloud needs water vapour bands (940, 1130 nm) this fraction shallower than the clear ground around it |
| o2_margin | double | no |  | 0.016 | Top-of-atmosphere input without water vapour bands: thin cloud needs an O2-A band depth this much below the clear ground around it |
| haze_threshold | double | no |  | 0.02 | Haze if HOT is above this (reflectance) |
| buffer | integer | no |  | 2 | Number of pixels to grow clouds and shadows by |
| min_size | integer | no |  | 9 | Clouds and shadows smaller than this many pixels are dropped |
| max_fill | double | no |  | 30 | Maximum percentage of the scene that fill_method=spatial may fill |
| components | integer | no |  | 10 | Number of principal components used by fill_method=spatial |

## Source map

- `cloudlib.py`: `parse_datetime@113`, `solar_position@144`, `earth_sun_distance2@204`, `band_solar_irradiance@214`, `radiance_units_factor@245`, `reflectance_factors@270`, `band_index@289`, `band_mean@299`, `read_bands@319`, `remove_small_objects@344`, `shift_mask@357`, `shadow_zone@371`, `feature_depth@403`, `path_length_anomaly@414`, `local_mean@458`, `ndi@468`, `detect@474`, `binned_lower_envelope@639`, `fit_clear_line@651`, `haze_optimized_transform@681`, `whiteness@687`, `fmask_potential_cloud@694`, `angstrom_fit@717`, `haze_correction@761`, `cirrus_correction@855`, `robust_rma_fit@928`, `fill_reference@950`, `fill_spatial@992`
- `i.hyper.cloudremoval.py`: `load_module@295`, `full_name@322`, `resolve_quantity@329`, `resolve_scale@354`, `acquisition_time@371`, `region_geometry@408`, `sun_geometry@422`, `write_mask@448`, `write_hot@489`, `write_metadata@501`, `main@524`, `fill_from_reference@960`
- `tests/cloudlib_test.py`: `spectrum@17`, `scene@54`, `test_solar_position_june_solstice_noon@64`, `test_solar_position_keeps_fractions_of_a_second@73`, `test_solar_position_morning_sun_in_the_east@85`, `test_earth_sun_distance@94`, `test_band_solar_irradiance@99`, `test_radiance_units_factor@119`, `test_parse_datetime_compact_offset@127`, `test_radiance_reflectance_round_trip@132`, `test_shadow_zone_points_away_from_the_sun@140`, `test_detect_cloud_shadow_and_decoys@150`, `test_detect_cirrus_tiers@178`, `test_detect_missing_bands@194`, `test_cirrus_correction_recovers_surface@199`, `test_cirrus_correction_skips_clear_scene@221`, `test_haze_correction_reduces_haze@230`, `test_fill_reference_normalises@252`, `test_fill_reference_needs_common_pixels@269`, `test_fill_spatial_smooth_field@277`, `test_detect_thin_cloud_not_urban@294`, `toa_scene@325`, `absorb@335`, `test_detect_water_vapour_path_length@341`, `test_detect_o2a_fallback@359`, `test_no_path_test_on_surface_reflectance@374`, `test_snow_grain_separates_snow_from_ice_cloud@395`, `test_snow_grain_not_used_on_top_of_atmosphere_data@414`, `test_path_length_lifts_snow_to_ice_cloud@431`, `test_cirrus_correction_refuses_implausible_slope@447`
- `tests/i_hyper_cloudremoval_test.py`: `surface@33`, `write_cube@42`, `run@70`, `read3d@87`, `read2d@91`, `metadata@95`, `ds@109`, `cloudy@119`, `test_null_fill_mask_and_metadata@125`, `test_spatial_fill@149`, `test_reference_fill@162`, `test_radiance_round_trip@178`, `test_region_subset@206`, `test_errors@225`, `test_no_metadata@231`, `test_scaled_reflectance_refused@250`, `test_zero_fill_is_no_data@259`

## Documentation found in the project

<!-- source: i.hyper.cloudremoval.html -->

## DESCRIPTION

*i.hyper.cloudremoval* detects clouds, cloud shadows, cirrus and haze in a hyperspectral 3D raster map (`raster_3d`) of the *i.hyper* module family, corrects cirrus and haze, and removes clouds and their shadows, either by setting them to NULL or by filling them from another date or from the surrounding clear pixels.

The band wavelengths, widths, validity, radiometric quantity and units, acquisition time and sun geometry come from the map's *i.hyper* metadata (`hyper.json`), as written by [i.hyper.import](i.hyper.import.html). A map without this metadata is refused. Bands marked invalid are never used, and at filled pixels they are set to NULL.

The module works in reflectance. Top-of-atmosphere radiance (EMIT L1B, PRISMA L1, EnMAP L1B, Tanager radiance, ...) is converted with the 6SV2.1 solar spectrum (Thuillier 2003) averaged over each band's width, the Earth-Sun distance and the solar zenith; the output is written back in the units of the input. Surface reflectance (EMIT L2A, PRISMA L2D, ...) is used as it is. The radiance units are read from the metadata (`uW/cm^2/SR/nm`, `mW/(cm^2 sr um)`, `W/m^2/sr/nm`, ...); **input_scale** overrides them, and also rescales reflectance stored as integers (e.g. **input_scale**=0.0001). If the median reflectance at 860 nm is not physical, the module stops instead of misclassifying the scene.

The solar zenith and azimuth come from **sun_zenith** and **sun_azimuth**, else from the metadata, else from the acquisition time and the centre of the computational region (NOAA solar position equations). Radiance input needs the zenith and the acquisition date. Without the azimuth, cloud shadows are found from darkness alone, with a warning.

The computational region sets the extent and the resolution of the processing; the band axis is always that of the input. A large scene can thus be processed by parts. Pixels that are NULL in every valid band, or exactly 0 in every valid band (fill written by some imports outside the swath), are no data: NULL in the mask and unchanged in the output.

### Detection

Every pixel gets a bitmask (**mask** output):

| Bit | Value | Class     | Test                                                        |
|----:|------:|-----------|-------------------------------------------------------------|
|   0 |     1 | cloud     | brightness, thin cloud, opaque cirrus (below)               |
|   1 |     2 | shadow    | dark pixel inside the projected cloud shadows               |
|   2 |     4 | water     | NIR \< 0.05 and SWIR1 \< 0.03                               |
|   3 |     8 | snow/ice  | NDSI and brightness (ATCOR), 1.03 µm grain band             |
|   4 |    16 | cirrus    | 1380 nm reflectance \> **cirrus_threshold**                 |
|   5 |    32 | haze      | HOT \> **haze_threshold**                                   |
|   6 |    64 | filled    | pixel filled by **fill_method**                             |
|   7 |   128 | ice phase | cloud whose reflectance climbs steeply from 1.55 to 1.70 µm |

Bits 0 to 3 match the quality map of *i.hyper.atcorr* **-m**.

- **Cloud**: 470 nm reflectance above **cloud_blue** with NDVI below **cloud_ndvi**, or 860 nm reflectance above **cloud_nir** (Braaten et al. 2015, as *i.hyper.atcorr* **-m**), and brighter at 860 nm than at 1650 nm, which rejects bright soil and sand (ATCOR). Snow is not cloud.
- **Thin cloud** (skipped with **-t**): the potential cloud tests of Fmask (Zhu and Woodcock 2012), with the NIR \> SWIR1 test in place of Fmask's thermal test. Thin cloud grows by **buffer** pixels only into pixels whose 470 nm reflectance is above **thin_blue**, so that it takes its bright fringe and not the dark vegetation around it.
- **Photon path length** (top-of-atmosphere input; skipped with **-p**): light reflected by a cloud does not cross the air below it, so its absorption bands are shallower than those of the ground. A thin-cloud pixel must have water vapour bands (940 and 1130 nm, mean relative band depth) at least **wv_margin** shallower than the clear ground within about 25 pixels; the reference is local so that it follows the terrain. Without water vapour bands the O2-A band (762 nm) must be at least **o2_margin** shallower. Snow with a short light path is ice cloud.
- **Snow or ice cloud**: ice cloud tops absorb at 1.6 µm like snow. On surface reflectance, snow must also show the 1.03 µm ice band of its large grains (Nolin and Dozier 2000), deeper than 0.02; snow-like pixels without it are ice cloud. On top-of-atmosphere input the photon path length decides instead: the 950 nm shoulder of the grain band lies in the 940 nm water vapour band, which made the band depth about -0.7 over the clear ground of an EMIT L1B scene, so every snow pixel would have become cloud.
- **Cloud phase**: ice absorbs more than liquid water toward 1.55 µm, so the reflectance of an ice cloud climbs steeply from 1.55 to 1.70 µm (Pilewskie and Twomey 1987; Knap et al. 2002). A cloud pixel whose normalised difference of 1700 and 1550 nm exceeds 0.25 gets the ice phase bit. This is a spectral-slope index, not the liquid/ice path retrieval of Thompson et al. (2016).
- **Cirrus** (top-of-atmosphere input only): the 1380 nm water vapour band sees only high clouds (Gao et al. 1993). Above **cirrus_cloud** the cirrus is opaque and counts as cloud (ATCOR tiers).
- **Cloud shadow**: dark pixels (470, 660 and 860 nm below **shadow_dark**, or the ATCOR cloud-shadow test) within the area that the clouds shade for cloud heights in **cloud_height**, sweeping the cloud mask away from the sun.
- Objects smaller than **min_size** pixels are dropped; clouds and shadows then grow by **buffer** pixels.

**input_mask** replaces the cloud and shadow tests by an external mask: the bits **mask_bits** of its values are read as cloud (1) and shadow (2), so the quality map of *i.hyper.atcorr* **-m** can be used as it is, and a 0/1 vendor mask with **mask_bits**=1.

### Corrections

**operation** chooses the corrections, applied in this order. They change only the **output** cube; without it the module only detects.

- **cirrus** (top-of-atmosphere input only): for each band, the slope 1/Ka of the lower boundary of the scatter plot of the band against the 1380 nm reflectance is fitted, and (rho_1380 - base) / Ka is subtracted (Gao et al. 1998; Gao and Li 2017). The correction is refused if the median 1/Ka over 400-1000 nm is outside 0.5-3: the cirrus pixels then do not cover enough surface types to separate cirrus from surface.
- **haze**: the haze optimized transform (HOT, Zhang et al. 2002) is the distance of a pixel above the clear line fitted to the lower boundary of the blue-red scatter plot of clear land. Hazy pixels are split into HOT levels; in each level the haze offset is the low percentile of each band minus that of the clear land (dark-object subtraction, Liang et al. 2001). The offsets follow one Angstrom law fitted over 400-700 nm, are interpolated in HOT and subtracted. HOT mistakes bright soil for haze, so haze is only flagged and removed where NIR \> SWIR1. A flat offset (Angstrom exponent near 0) is thin cloud rather than aerosol; it is removed as ATCOR does, with a warning.
- **fill**: removes cloud and shadow pixels with the methods of **fill_method**, tried in order; pixels left over become NULL.
- **null**: set them to NULL.
- **reference**: take them from the **reference** cube, an image of another date on the same bands. Its own clouds and shadows are detected and not used. Each band is matched to the input by a robust reduced-major-axis fit (ratio of interquartile ranges, matched medians) over the pixels clear in both; least squares would flatten the filled pixels whenever the dates differ in detail. A median band correlation below 0.5 gives a warning.
- **spatial**: interpolate from the surrounding clear pixels. The scores of the first **components** principal components are interpolated by normalised convolution with a Gaussian that widens until every gap is reached, and the spectra are rebuilt from them. The fill invents data: it is refused when the gaps exceed **max_fill** percent of the scene.

The **hot** output is the HOT map, in reflectance. The output cube keeps the input's metadata, with the run in its history and the class percentages under `cloud_removal` in its extended metadata.

## NOTES

The cube within the computational region is held in memory as 32-bit floats, next to the read and write buffers and a working copy of the bands being filled. A run on 1000 x 1000 pixels of 255 bands took 90 s and peaked at 4.3 GB: count about 4 GB per million pixels at 250 bands, and process larger scenes by parts of the region.

The detection thresholds are defined on reflectance. They hold for top-of-atmosphere and for surface reflectance; the cirrus test, the cirrus correction and the path-length test need top-of-atmosphere data, since an atmospheric correction removes the signal they use.

Most tests are multispectral rules (Braaten, ATCOR, Fmask, HOT). The ones that need narrow bands are the path length (water vapour, O2-A), the 1.03 µm grain band, the cloud phase slope between 1.55 and 1.70 µm, the band-by-band cirrus correction and the spectral fills.

The thin-cloud growth bound **thin_blue**=0.08 was chosen on EMIT L2A scenes over Belgium, checked against clear dates one week apart: 79-90% of the thin-cloud pixels were found, with 0.1-1% false positives on clear land.

The path-length margins were set on EMIT radiance. On clear ground (an August scene over the UAE, mountains included) the water vapour residual had a 0.5th percentile of -3.0% and the O2-A residual -0.016. Over cirrus near Tehran 99% of the cloud pixels passed **wv_margin**=0.04, against 0.3% of the bright ground that the Fmask tests had taken for cloud. The O2-A band of EMIT is too noisy to separate them as well, so it is only the fallback.

The 1.03 µm band depth grows with the square root of the grain size: roughly 0.05 for fine snow (50 µm), 0.065 at 100 µm and 0.03 for a thick cloud of 25 µm crystals (estimates, not measurements). Over the ice-cloud tops of an EMIT L2A scene the atmospheric correction made it -0.02. The 0.02 threshold leaves doubtful cases as snow, which is not removed; no snow scene was available to check it. The cloud phase threshold 0.25 lies between the ice cloud (0.30-0.36) and the liquid clouds (0.03-0.18) of the same EMIT scenes. A thin ice cloud over the ground can stay below it.

## EXAMPLES

Mask clouds and shadows, and set them to NULL:

``` sh
i.hyper.cloudremoval input=emit_20230621 output=emit_20230621_cr mask=emit_20230621_mask
```

Only the mask and the HOT map, on a part of a large scene:

``` sh
g.region n=50.86 s=50.82 w=3.99 e=4.08 -a
i.hyper.cloudremoval input=emit_20230621 mask=cloud_mask hot=hot
```

Fill from a clear date one week earlier, and the rest by interpolation:

``` sh
i.hyper.cloudremoval input=emit_20230621 output=emit_20230621_filled \
    fill_method=reference,spatial reference=emit_20230614
```

Top-of-atmosphere radiance: correct cirrus and haze, then remove clouds:

``` sh
i.hyper.cloudremoval input=emit_l1b output=emit_l1b_cr mask=emit_l1b_mask \
    operation=cirrus,haze,fill
```

Use the quality map of *i.hyper.atcorr* instead of the cloud tests:

``` sh
i.hyper.atcorr input=emit_l1b ... -m quality=atcorr_quality
i.hyper.cloudremoval input=emit_l1b output=emit_l1b_cr input_mask=atcorr_quality mask_bits=3
```

## SEE ALSO

*[i.hyper.atcorr](i.hyper.atcorr.html), [i.hyper.import](i.hyper.import.html), [i.hyper.metadata](i.hyper.metadata.html), [i.hyper.preproc](i.hyper.preproc.html), [i.hyper.rgb](i.hyper.rgb.html), [i.landsat.qa](https://grass.osgeo.org/grass-stable/manuals/addons/i.landsat.qa.html), [i.sentinel.mask](https://grass.osgeo.org/grass-stable/manuals/addons/i.sentinel.mask.html), [r3.timestamp](https://grass.osgeo.org/grass-stable/manuals/r3.timestamp.html)*

## REFERENCES

- Braaten, J. D., Cohen, W. B., & Yang, Z. (2015). Automated cloud and cloud shadow identification in Landsat MSS imagery for temperate ecosystems. *Remote Sensing of Environment*, 169, 128-138.
- Gao, B.-C., Goetz, A. F. H., & Wiscombe, W. J. (1993). Cirrus cloud detection from Airborne Imaging Spectrometer data using the 1.38 µm water vapor band. *Geophysical Research Letters*, 20(4), 301-304.
- Gao, B.-C., Kaufman, Y. J., Han, W., & Wiscombe, W. J. (1998). Correction of thin cirrus path radiances in the 0.4-1.0 µm spectral region using the sensitive 1.375 µm cirrus detecting channel. *Journal of Geophysical Research*, 103(D24), 32169-32176.
- Gao, B.-C., & Li, R.-R. (2017). Removal of thin cirrus scattering effects in Landsat 8 OLI images using the cirrus detecting channel. *Remote Sensing*, 9(8), 834.
- Knap, W. H., Stammes, P., & Koelemeijer, R. B. A. (2002). Cloud thermodynamic-phase determination from near-infrared spectra of reflected sunlight. *Journal of the Atmospheric Sciences*, 59(1), 83-96.
- Liang, S., Fang, H., & Chen, M. (2001). Atmospheric correction of Landsat ETM+ land surface imagery. I. Methods. *IEEE Transactions on Geoscience and Remote Sensing*, 39(11), 2490-2498.
- Nolin, A. W., & Dozier, J. (2000). A hyperspectral method for remotely sensing the grain size of snow. *Remote Sensing of Environment*, 74(2), 207-216.
- Pilewskie, P., & Twomey, S. (1987). Discrimination of ice from water in clouds by optical remote sensing. *Atmospheric Research*, 21(2), 113-122.
- Richter, R. (1996). Atmospheric correction of satellite data with haze removal including a haze/clear transition region. *Computers & Geosciences*, 22(6), 675-681.
- Thuillier, G., et al. (2003). The solar spectral irradiance from 200 to 2400 nm as measured by the SOLSPEC spectrometer from the Atlas and Eureca missions. *Solar Physics*, 214, 1-22.
- Thompson, D. R., McCubbin, I., Gao, B.-C., et al. (2016). Measuring cloud thermodynamic phase with shortwave infrared imaging spectroscopy. *Journal of Geophysical Research: Atmospheres*, 121(15), 9174-9190.
- Zhang, Y., Guindon, B., & Cihlar, J. (2002). An image transform to characterize and compensate for spatial variations in thin cloud contamination of Landsat images. *Remote Sensing of Environment*, 82, 173-187.
- Zhu, Z., & Woodcock, C. E. (2012). Object-based cloud and cloud shadow detection in Landsat imagery. *Remote Sensing of Environment*, 118, 83-94.

## AUTHORS

Yann Chemin. The algorithms were implemented with AI assistance (Claude Code) and tested on synthetic scenes and on EMIT L1B and L2A scenes.

<!-- source: i.hyper.cloudremoval.md -->

## DESCRIPTION

*i.hyper.cloudremoval* detects clouds, cloud shadows, cirrus and haze in a
hyperspectral 3D raster map (`raster_3d`) of the *i.hyper* module family,
corrects cirrus and haze, and removes clouds and their shadows, either by
setting them to NULL or by filling them from another date or from the
surrounding clear pixels.

The band wavelengths, widths, validity, radiometric quantity and units,
acquisition time and sun geometry come from the map's *i.hyper* metadata
(`hyper.json`), as written by [i.hyper.import](i.hyper.import.md). A map
without this metadata is refused. Bands marked invalid are never used, and
at filled pixels they are set to NULL.

The module works in reflectance. Top-of-atmosphere radiance (EMIT L1B,
PRISMA L1, EnMAP L1B, Tanager radiance, ...) is converted with the 6SV2.1
solar spectrum (Thuillier 2003) averaged over each band's width, the
Earth-Sun distance and the solar zenith; the output is written back in the
units of the input. Surface reflectance (EMIT L2A, PRISMA L2D, ...) is used
as it is. The radiance units are read from the metadata
(`uW/cm^2/SR/nm`, `mW/(cm^2 sr um)`, `W/m^2/sr/nm`, ...); **input_scale**
overrides them, and also rescales reflectance stored as integers (e.g.
**input_scale**=0.0001). If the median reflectance at 860 nm is not
physical, the module stops instead of misclassifying the scene.

The solar zenith and azimuth come from **sun_zenith** and **sun_azimuth**,
else from the metadata, else from the acquisition time and the centre of
the computational region (NOAA solar position equations). Radiance input
needs the zenith and the acquisition date. Without the azimuth, cloud
shadows are found from darkness alone, with a warning.

The computational region sets the extent and the resolution of the
processing; the band axis is always that of the input. A large scene can
thus be processed by parts. Pixels that are NULL in every valid band, or
exactly 0 in every valid band (fill written by some imports outside the
swath), are no data: NULL in the mask and unchanged in the output.

### Detection

Every pixel gets a bitmask (**mask** output):

| Bit | Value | Class | Test |
|----:|------:|-------|------|
| 0 | 1 | cloud | brightness, thin cloud, opaque cirrus (below) |
| 1 | 2 | shadow | dark pixel inside the projected cloud shadows |
| 2 | 4 | water | NIR < 0.05 and SWIR1 < 0.03 |
| 3 | 8 | snow/ice | NDSI and brightness (ATCOR), 1.03 µm grain band |
| 4 | 16 | cirrus | 1380 nm reflectance > **cirrus_threshold** |
| 5 | 32 | haze | HOT > **haze_threshold** |
| 6 | 64 | filled | pixel filled by **fill_method** |
| 7 | 128 | ice phase | cloud whose reflectance climbs steeply from 1.55 to 1.70 µm |

Bits 0 to 3 match the quality map of *i.hyper.atcorr* **-m**.

- **Cloud**: 470 nm reflectance above **cloud_blue** with NDVI below
  **cloud_ndvi**, or 860 nm reflectance above **cloud_nir** (Braaten et
  al. 2015, as *i.hyper.atcorr* **-m**), and brighter at 860 nm than at
  1650 nm, which rejects bright soil and sand (ATCOR). Snow is not cloud.
- **Thin cloud** (skipped with **-t**): the potential cloud tests of Fmask
  (Zhu and Woodcock 2012), with the NIR > SWIR1 test in place of Fmask's
  thermal test. Thin cloud grows by **buffer** pixels only into pixels
  whose 470 nm reflectance is above **thin_blue**, so that it takes its
  bright fringe and not the dark vegetation around it.
- **Photon path length** (top-of-atmosphere input; skipped with **-p**):
  light reflected by a cloud does not cross the air below it, so its
  absorption bands are shallower than those of the ground. A thin-cloud
  pixel must have water vapour bands (940 and 1130 nm, mean relative band
  depth) at least **wv_margin** shallower than the clear ground within
  about 25 pixels; the reference is local so that it follows the terrain.
  Without water vapour bands the O2-A band (762 nm) must be at least
  **o2_margin** shallower. Snow with a short light path is ice cloud.
- **Snow or ice cloud**: ice cloud tops absorb at 1.6 µm like snow. On
  surface reflectance, snow must also show the 1.03 µm ice band of its
  large grains (Nolin and Dozier 2000), deeper than 0.02; snow-like pixels
  without it are ice cloud. On top-of-atmosphere input the photon path
  length decides instead: the 950 nm shoulder of the grain band lies in
  the 940 nm water vapour band, which made the band depth about -0.7 over
  the clear ground of an EMIT L1B scene, so every snow pixel would have
  become cloud.
- **Cloud phase**: ice absorbs more than liquid water toward 1.55 µm, so
  the reflectance of an ice cloud climbs steeply from 1.55 to 1.70 µm
  (Pilewskie and Twomey 1987; Knap et al. 2002). A cloud pixel whose
  normalised difference of 1700 and 1550 nm exceeds 0.25 gets the ice
  phase bit. This is a spectral-slope index, not the liquid/ice path
  retrieval of Thompson et al. (2016).
- **Cirrus** (top-of-atmosphere input only): the 1380 nm water vapour band
  sees only high clouds (Gao et al. 1993). Above **cirrus_cloud** the
  cirrus is opaque and counts as cloud (ATCOR tiers).
- **Cloud shadow**: dark pixels (470, 660 and 860 nm below
  **shadow_dark**, or the ATCOR cloud-shadow test) within the area that
  the clouds shade for cloud heights in **cloud_height**, sweeping the
  cloud mask away from the sun.
- Objects smaller than **min_size** pixels are dropped; clouds and
  shadows then grow by **buffer** pixels.

**input_mask** replaces the cloud and shadow tests by an external mask:
the bits **mask_bits** of its values are read as cloud (1) and shadow (2),
so the quality map of *i.hyper.atcorr* **-m** can be used as it is, and a
0/1 vendor mask with **mask_bits**=1.

### Corrections

**operation** chooses the corrections, applied in this order. They change
only the **output** cube; without it the module only detects.

- **cirrus** (top-of-atmosphere input only): for each band, the slope 1/Ka
  of the lower boundary of the scatter plot of the band against the
  1380 nm reflectance is fitted, and (rho_1380 - base) / Ka is subtracted
  (Gao et al. 1998; Gao and Li 2017). The correction is refused if the
  median 1/Ka over 400-1000 nm is outside 0.5-3: the cirrus pixels then
  do not cover enough surface types to separate cirrus from surface.
- **haze**: the haze optimized transform (HOT, Zhang et al. 2002) is the
  distance of a pixel above the clear line fitted to the lower boundary of
  the blue-red scatter plot of clear land. Hazy pixels are split into HOT
  levels; in each level the haze offset is the low percentile of each band
  minus that of the clear land (dark-object subtraction, Liang et al.
  2001). The offsets follow one Angstrom law fitted over 400-700 nm, are
  interpolated in HOT and subtracted. HOT mistakes bright soil for haze,
  so haze is only flagged and removed where NIR > SWIR1. A flat offset
  (Angstrom exponent near 0) is thin cloud rather than aerosol; it is
  removed as ATCOR does, with a warning.
- **fill**: removes cloud and shadow pixels with the methods of
  **fill_method**, tried in order; pixels left over become NULL.
  - **null**: set them to NULL.
  - **reference**: take them from the **reference** cube, an image of
    another date on the same bands. Its own clouds and shadows are
    detected and not used. Each band is matched to the input by a robust
    reduced-major-axis fit (ratio of interquartile ranges, matched
    medians) over the pixels clear in both; least squares would flatten
    the filled pixels whenever the dates differ in detail. A median band
    correlation below 0.5 gives a warning.
  - **spatial**: interpolate from the surrounding clear pixels. The scores
    of the first **components** principal components are interpolated by
    normalised convolution with a Gaussian that widens until every gap is
    reached, and the spectra are rebuilt from them. The fill invents data:
    it is refused when the gaps exceed **max_fill** percent of the scene.

The **hot** output is the HOT map, in reflectance. The output cube keeps
the input's metadata, with the run in its history and the class
percentages under `cloud_removal` in its extended metadata.

## NOTES

The cube within the computational region is held in memory as 32-bit
floats, next to the read and write buffers and a working copy of the
bands being filled. A run on 1000 x 1000 pixels of 255 bands took 90 s
and peaked at 4.3 GB: count about 4 GB per million pixels at 250 bands,
and process larger scenes by parts of the region.

The detection thresholds are defined on reflectance. They hold for
top-of-atmosphere and for surface reflectance; the cirrus test, the
cirrus correction and the path-length test need top-of-atmosphere data,
since an atmospheric correction removes the signal they use.

Most tests are multispectral rules (Braaten, ATCOR, Fmask, HOT). The ones
that need narrow bands are the path length (water vapour, O2-A), the
1.03 µm grain band, the cloud phase slope between 1.55 and 1.70 µm, the
band-by-band cirrus correction and the spectral fills.

The thin-cloud growth bound **thin_blue**=0.08 was chosen on EMIT L2A
scenes over Belgium, checked against clear dates one week apart: 79-90%
of the thin-cloud pixels were found, with 0.1-1% false positives on clear
land.

The path-length margins were set on EMIT radiance. On clear ground (an
August scene over the UAE, mountains included) the water vapour residual
had a 0.5th percentile of -3.0% and the O2-A residual -0.016. Over cirrus
near Tehran 99% of the cloud pixels passed **wv_margin**=0.04, against
0.3% of the bright ground that the Fmask tests had taken for cloud. The
O2-A band of EMIT is too noisy to separate them as well, so it is only
the fallback.

The 1.03 µm band depth grows with the square root of the grain size:
roughly 0.05 for fine snow (50 µm), 0.065 at 100 µm and 0.03 for a thick
cloud of 25 µm crystals (estimates, not measurements). Over the ice-cloud
tops of an EMIT L2A scene the atmospheric correction made it -0.02. The
0.02 threshold leaves doubtful cases as snow, which is not removed; no
snow scene was available to check it. The cloud phase threshold 0.25 lies
between the ice cloud (0.30-0.36) and the liquid clouds (0.03-0.18) of
the same EMIT scenes. A thin ice cloud over the ground can stay below it.

## EXAMPLES

Mask clouds and shadows, and set them to NULL:

```sh
i.hyper.cloudremoval input=emit_20230621 output=emit_20230621_cr mask=emit_20230621_mask
```

Only the mask and the HOT map, on a part of a large scene:

```sh
g.region n=50.86 s=50.82 w=3.99 e=4.08 -a
i.hyper.cloudremoval input=emit_20230621 mask=cloud_mask hot=hot
```

Fill from a clear date one week earlier, and the rest by interpolation:

```sh
i.hyper.cloudremoval input=emit_20230621 output=emit_20230621_filled \
    fill_method=reference,spatial reference=emit_20230614
```

Top-of-atmosphere radiance: correct cirrus and haze, then remove clouds:

```sh
i.hyper.cloudremoval input=emit_l1b output=emit_l1b_cr mask=emit_l1b_mask \
    operation=cirrus,haze,fill
```

Use the quality map of *i.hyper.atcorr* instead of the cloud tests:

```sh
i.hyper.atcorr input=emit_l1b ... -m quality=atcorr_quality
i.hyper.cloudremoval input=emit_l1b output=emit_l1b_cr input_mask=atcorr_quality mask_bits=3
```

## SEE ALSO

*[i.hyper.atcorr](i.hyper.atcorr.md),
[i.hyper.import](i.hyper.import.md),
[i.hyper.metadata](i.hyper.metadata.md),
[i.hyper.preproc](i.hyper.preproc.md),
[i.hyper.rgb](i.hyper.rgb.md),
[i.landsat.qa](https://grass.osgeo.org/grass-stable/manuals/addons/i.landsat.qa.html),
[i.sentinel.mask](https://grass.osgeo.org/grass-stable/manuals/addons/i.sentinel.mask.html),
[r3.timestamp](https://grass.osgeo.org/grass-stable/manuals/r3.timestamp.html)*

## REFERENCES

- Braaten, J. D., Cohen, W. B., & Yang, Z. (2015). Automated cloud and
  cloud shadow identification in Landsat MSS imagery for temperate
  ecosystems. *Remote Sensing of Environment*, 169, 128-138.
- Gao, B.-C., Goetz, A. F. H., & Wiscombe, W. J. (1993). Cirrus cloud
  detection from Airborne Imaging Spectrometer data using the 1.38 µm
  water vapor band. *Geophysical Research Letters*, 20(4), 301-304.
- Gao, B.-C., Kaufman, Y. J., Han, W., & Wiscombe, W. J. (1998).
  Correction of thin cirrus path radiances in the 0.4-1.0 µm spectral
  region using the sensitive 1.375 µm cirrus detecting channel. *Journal
  of Geophysical Research*, 103(D24), 32169-32176.
- Gao, B.-C., & Li, R.-R. (2017). Removal of thin cirrus scattering
  effects in Landsat 8 OLI images using the cirrus detecting channel.
  *Remote Sensing*, 9(8), 834.
- Knap, W. H., Stammes, P., & Koelemeijer, R. B. A. (2002). Cloud
  thermodynamic-phase determination from near-infrared spectra of
  reflected sunlight. *Journal of the Atmospheric Sciences*, 59(1), 83-96.
- Liang, S., Fang, H., & Chen, M. (2001). Atmospheric correction of
  Landsat ETM+ land surface imagery. I. Methods. *IEEE Transactions on
  Geoscience and Remote Sensing*, 39(11), 2490-2498.
- Nolin, A. W., & Dozier, J. (2000). A hyperspectral method for remotely
  sensing the grain size of snow. *Remote Sensing of Environment*, 74(2),
  207-216.
- Pilewskie, P., & Twomey, S. (1987). Discrimination of ice from water in
  clouds by optical remote sensing. *Atmospheric Research*, 21(2),
  113-122.
- Richter, R. (1996). Atmospheric correction of satellite data with haze
  removal including a haze/clear transition region. *Computers &
  Geosciences*, 22(6), 675-681.
- Thuillier, G., et al. (2003). The solar spectral irradiance from 200 to
  2400 nm as measured by the SOLSPEC spectrometer from the Atlas and
  Eureca missions. *Solar Physics*, 214, 1-22.
- Thompson, D. R., McCubbin, I., Gao, B.-C., et al. (2016). Measuring
  cloud thermodynamic phase with shortwave infrared imaging spectroscopy.
  *Journal of Geophysical Research: Atmospheres*, 121(15), 9174-9190.
- Zhang, Y., Guindon, B., & Cihlar, J. (2002). An image transform to
  characterize and compensate for spatial variations in thin cloud
  contamination of Landsat images. *Remote Sensing of Environment*, 82,
  173-187.
- Zhu, Z., & Woodcock, C. E. (2012). Object-based cloud and cloud shadow
  detection in Landsat imagery. *Remote Sensing of Environment*, 118,
  83-94.

## AUTHORS

Yann Chemin. The algorithms were implemented with AI assistance (Claude
Code) and tested on synthetic scenes and on EMIT L1B and L2A scenes.

