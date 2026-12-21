<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hyper.sensorsim*** - Simulates an imaging spectrometer from a finer reflectance cube (spectral response, blur, aggregation, misregistration, noise, quantisation).

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [simulation](keywords.html#simulation), [sensor](keywords.html#sensor), [noise](keywords.html#noise)

## SYNOPSIS

<div id="name">

**i.hyper.sensorsim**  

</div>

**i.hyper.sensorsim --help**  

<div id="synopsis">

**i.hyper.sensorsim** \[-**n**\] **input**=*name* **output**=*name* **sensor**=*string* \[**sensor_db**=*name*\] \[**gsd**=*float*\] \[**mtf**=*float*\] \[**snr**=*string*\] \[**snr_reference**=*float*\] \[**shot_fraction**=*float*\] \[**coregistration**=*float*\[,*float*,...\]\] \[**spectral_shift**=*float*\] \[**fwhm_scale**=*float*\] \[**bits**=*integer*\] \[**full_scale**=*float*\] \[**seed**=*integer*\] \[**report**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
No noise and no quantisation (deterministic degradation)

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

**input**=*name* **\[required\]**  
Input reflectance 3D raster with wavelength metadata (i.hyper.import compatible)

**output**=*name* **\[required\]**  
Output simulated sensor 3D raster

**sensor**=*string* **\[required\]**  
Sensor key in the catalogue (e.g. hyp4u1, enmap, prisma, sharjahsat2)

**sensor_db**=*name*  
Sensor catalogue JSON (default: sensors.json installed with i.land)

**gsd**=*float*  
Override the finest detector GSD (m); the other detectors keep their ratio to it

**mtf**=*float*  
System MTF at the detector Nyquist frequency, detector sampling included (1 = no optical blur)

Options: *0.0-1.0*

Default: *0.3*

**snr**=*string*  
SNR at the reference reflectance, one value or one per detector (0 = no noise)

Default: *100*

**snr_reference**=*float*  
Reflectance at which the SNR is specified

Default: *0.3*

**shot_fraction**=*float*  
Share of the noise variance at the reference reflectance that scales with the signal (shot noise)

Options: *0.0-1.0*

Default: *0.7*

**coregistration**=*float\[,*float*,...\]*  
Shift east,north of every detector after the first, in its own pixels

Default: *0,0*

**spectral_shift**=*float*  
Error of the true band centres against the nominal ones (nm)

Default: *0*

**fwhm_scale**=*float*  
Ratio of the true band FWHM to the nominal one

Default: *1*

**bits**=*integer*  
Quantisation depth over the full scale (0 = no quantisation)

Options: *0-16*

Default: *12*

**full_scale**=*float*  
Reflectance at the top of the quantisation scale

Default: *1.0*

**seed**=*integer*  
Random seed for the noise

Default: *1*

**report**=*name*  
JSON file reporting the sensor model and per-band noise

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#a-drone-cube-as-enmap-sees-it" class="toc">A drone cube as EnMAP sees it</a>
  - <a href="#a-sensor-model-without-noise,-to-isolate-blur-and-sampling" class="toc">A sensor model without noise, to isolate blur and sampling</a>
  - <a href="#two-detectors-out-of-register-by-a-third-of-a-swir-pixel" class="toc">Two detectors out of register by a third of a SWIR pixel</a>
  - <a href="#from-i.land-to-a-detection-test" class="toc">From i.land to a detection test</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hyper.sensorsim* turns a fine reflectance cube into the cube that an imaging spectrometer would deliver over the same ground. It applies, in this order:

1.  the **spectral response** of every sensor band (Gaussian, from the band centre and FWHM), optionally with a calibration error (**spectral_shift**, **fwhm_scale**);
2.  the **optical blur**, a Gaussian point spread function set by the system MTF at Nyquist (**mtf**);
3.  the **detector aggregation** to the ground sampling distance of each detector (a VNIR and a SWIR detector may have different GSDs);
4.  a **co-registration error** of every detector after the first (**coregistration**);
5.  **signal-dependent noise** from an SNR specification (**snr**, **snr_reference**, **shot_fraction**);
6.  **quantisation** (**bits**, **full_scale**).

The input is a 3D raster with wavelength metadata, as written by *i.hyper.import* or *i.land*. Its resolution must divide every detector GSD exactly. The sensor comes from the imaging spectrometer catalogue of *i.land* (`sensors.json`, 20-odd sensors: EnMAP, PRISMA, EMIT, AVIRIS, Tanager, CHIME and others), or from a catalogue file in the same format (**sensor_db**). The output is a 3D raster on the grid of the finest detector; the bands of a coarser detector repeat each of its pixels over the finer grid, as the products of such sensors are usually delivered.

Typical uses: degrade a drone or airborne cube to a satellite sensor before the satellite flies, turn the fine cube of *i.land* into a realistic sensor product, and test a processing or detection chain (*i.hyper.targetdetect*) against known noise and blur.

## <span id="notes">NOTES</span>

**Spectral response.** The input bands already integrate a response of their own FWHM. Each output band therefore applies across them a Gaussian whose variance is the difference between the output and input band variances, so that the result has the output FWHM. Sharpening is not possible: the module stops when a sensor band is narrower than the input bands it falls on, or reaches outside the input wavelength range. Input bands flagged invalid in the metadata are not used. With **spectral_shift** and **fwhm_scale** the bands respond at shifted centres or with other widths, while the output metadata keeps the nominal ones, as a sensor with a calibration error would report them.

**Optical blur.** **mtf** is the modulation transfer function of the whole system at the detector Nyquist frequency, 1/(2 GSD), the square detector pixel included. The pixel alone gives 2/pi = 0.64 there, so the optics supply the rest as a Gaussian of standard deviation sigma = sqrt(-ln(mtf / 0.64) / (2 pi^2 f^2)); with **mtf** at or above 0.64 there is no optical blur. The default 0.3 is a common design value, not the figure of any particular instrument. Null input pixels are left out by normalised convolution instead of being taken as zero; an output pixel with less than half of valid input is null.

**Noise.** At the reflectance **snr_reference** the noise standard deviation is **snr_reference**/**snr**. A share **shot_fraction** of that variance grows with the signal (photon noise), the rest is constant (dark and read noise): sd(rho) = (rho_ref/snr) sqrt(k rho/rho_ref + 1 - k). One SNR applies to all detectors, or **snr** takes one value per detector. The model works in reflectance, at the surface: it does not compute top-of-atmosphere radiance, so the noise does not follow the atmospheric path radiance or transmission, and there is no adjacency effect. The noise is drawn on each detector grid, before a coarse detector is repeated over the fine grid. **seed** makes it reproducible; **-n** removes noise and quantisation, to compare the deterministic part of two simulations.

**Co-registration.** **coregistration** shifts every detector after the first by east,north in its own pixels, before aggregation (linear interpolation at the input resolution).

**report** writes the sensor model and, per band, the true centre and FWHM and the noise level, in JSON.

## <span id="examples">EXAMPLES</span>

### <span id="a-drone-cube-as-enmap-sees-it">A drone cube as EnMAP sees it</span>

<div class="code">

    g.region raster_3d=drone_reflectance
    i.hyper.sensorsim input=drone_reflectance output=drone_enmap sensor=enmap \
      report=drone_enmap.json

</div>

The input resolution must divide 30 m; resample it first otherwise.

### <span id="a-sensor-model-without-noise,-to-isolate-blur-and-sampling">A sensor model without noise, to isolate blur and sampling</span>

<div class="code">

    i.hyper.sensorsim -n input=scene_1m output=scene_prisma_clean sensor=prisma mtf=1

</div>

### <span id="two-detectors-out-of-register-by-a-third-of-a-swir-pixel">Two detectors out of register by a third of a SWIR pixel</span>

<div class="code">

    i.hyper.sensorsim input=scene_1m output=scene_misreg sensor=enmap \
      coregistration=0.33,0 snr=150,100

</div>

### <span id="from-i.land-to-a-detection-test">From i.land to a detection test</span>

*i.land* writes a 1 m reference cube with the AVIRIS-NG band set at **gsd**=1; *i.hyper.sensorsim* degrades it and *i.hyper.targetdetect* scores the vehicles:

<div class="code">

    i.land output=site sensors=aviris_ng gsd=1 ...
    i.hyper.sensorsim input=site_aviris_ng output=site_enmap sensor=enmap
    i.hyper.targetdetect input=site_enmap target=paints.csv output=site_td \
      truth=site_vehicles far=10 report=site_td.json

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hyper.import](i.hyper.import.html), [i.hyper.specresamp](i.hyper.specresamp.html), [i.hyper.targetdetect](i.hyper.targetdetect.html), [i.land](i.land.html)*

## <span id="references">REFERENCES</span>

- Schott, J. R. (2007). *Remote Sensing: The Image Chain Approach*, 2nd edition. Oxford University Press.

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hyper.sensorsim source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.hyper.sensorsim) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.hyper.sensorsim))

Accessed: Wednesday Dec 02 18:26:06 2026

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
