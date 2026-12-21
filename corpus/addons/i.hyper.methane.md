# i.hyper.methane

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.methane`
> **Language**: make, python. Entry point: `i.hyper.methane.py`.
> **Status**: local source; not necessarily published online.

Compute a methane (CH4) matched-filter enhancement map from hyperspectral SWIR bands

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input hyperspectral 3D raster map (from i.hyper.import), covering the SWIR methane absorption region |
| output |  | yes |  |  | Output methane matched-filter enhancement raster |
| absorption_wavelength | double | no |  | 2298 | Center wavelength of the CH4 absorption feature the target template is built around (nanometers) |
| left_shoulder | double | no |  | 2120 | Lower bound of the spectral window used for the matched filter (nanometers) |
| right_shoulder | double | no |  | 2400 | Upper bound of the spectral window used for the matched filter (nanometers) |
| tolerance | double | no |  | 15 | Maximum allowed distance (nanometers) between absorption_wavelength and the nearest available band |
| template_fwhm | double | no |  | 40 | Full-width-at-half-maximum (nanometers) of the synthetic Gaussian CH4 absorption template, used when absorption_spectrum is not given |
| absorption_spectrum |  | no |  |  | Optional two-column text file (wavelength_nm, absorption) with a real CH4 unit absorption spectrum, used as the target template instead of the synthetic Gaussian |
| shrinkage | double | no |  | 0.01 | Diagonal loading fraction added to the background covariance matrix for numerical stability |

## Source map

- `ch4_unit_spectrum.py`: `_load_methane_module@186`, `soft_nearest_band@197`, `extract_band_flat@206`, `to_c_float@221`, `load_libsixsv@228`, `retrieve_atmosphere@250`, `albedo_from_landsat@330`, `albedo_from_sentinel2@345`, `resolve_albedo@377`, `build_uvspec_input@394`, `run_uvspec@435`, `main@452`
- `i.hyper.methane.py`: `extract_z_slice@104`, `parse_wavelength_from_metadata@124`, `convert_wavelength_to_nm@140`, `_load_hyper_json_bands@152`, `get_all_band_wavelengths@177`, `nearest_band@205`, `select_window_bands@220`, `build_absorption_template@224`, `main@266`
- `plume_artifact_check.py`: `classify_water_sentinel2@88`, `hotspot_water_overlap@106`, `main@150`
- `plume_wind.py`: `fetch_wind@129`, `_last_value@145`, `sample_wind_at_point@155`, `plume_pixels_near_source@184`, `plume_orientation_deg@218`, `plume_direction_deg@231`, `wind_consistency@284`, `direction_agreement@297`, `ppm_m_to_kg_m2@309`, `estimate_flux@324`, `main@347`
- `testsuite/test_ch4_unit_spectrum.py`: `grass_session@46`, `run_generator@57`, `run_methane@64`, `write_swir_cube@71`, `test_generates_physically_sensible_ch4_spectrum@90`, `test_aod_anchored_to_real_vnir_band@118`, `test_fails_loudly_without_albedo@153`, `test_generated_spectrum_feeds_i_hyper_methane@170`
- `testsuite/test_i_hyper_methane.py`: `grass_session@28`, `run_module@39`, `write_hyper_json@46`, `test_matched_filter_flags_synthetic_plume@55`, `test_fails_loudly_without_wavelength_metadata@95`, `test_fails_loudly_when_no_band_within_tolerance@107`, `test_fails_loudly_with_too_few_window_bands@127`
- `testsuite/test_plume_artifact_check.py`: `grass_session@21`, `run_check@31`, `setup_rasters@38`, `test_flags_hotspot_matching_pond_boundary@57`, `test_does_not_flag_hotspot_exceeding_pond_boundary@71`, `test_fails_loudly_with_both_nir_and_swir@85`
- `testsuite/test_plume_wind.py`: `grass_session@30`, `mod@41`, `test_orientation_detects_east_west_elongation@48`, `test_orientation_detects_north_south_elongation@57`, `test_direction_resolves_sign_toward_ne@66`, `test_direction_resolves_sign_toward_sw@83`, `test_direction_none_for_symmetric_hotspot@99`, `test_direction_agreement_matches_and_mismatches@112`, `test_wind_consistency_aligned_and_perpendicular@122`, `test_flux_none_without_calibration@134`, `test_flux_positive_with_calibration@139`, `test_ppm_m_to_kg_m2_positive_and_scales_linearly@146`, `test_image_only_flag_skips_era5_and_reports_direction@153`, `test_fails_loudly_without_date_or_image_only_flag@192`

## Documentation found in the project

<!-- source: i.hyper.methane.html -->

## DESCRIPTION

*i.hyper.methane* computes a methane (CH4) matched-filter enhancement map from hyperspectral imagery imported as 3D raster maps (`raster_3d`) by [i.hyper.import](i.hyper.import.html).

The module selects all bands of the input cube whose wavelength falls within a SWIR spectral window (*left_shoulder* to *right_shoulder*, default 2120-2400 nm, bracketing the CH4 absorption doublet), then applies a background-covariance matched filter (Thorpe et al. 2013, Thompson et al. 2015) across that window:

    alpha(x) = (x - mu)^T C^-1 t / (t^T C^-1 t)

where, for each pixel's radiance vector *x* over the selected bands:

- *mu* is the scene background mean radiance spectrum,
- *C* is the background covariance matrix of (x - mu) across the scene, regularized with a diagonal loading term controlled by *shrinkage*,
- *t = -mu \* k* is the target signature, the linearized (optically-thin) radiance perturbation expected per unit methane path-concentration enhancement, built from a unit absorption-strength template *k* (peak-normalized to 1).

By default, *k* is a synthetic Gaussian centered at *absorption_wavelength* (default 2298 nm, the strongest CH4 feature in this region) with full-width-at-half-maximum *template_fwhm* (default 40 nm) -- a simplified stand-in for a real gas cross-section curve. For a more physically faithful retrieval, supply *absorption_spectrum*: a two-column text file (wavelength_nm, absorption) with a real CH4 unit absorption spectrum (e.g. derived from HITRAN, or the "unit spectrum of methane absorption" used in matched-filter literature); the module interpolates it onto the input's own band wavelengths.

*alpha* is a relative enhancement statistic: values near 0 indicate no detected CH4 signature; larger positive values indicate stronger correlation with the absorption template, consistent with elevated methane along the sensor-to-surface path.

*i.hyper.methane* is part of the **i.hyper** module family. It was built for flagging candidate methane hotspots (e.g. near oil/gas infrastructure or palm oil mill effluent ponds) in hyperspectral scenes, as a companion to the coarser-resolution, column-retrieval-based Sentinel-5P methane mapping done outside GRASS by the ALMA Energy toolset's `05_methane_hotspots` script.

## NOTES

**This module computes a matched-filter enhancement statistic, not necessarily a radiometrically calibrated ppm-m column retrieval.** Its output is directly comparable in *relative* terms across a scene (larger alpha = stronger CH4 signature), and is substantially more sensitive and robust to background surface variability than a simple two-shoulder band-depth ratio, because it exploits the full spectral window and the scene's own background covariance rather than three isolated bands. If *absorption_spectrum* supplies a unit absorption spectrum in properly scaled physical units (e.g. from a full radiative-transfer model, as used operationally by EMIT's own CH4 plume product), *alpha* approximates a ppm-m enhancement; with the default synthetic Gaussian template it should be treated as a relative ranking statistic only.

Because the retrieval whitens against the scene's own background covariance, it is more susceptible to including plume-affected pixels within the "background" mean/covariance estimate for scenes with very large or pervasive plumes; for such cases consider excluding known plume regions before running the module, or iterating (mask flagged hotspots, recompute).

The module expects the input 3D raster to carry per-band wavelength metadata, following the same convention as the rest of the *i.hyper* family (an *i.hyper.import* `hyper.json` sidecar, or **wavelength**/**unit** in each band's `r3.support` history). If no band lies within *tolerance* nanometers of *absorption_wavelength*, or if fewer than 5 bands fall within the *left_shoulder*-*right_shoulder* window, the module fails with `G_fatal_error` rather than silently proceeding with insufficient spectral coverage -- this typically means the input's SWIR coverage does not reach the CH4 absorption region near 2100-2400 nm.

## EXAMPLE

Compute a methane matched-filter enhancement from a hyperspectral cube imported by *i.hyper.import*, using the default synthetic absorption template:

<div class="code">

    i.hyper.methane input=emit_scene output=emit_ch4_mf

</div>

Using a real unit absorption spectrum and a narrower matched-filter window:

<div class="code">

    i.hyper.methane input=emit_scene output=emit_ch4_mf \
        absorption_spectrum=ch4_unit_absorption.txt \
        left_shoulder=2150 right_shoulder=2350

</div>

## SEE ALSO

[i.hyper.import](i.hyper.import.html), [i.hyper.continuum](i.hyper.continuum.html), [i.hyper.indices](i.hyper.indices.html), [r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html), [r3.support](https://grass.osgeo.org/grass-stable/manuals/r3.support.html)

## REFERENCES

- Thompson, D. R., et al. (2015). Real-time remote detection and measurement for airborne imaging spectroscopy: a case study with methane. *Atmospheric Measurement Techniques*, 8(10), 4383-4397.
- Thorpe, A. K., et al. (2013). Retrieval techniques for airborne imaging of methane concentrations using high spatial and moderate spectral resolution: application to AVIRIS. *Atmospheric Measurement Techniques*, 6(12), 3527-3546.

## AUTHORS

Created for the i.hyper module family, ALMA Energy project

<!-- source: i.hyper.methane.md -->

## DESCRIPTION

*i.hyper.methane* computes a methane (CH4) matched-filter enhancement map
from hyperspectral imagery imported as 3D raster maps (`raster_3d`) by
[i.hyper.import](i.hyper.import.html).

The module selects all bands of the input cube whose wavelength falls
within a SWIR spectral window (*left_shoulder* to *right_shoulder*,
default 2120-2400 nm, bracketing the CH4 absorption doublet), then applies
a background-covariance matched filter (Thorpe et al. 2013, Thompson et
al. 2015) across that window:

```
alpha(x) = (x - mu)^T C^-1 t / (t^T C^-1 t)
```

where, for each pixel's radiance vector *x* over the selected bands:

- *mu* is the scene background mean radiance spectrum,
- *C* is the background covariance matrix of (x - mu) across the scene,
  regularized with a diagonal loading term controlled by *shrinkage*,
- *t = -mu \* k* is the target signature, the linearized (optically-thin)
  radiance perturbation expected per unit methane path-concentration
  enhancement, built from a unit absorption-strength template *k*
  (peak-normalized to 1).

By default, *k* is a synthetic Gaussian centered at
*absorption_wavelength* (default 2298 nm, the strongest CH4 feature in
this region) with full-width-at-half-maximum *template_fwhm* (default
40 nm) -- a simplified stand-in for a real gas cross-section curve. For a
more physically faithful retrieval, supply *absorption_spectrum*: a
two-column text file (wavelength_nm, absorption) with a real CH4 unit
absorption spectrum (e.g. derived from HITRAN, or the "unit spectrum of
methane absorption" used in matched-filter literature); the module
interpolates it onto the input's own band wavelengths.

*alpha* is a relative enhancement statistic: values near 0 indicate no
detected CH4 signature; larger positive values indicate stronger
correlation with the absorption template, consistent with elevated
methane along the sensor-to-surface path.

*i.hyper.methane* is part of the **i.hyper** module family. It was built
for flagging candidate methane hotspots (e.g. near oil/gas infrastructure
or palm oil mill effluent ponds) in hyperspectral scenes, as a companion
to the coarser-resolution, column-retrieval-based Sentinel-5P methane
mapping done outside GRASS by the ALMA Energy toolset's
`05_methane_hotspots` script.

## NOTES

**This module computes a matched-filter enhancement statistic, not
necessarily a radiometrically calibrated ppm-m column retrieval.** Its
output is directly comparable in *relative* terms across a scene (larger
alpha = stronger CH4 signature), and is substantially more sensitive and
robust to background surface variability than a simple two-shoulder
band-depth ratio, because it exploits the full spectral window and the
scene's own background covariance rather than three isolated bands. If
*absorption_spectrum* supplies a unit absorption spectrum in properly
scaled physical units (e.g. from a full radiative-transfer model, as used
operationally by EMIT's own CH4 plume product), *alpha* approximates a
ppm-m enhancement; with the default synthetic Gaussian template it should
be treated as a relative ranking statistic only.

Because the retrieval whitens against the scene's own background
covariance, it is more susceptible to including plume-affected pixels
within the "background" mean/covariance estimate for scenes with very
large or pervasive plumes; for such cases consider excluding known plume
regions before running the module, or iterating (mask flagged hotspots,
recompute).

The module expects the input 3D raster to carry per-band wavelength
metadata, following the same convention as the rest of the *i.hyper*
family (an *i.hyper.import* `hyper.json` sidecar, or **wavelength**/
**unit** in each band's `r3.support` history). If no band lies within
*tolerance* nanometers of *absorption_wavelength*, or if fewer than 5
bands fall within the *left_shoulder*-*right_shoulder* window, the module
fails with `G_fatal_error` rather than silently proceeding with
insufficient spectral coverage -- this typically means the input's SWIR
coverage does not reach the CH4 absorption region near 2100-2400 nm.

## EXAMPLE

Compute a methane matched-filter enhancement from a hyperspectral cube
imported by *i.hyper.import*, using the default synthetic absorption
template:

```sh
i.hyper.methane input=emit_scene output=emit_ch4_mf
```

Using a real unit absorption spectrum and a narrower matched-filter
window:

```sh
i.hyper.methane input=emit_scene output=emit_ch4_mf \
    absorption_spectrum=ch4_unit_absorption.txt \
    left_shoulder=2150 right_shoulder=2350
```

## SEE ALSO

[i.hyper.import](i.hyper.import.html),
[i.hyper.continuum](i.hyper.continuum.html),
[i.hyper.indices](i.hyper.indices.html),
[r.mapcalc](https://grass.osgeo.org/grass-stable/manuals/r.mapcalc.html),
[r3.support](https://grass.osgeo.org/grass-stable/manuals/r3.support.html)

## REFERENCES

- Thompson, D. R., et al. (2015). Real-time remote detection and
  measurement for airborne imaging spectroscopy: a case study with
  methane. *Atmospheric Measurement Techniques*, 8(10), 4383-4397.
- Thorpe, A. K., et al. (2013). Retrieval techniques for airborne
  imaging of methane concentrations using high spatial and moderate
  spectral resolution: application to AVIRIS. *Atmospheric Measurement
  Techniques*, 6(12), 3527-3546.

## AUTHORS

Created for the i.hyper module family, ALMA Energy project

