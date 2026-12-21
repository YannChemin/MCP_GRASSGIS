<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1a.atmlut*** - Builds the atmospheric lookup table of a flight with libRadtran.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [atmosphere](keywords.html#atmosphere), [libRadtran](keywords.html#libRadtran), [L1a](keywords.html#L1a)

## SYNOPSIS

<div id="name">

**i.hypro.L1a.atmlut**  

</div>

**i.hypro.L1a.atmlut --help**  

<div id="synopsis">

**i.hypro.L1a.atmlut** \[-**pd**\] **angles**=*string*\[,*string*,...\] **igm**=*string*\[,*string*,...\] **navigation**=*string*\[,*string*,...\] **map_project**=*string* \[**map_mapset**=*string*\] **dem_datum**=*string* \[**input**=*name*\] \[**date**=*YYYY-MM-DD*\] \[**elevation**=*float*\] \[**sza**=*float*\] \[**saa**=*float*\] \[**rho**=*float*\[,*float*,...\]\] \[**wvc**=*float*\[,*float*,...\]\] \[**vis**=*float*\[,*float*,...\]\] \[**vza**=*float*\[,*float*,...\]\] \[**raa**=*float*\[,*float*,...\]\] \[**atmosphere**=*string*\] \[**aerosol_haze**=*integer*\] \[**aerosol_season**=*string*\] \[**uvspec**=*string*\] \[**libradtran_data**=*name*\] **output**=*name* \[**nprocs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Heights as HyPro: no ground altitude, sensor at elevation plus height above a sea-level surface

**-d**  
Print the grid and the first uvspec input, run nothing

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

**angles**=*string\[,*string*,...\]* **\[required\]**  
Base names of the angle rasters of each camera (i.hypro.L1a.angles)

**igm**=*string\[,*string*,...\]* **\[required\]**  
Base names of the IGMs of each camera, for the ground height

**navigation**=*string\[,*string*,...\]* **\[required\]**  
Navigation of each camera, in the map project, for the flight height

**map_project**=*string* **\[required\]**  
Project holding the navigation

**map_mapset**=*string*  
Mapset of the map project

Default: *PERMANENT*

**dem_datum**=*string* **\[required\]**  
Vertical datum of the DEM used for the IGMs (as i.hypro.L1a.igm)

Options: *ellipsoidal, orthometric*

**input**=*name*  
L0 or L1a cube of the flight, for its date

**date**=*YYYY-MM-DD*  
UTC acquisition date (default: from input)

**elevation**=*float*  
Ground altitude above sea level, km (default: mean IGM height, orthometric)

**sza**=*float*  
Sun zenith angle (default: mean of the flight)

**saa**=*float*  
Sun azimuth angle, recorded in the metadata (default: mean of the flight)

**rho**=*float\[,*float*,...\]*  
Surface albedo nodes

Default: *0.0,0.5,1.0*

**wvc**=*float\[,*float*,...\]*  
Water vapour column nodes, mm

Default: *5,10,15,20,25,30,40*

**vis**=*float\[,*float*,...\]*  
Visibility nodes, km

Default: *5,10,15,20,30,40,60*

**vza**=*float\[,*float*,...\]*  
View zenith nodes, degrees (default: every 5 degrees over the flight's range, plus 5)

**raa**=*float\[,*float*,...\]*  
Relative azimuth nodes, degrees (default: every 10 degrees over the flight's range, 10% margin)

**atmosphere**=*string*  
libRadtran standard atmosphere (default: mid-latitude winter, as HyPro)

Options: *afglms, afglmw, afglss, afglsw, afglt, afglus*

Default: *afglmw*

**aerosol_haze**=*integer*  
Shettle aerosol type: 1 rural, 4 maritime, 5 urban, 6 tropospheric

Options: *1, 4, 5, 6*

Default: *1*

**aerosol_season**=*string*  
Aerosol season: 1 spring-summer, 2 fall-winter (auto: from the month, as HyPro, reversed south of the equator)

Options: *auto, 1, 2*

Default: *auto*

**uvspec**=*string*  
libRadtran uvspec program

Default: *uvspec*

**libradtran_data**=*name*  
libRadtran data directory (default: searched in the usual places)

**output**=*name* **\[required\]**  
Lookup table file (float32, HyPro layout), with \<output\>.meta

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L1a.atmlut* builds the atmospheric lookup table (LUT) of a flight with the libRadtran radiative transfer program *uvspec*: the at-sensor radiance, in mW/(cm² sr µm), for every combination of

- surface albedo (**rho**),
- water vapour column (**wvc**, mm),
- visibility (**vis**, km, rural aerosol by default),
- view zenith angle (**vza**) and relative azimuth (**raa**),

at the flight's sun position, ground altitude and sensor height, on a wavelength grid of 2 nm (0.5 nm in the 940 and 1130 nm water vapour windows). The table is written to **output** (float32, dimensions RHO, WVC, VIS, VZA, RAA, WAVE) with its description in `<output>.meta`, in the format of HyPro's `_RawALT`, so that either program can read the other's tables. A table can be reused for all the flights of a day in the same area.

The flight's geometry comes from the i.hypro products in the XY sensor project, for each camera:

- **angles**: the rasters of *i.hypro.L1a.angles*. The sun position is their mean (or **sza**, **saa**). Without **vza**, the view zenith nodes run every 5 degrees from the smallest observed angle to the largest plus 5 (for the merged product), and without **raa**, the relative azimuth nodes every 10 degrees over the observed range with a 10% margin. Both grids always end at the maximum.
- **igm**: the mean IGM height is the ground height;
- **navigation**: the mean camera height, in **dem_datum**.

libRadtran takes the ground altitude above sea level (`altitude`) and the sensor height above the ground (`zout`). With an orthometric DEM the IGM height is the altitude; with an ellipsoidal one the geoid undulation of the navigation (*i.hypro.L0.navigation* **geoid**) is subtracted, or **elevation** gives it.

One *uvspec* run computes one albedo, water vapour and visibility for every view zenith and relative azimuth of the grid at once (`umu` and `phi` lists): DISORT solves the radiative transfer once and gives every viewing angle the radiance a run for that angle alone gives, bit for bit. The runs go in parallel (**nprocs**), each in its own *uvspec* process. Every finished point is written at once to `<output>.partial` and marked in `<output>.done`: if the module stops (interrupted, a *uvspec* failure, the computer shut down), running the same command again resumes with the points not yet done. The partial files are removed once the table is written. The table is divided by the square of the sun-Earth distance of the date (USGS table), which comes from **input** or **date**. The aerosol season follows the month (spring-summer from April to September, reversed south of the equator), as HyPro.

## <span id="notes">NOTES</span>

The *uvspec* input, the interpolation onto the wavelength grid and the normalisation are those of HyPro `AtmLUT.build_atm_lut`. The table equals HyPro's `_run_lut_point` (with its 2026-09-29 height fix) bit for bit on the points compared; **-p** reproduces the inputs of HyPro before that fix.

Differences from HyPro:

- **Heights**: HyPro gives no ground `altitude`, so libRadtran places the ground at sea level, and passes `zout` = elevation + height. Above sea-level terrain this puts too much air between the ground and the sensor (at Pourrieres, about 0.6 km instead of 0.12 km). **-p** reproduces HyPro's inputs.
- The view zenith and relative azimuth grids end at the observed maximum; HyPro's could stop short of it.
- The atmosphere is selectable (**atmosphere**); HyPro always uses mid-latitude winter (`afglmw`), the default here.
- **aerosol_haze** takes libRadtran's codes: 1 rural, 4 maritime, 5 urban, 6 tropospheric (a HyPro comment lists 2 for urban, which libRadtran does not accept).

The default grid of a Hourtin flight has 13965 points in 147 runs. HyPro runs *uvspec* once per point: off nadir, with a relative azimuth, one run takes one to two minutes (the azimuthal terms of DISORT), so its table takes more than a day on 8 threads.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L1a.atmlut \
        angles=hourtin_d2f4_02_vnir,hourtin_d2f4_02_swir \
        igm=hourtin_d2f4_02_vnir_igm,hourtin_d2f4_02_swir_igm \
        navigation=hourtin_d2f4_02_vnir_nav,hourtin_d2f4_02_swir_nav \
        map_project=hourtin_l93 dem_datum=orthometric \
        input=hourtin_d2f4_02_vnir_L0 output=hourtin_d2f4_02_atmlut

</div>

## <span id="references">REFERENCES</span>

- Emde C, Buras-Schnell R, Kylling A, et al. (2016). The libRadtran software package for radiative transfer calculations (version 2.0.1). Geoscientific Model Development 9: 1647–1672.

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L0.navigation](i.hypro.L0.navigation.html), [i.hypro.L1a.angles](i.hypro.L1a.angles.html), [i.hypro.L1a.igm](i.hypro.L1a.igm.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1a.atmlut source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1a.atmlut) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1a.atmlut))

Latest change: Tuesday Sep 29 12:04:00 2026 in commit: a0e670fa43d695f6a3050d7958b2a8cc15be4c90

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
