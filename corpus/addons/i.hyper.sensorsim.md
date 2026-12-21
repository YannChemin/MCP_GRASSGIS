# i.hyper.sensorsim

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.sensorsim`
> **Language**: make, python. Entry point: `i.hyper.sensorsim.py`.
> **Status**: local source; not necessarily published online.

Simulates an imaging spectrometer from a finer reflectance cube (spectral response, blur, aggregation, misregistration, noise, quantisation).

## Interface (from parser directives / C definitions)

Flags:

- `-n` No noise and no quantisation (deterministic degradation)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| sensor | string | yes |  |  | Sensor key in the catalogue (e.g. hyp4u1, enmap, prisma, sharjahsat2) |
| sensor_db |  | no |  |  | Sensor catalogue JSON (default: sensors.json installed with i.land) |
| gsd | double | no |  |  | Override the finest detector GSD (m); the other detectors keep their ratio to it |
| mtf | double | no |  | 0.3 | System MTF at the detector Nyquist frequency, detector sampling included (1 = no optical blur) |
| snr | string | no |  | 100 | SNR at the reference reflectance, one value or one per detector (0 = no noise) |
| snr_reference | double | no |  | 0.3 | Reflectance at which the SNR is specified |
| shot_fraction | double | no |  | 0.7 | Share of the noise variance at the reference reflectance that scales with the signal (shot noise) |
| coregistration | double | no | yes | 0,0 | Shift east,north of every detector after the first, in its own pixels |
| spectral_shift | double | no |  | 0 | Error of the true band centres against the nominal ones (nm) |
| fwhm_scale | double | no |  | 1 | Ratio of the true band FWHM to the nominal one |
| bits | integer | no |  | 12 | Quantisation depth over the full scale (0 = no quantisation) |
| full_scale | double | no |  | 1.0 | Reflectance at the top of the quantisation scale |
| seed | integer | no |  | 1 | Random seed for the noise |
| report |  | no |  |  | JSON file reporting the sensor model and per-band noise |

## Source map

- `i.hyper.sensorsim.py`: `import_deps@168`, `load_hyper_meta@185`, `input_band_axis@202`, `find_sensor_db@220`, `load_sensor@244`, `spectral_weights@314`, `optical_sigma@338`, `noise_sigma@354`, `parse_snr@366`, `integer_factor@376`, `degrade_plane@390`, `plan_sensor@430`, `output_shape@490`, `simulate@503`, `write_envi_header@599`, `main@630`
- `tests/sensorsim_test.py`: `ss@24`, `test_spectral_weights_identity_and_normalised@32`, `test_spectral_weights_broaden_by_variance_difference@42`, `test_optical_sigma@52`, `test_noise_sigma@60`, `test_degrade_plane_mean_and_nulls@68`, `test_degrade_plane_blur_keeps_constant@84`, `write_envi@90`, `test_module_end_to_end@115`

## Documentation found in the project

<!-- source: i.hyper.sensorsim.html -->

## DESCRIPTION

*i.hyper.sensorsim* turns a fine reflectance cube into the cube that an imaging spectrometer would deliver over the same ground. It applies, in this order:

1.  the **spectral response** of every sensor band (Gaussian, from the band centre and FWHM), optionally with a calibration error (**spectral_shift**, **fwhm_scale**);
2.  the **optical blur**, a Gaussian point spread function set by the system MTF at Nyquist (**mtf**);
3.  the **detector aggregation** to the ground sampling distance of each detector (a VNIR and a SWIR detector may have different GSDs);
4.  a **co-registration error** of every detector after the first (**coregistration**);
5.  **signal-dependent noise** from an SNR specification (**snr**, **snr_reference**, **shot_fraction**);
6.  **quantisation** (**bits**, **full_scale**).

The input is a 3D raster with wavelength metadata, as written by *i.hyper.import* or *i.land*. Its resolution must divide every detector GSD exactly. The sensor comes from the imaging spectrometer catalogue of *i.land* (`sensors.json`, 20-odd sensors: EnMAP, PRISMA, EMIT, AVIRIS, Tanager, CHIME and others), or from a catalogue file in the same format (**sensor_db**). The output is a 3D raster on the grid of the finest detector; the bands of a coarser detector repeat each of its pixels over the finer grid, as the products of such sensors are usually delivered.

Typical uses: degrade a drone or airborne cube to a satellite sensor before the satellite flies, turn the fine cube of *i.land* into a realistic sensor product, and test a processing or detection chain (*i.hyper.targetdetect*) against known noise and blur.

## NOTES

**Spectral response.** The input bands already integrate a response of their own FWHM. Each output band therefore applies across them a Gaussian whose variance is the difference between the output and input band variances, so that the result has the output FWHM. Sharpening is not possible: the module stops when a sensor band is narrower than the input bands it falls on, or reaches outside the input wavelength range. Input bands flagged invalid in the metadata are not used. With **spectral_shift** and **fwhm_scale** the bands respond at shifted centres or with other widths, while the output metadata keeps the nominal ones, as a sensor with a calibration error would report them.

**Optical blur.** **mtf** is the modulation transfer function of the whole system at the detector Nyquist frequency, 1/(2 GSD), the square detector pixel included. The pixel alone gives 2/pi = 0.64 there, so the optics supply the rest as a Gaussian of standard deviation sigma = sqrt(-ln(mtf / 0.64) / (2 pi^2 f^2)); with **mtf** at or above 0.64 there is no optical blur. The default 0.3 is a common design value, not the figure of any particular instrument. Null input pixels are left out by normalised convolution instead of being taken as zero; an output pixel with less than half of valid input is null.

**Noise.** At the reflectance **snr_reference** the noise standard deviation is **snr_reference**/**snr**. A share **shot_fraction** of that variance grows with the signal (photon noise), the rest is constant (dark and read noise): sd(rho) = (rho_ref/snr) sqrt(k rho/rho_ref + 1 - k). One SNR applies to all detectors, or **snr** takes one value per detector. The model works in reflectance, at the surface: it does not compute top-of-atmosphere radiance, so the noise does not follow the atmospheric path radiance or transmission, and there is no adjacency effect. The noise is drawn on each detector grid, before a coarse detector is repeated over the fine grid. **seed** makes it reproducible; **-n** removes noise and quantisation, to compare the deterministic part of two simulations.

**Co-registration.** **coregistration** shifts every detector after the first by east,north in its own pixels, before aggregation (linear interpolation at the input resolution).

**report** writes the sensor model and, per band, the true centre and FWHM and the noise level, in JSON.

## EXAMPLES

### A drone cube as EnMAP sees it

<div class="code">

    g.region raster_3d=drone_reflectance
    i.hyper.sensorsim input=drone_reflectance output=drone_enmap sensor=enmap \
      report=drone_enmap.json

</div>

The input resolution must divide 30 m; resample it first otherwise.

### A sensor model without noise, to isolate blur and sampling

<div class="code">

    i.hyper.sensorsim -n input=scene_1m output=scene_prisma_clean sensor=prisma mtf=1

</div>

### Two detectors out of register by a third of a SWIR pixel

<div class="code">

    i.hyper.sensorsim input=scene_1m output=scene_misreg sensor=enmap \
      coregistration=0.33,0 snr=150,100

</div>

### From i.land to a detection test

*i.land* writes a 1 m reference cube with the AVIRIS-NG band set at **gsd**=1; *i.hyper.sensorsim* degrades it and *i.hyper.targetdetect* scores the vehicles:

<div class="code">

    i.land output=site sensors=aviris_ng gsd=1 ...
    i.hyper.sensorsim input=site_aviris_ng output=site_enmap sensor=enmap
    i.hyper.targetdetect input=site_enmap target=paints.csv output=site_td \
      truth=site_vehicles far=10 report=site_td.json

</div>

## SEE ALSO

*[i.hyper.import](i.hyper.import.html), [i.hyper.specresamp](i.hyper.specresamp.html), [i.hyper.targetdetect](i.hyper.targetdetect.html), [i.land](i.land.html)*

## REFERENCES

- Schott, J. R. (2007). *Remote Sensing: The Image Chain Approach*, 2nd edition. Oxford University Press.

## AUTHORS

Yann Chemin

<!-- source: i.hyper.sensorsim.md -->

## DESCRIPTION

*i.hyper.sensorsim* turns a fine reflectance cube into the cube that an
imaging spectrometer would deliver over the same ground. It applies, in
this order:

1. the **spectral response** of every sensor band (Gaussian, from the
   band centre and FWHM), optionally with a calibration error
   (**spectral_shift**, **fwhm_scale**);
2. the **optical blur**, a Gaussian point spread function set by the
   system MTF at Nyquist (**mtf**);
3. the **detector aggregation** to the ground sampling distance of each
   detector (a VNIR and a SWIR detector may have different GSDs);
4. a **co-registration error** of every detector after the first
   (**coregistration**);
5. **signal-dependent noise** from an SNR specification (**snr**,
   **snr_reference**, **shot_fraction**);
6. **quantisation** (**bits**, **full_scale**).

The input is a 3D raster with wavelength metadata, as written by
*i.hyper.import* or *i.land*. Its resolution must divide every detector
GSD exactly. The sensor comes from the imaging spectrometer catalogue of
*i.land* (`sensors.json`, 20-odd sensors: EnMAP, PRISMA, EMIT, AVIRIS,
Tanager, CHIME and others), or from a catalogue file in the same format
(**sensor_db**). The output is a 3D raster on the grid of the finest
detector; the bands of a coarser detector repeat each of its pixels over
the finer grid, as the products of such sensors are usually delivered.

Typical uses: degrade a drone or airborne cube to a satellite sensor
before the satellite flies, turn the fine cube of *i.land* into a
realistic sensor product, and test a processing or detection chain
(*i.hyper.targetdetect*) against known noise and blur.

## NOTES

**Spectral response.** The input bands already integrate a response of
their own FWHM. Each output band therefore applies across them a Gaussian
whose variance is the difference between the output and input band
variances, so that the result has the output FWHM. Sharpening is not
possible: the module stops when a sensor band is narrower than the input
bands it falls on, or reaches outside the input wavelength range. Input
bands flagged invalid in the metadata are not used.
With **spectral_shift** and **fwhm_scale** the bands respond at shifted
centres or with other widths, while the output metadata keeps the nominal
ones, as a sensor with a calibration error would report them.

**Optical blur.** **mtf** is the modulation transfer function of the
whole system at the detector Nyquist frequency, 1/(2 GSD), the square
detector pixel included. The pixel alone gives 2/pi = 0.64 there, so the
optics supply the rest as a Gaussian of standard deviation
sigma = sqrt(-ln(mtf / 0.64) / (2 pi^2 f^2)); with **mtf** at or above
0.64 there is no optical blur. The default 0.3 is a common design value,
not the figure of any particular instrument. Null input pixels are left
out by normalised convolution instead of being taken as zero; an output
pixel with less than half of valid input is null.

**Noise.** At the reflectance **snr_reference** the noise standard
deviation is **snr_reference**/**snr**. A share **shot_fraction** of that
variance grows with the signal (photon noise), the rest is constant (dark
and read noise):
sd(rho) = (rho_ref/snr) sqrt(k rho/rho_ref + 1 - k). One SNR applies to
all detectors, or **snr** takes one value per detector. The model works
in reflectance, at the surface: it does not compute top-of-atmosphere
radiance, so the noise does not follow the atmospheric path radiance or
transmission, and there is no adjacency effect. The noise is drawn on
each detector grid, before a coarse detector is repeated over the fine
grid. **seed** makes it reproducible; **-n** removes noise and
quantisation, to compare the deterministic part of two simulations.

**Co-registration.** **coregistration** shifts every detector after the
first by east,north in its own pixels, before aggregation (linear
interpolation at the input resolution).

**report** writes the sensor model and, per band, the true centre and
FWHM and the noise level, in JSON.

## EXAMPLES

### A drone cube as EnMAP sees it

```sh
g.region raster_3d=drone_reflectance
i.hyper.sensorsim input=drone_reflectance output=drone_enmap sensor=enmap \
  report=drone_enmap.json
```

The input resolution must divide 30 m; resample it first otherwise.

### A sensor model without noise, to isolate blur and sampling

```sh
i.hyper.sensorsim -n input=scene_1m output=scene_prisma_clean sensor=prisma mtf=1
```

### Two detectors out of register by a third of a SWIR pixel

```sh
i.hyper.sensorsim input=scene_1m output=scene_misreg sensor=enmap \
  coregistration=0.33,0 snr=150,100
```

### From i.land to a detection test

*i.land* writes a 1 m reference cube with the AVIRIS-NG band set at
**gsd**=1; *i.hyper.sensorsim* degrades it and *i.hyper.targetdetect*
scores the vehicles:

```sh
i.land output=site sensors=aviris_ng gsd=1 ...
i.hyper.sensorsim input=site_aviris_ng output=site_enmap sensor=enmap
i.hyper.targetdetect input=site_enmap target=paints.csv output=site_td \
  truth=site_vehicles far=10 report=site_td.json
```

## SEE ALSO

*[i.hyper.import](i.hyper.import.md),
[i.hyper.specresamp](i.hyper.specresamp.md),
[i.hyper.targetdetect](i.hyper.targetdetect.md),
[i.land](i.land.md)*

## REFERENCES

- Schott, J. R. (2007). *Remote Sensing: The Image Chain Approach*,
  2nd edition. Oxford University Press.

## AUTHORS

Yann Chemin

