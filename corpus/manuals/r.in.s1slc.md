<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.s1slc*** - Imports Sentinel-1 SLC (Single Look Complex) SAFE products in radar geometry.

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [imagery](keywords.html#imagery), [SAR](keywords.html#SAR), [radar](keywords.html#radar), [Sentinel-1](keywords.html#Sentinel-1), [SLC](keywords.html#SLC), [TOPS](keywords.html#TOPS), [metadata](keywords.html#metadata)

## SYNOPSIS

<div id="name">

**r.in.s1slc**  

</div>

**r.in.s1slc --help**  

<div id="synopsis">

**r.in.s1slc** \[-**bnl**\] **input**=*name* **output**=*basename* \[**swath**=*string*\[,*string*,...\]\] \[**polarization**=*string*\[,*string*,...\]\] \[**bursts**=*range*\[,*range*,...\]\] \[**bbox**=*west,south,east,north*\[,*west,south,east,north*,...\]\] \[**measure**=*string*\[,*string*,...\]\] \[**calibration**=*string*\] \[**geometry**=*string*\[,*string*,...\]\] \[**target**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-b**  
Keep bursts separate (do not deburst)

Writes one map per burst with the full burst line count

**-n**  
Remove thermal noise

Subtracts the annotated noise power; not defined for the complex and phase measures

**-l**  
List sub-swaths and bursts with their footprints and exit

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
Sentinel-1 SLC product

SAFE product as .zip archive, .SAFE directory or its manifest.safe file

**output**=*basename* **\[required\]**  
Name prefix for output raster maps and imagery groups

**swath**=*string\[,*string*,...\]*  
Sub-swaths to import

Default: all sub-swaths present in the product

Options: *IW1, IW2, IW3, EW1, EW2, EW3, EW4, EW5, S1, S2, S3, S4, S5, S6*

**polarization**=*string\[,*string*,...\]*  
Polarizations to import

Default: all polarizations present in the product

Options: *VV, VH, HH, HV*

**bursts**=*range\[,*range*,...\]*  
Bursts to import (1-based indices or ranges, e.g. 3-5)

Applied to each selected sub-swath

**bbox**=*west,south,east,north\[,*west,south,east,north*,...\]*  
Import only bursts intersecting this WGS84 longitude/latitude box

Burst footprints come from the annotation geolocation grid

**measure**=*string\[,*string*,...\]*  
Quantities to write for each sub-swath and polarization

complex writes two maps (\_i, \_q)

Options: *complex, amplitude, intensity, db, phase*

Default: *complex*

**complex**: In-phase and quadrature components (maps \_i and \_q)

**amplitude**: Amplitude \|z\|

**intensity**: Intensity \|z\|^2 (linear power)

**db**: Intensity in decibels 10\*log10(\|z\|^2)

**phase**: Interferometric phase atan2(q, i) in radians

**calibration**=*string*  
Radiometric calibration applied to the measures

Uses the calibration LUT of the product (ESA S1-TN-MDA-52-7448)

Options: *none, sigma0, beta0, gamma0*

Default: *none*

**none**: Digital numbers

**sigma0**: Sigma nought

**beta0**: Beta nought

**gamma0**: Gamma (ellipsoid)

**geometry**=*string\[,*string*,...\]*  
Geolocation layers to write in radar geometry

Bilinear interpolation of the annotation geolocation grid

Options: *latitude, longitude, height, incidence_angle, elevation_angle*

**target**=*name*  
Name of the target project for the ground control points

GCPs are reprojected to its CRS and it becomes the imagery group target (default: GCPs in WGS84 longitude/latitude, no target)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#processing" class="toc">Processing</a>
  - <a href="#output-naming" class="toc">Output naming</a>
  - <a href="#imagery-groups-and-geocoding" class="toc">Imagery groups and geocoding</a>
  - <a href="#metadata" class="toc">Metadata</a>
  - <a href="#interferometry" class="toc">Interferometry</a>
  - <a href="#subsetting" class="toc">Subsetting</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## DESCRIPTION

*r.in.s1slc* imports Sentinel-1 TOPS (IW, EW) **Single Look Complex (SLC)** products in their native radar geometry (azimuth lines × slant-range samples). The product can be given as the downloaded `.zip` archive (read in place, without extraction), as the `.SAFE` directory or as its `manifest.safe` file.

For every selected sub-swath and polarization the module can:

- **deburst** the TOPS bursts into one continuous image (default), or keep every burst as its own map (**-b** flag);
- write the complex signal (**measure=complex**, maps `_i` and `_q`), the amplitude, the intensity, the intensity in decibels or the phase;
- apply the **radiometric calibration** of the product (**calibration=sigma0\|beta0\|gamma0**);
- remove the **thermal noise** (**-n** flag) from the power measures;
- write **geolocation layers** (latitude, longitude, height, incidence and elevation angles) interpolated from the annotation geolocation grid;
- store **ground control points** in an imagery group for *i.rectify*;
- import the **product metadata** (see below).

Radar geometry has no map projection: the current project must be unprojected (XY). Create one with `grass -c XY <path_to_project> -e`. The module fails otherwise.

### Processing

The algorithms follow ESA SNAP (microwave toolbox), so that results can be compared with a SNAP *TOPSAR-Split → Calibration → TOPSAR-Deburst* chain:

- **Debursting** (*TOPSAR-Deburst*): output lines are sampled every azimuth time interval from the first valid line of the first burst to the last valid line of the last burst. In the overlap of two bursts a line is taken from the earlier burst up to the middle of the overlap and from the later burst after it; lines are nearest neighbours (no resampling), so the complex values are the original ones. Samples outside the annotated valid range of each line (`firstValidSample`, `lastValidSample`) are null.
- **Calibration**: `value / A` for the complex components and amplitude, `|DN|² / A²` for the intensity, where `A` is the sigmaNought, betaNought or gamma calibration vector, interpolated bilinearly in range (pixel) and azimuth time. The azimuth time used is the true zero-Doppler time of the source line in its burst.
- **Thermal noise removal**: the noise power `N` is the product of the range noise vector of the burst (the one closest in time to the burst start, as SNAP does) and the azimuth noise vector (IPF ≥ 2.9), both linearly interpolated. `|DN|² − N` is clipped at 0 before calibration. It is not defined for the complex and phase measures, which are refused.

### Output naming

Maps are named `{output}_{swath}_{pol}_{measure}`, e.g. `s1_iw2_vv_i`, `s1_iw2_vv_q`, `s1_iw2_vv_intensity`. With the **-b** flag a burst tag is added: `s1_iw2_vv_b04_i`. Geolocation layers do not depend on the polarization: `s1_iw2_latitude`, `s1_iw2_b04_latitude`.

Uncalibrated complex components are integer maps (CELL) holding the original 16-bit digital numbers; all other outputs are FCELL.

Each map covers `0..cols` east and `0..rows` north, one cell per sample and line (like *r.in.gdal* for non-georeferenced data): use `g.region raster=<map>` before working with it.

### Imagery groups and geocoding

One imagery group `{output}_{swath}_{pol}` (plus the burst tag with **-b**) is created for each image, containing its maps and the geolocation layers of the sub-swath. Its `POINTS` file holds ground control points taken from the annotation geolocation grid, mapped to the output lines through their azimuth time: image coordinates are cell centres, target coordinates are WGS84 longitude/latitude, or the CRS of the **target** project, which then also becomes the group target (see *i.target*). *i.rectify* can then geocode the maps; the thin plate spline method (**-t**) follows the grid best.

The geolocation grid is given on the ellipsoid plus the annotated terrain height; in relief, terrain correction with a DEM is needed for accurate geocoding.

### Metadata

Product metadata are imported with every map:

- title, units, source (product and measurement file), description and semantic label (e.g. `S1_VV_I`, `S1_VV_INTENSITY`, `S1_latitude`) with *r.support*;
- the azimuth time span of the image as timestamp (*r.timestamp*), in whole seconds;
- the command history;
- a JSON file `$MAPSET/cell_misc/<map>/description.json` with the manifest information (mission, absolute and relative orbit, pass, IPF version, footprint...), the sub-swath annotation (radar frequency, wavelength, range sampling rate, PRF, slant range time, pixel spacings, azimuth time interval, burst list with burst IDs, times and valid samples, orbit state vectors, Doppler centroid and azimuth FM rate polynomials, processing information, geolocation grid), the output raster geometry (first line azimuth time, source lines, bursts, debursting, and the `segments` giving the burst and burst line of every row) and the measure, calibration and noise settings.

These are the parameters needed by downstream processing such as coregistration and interferometry.

### Interferometry

For interferometric processing import the complex signal of each acquisition with the **-b** flag. Every burst is then kept whole, including the lines it shares with its neighbours: *i.sar.coregistration* needs both bursts of each overlap to refine the azimuth coregistration by enhanced spectral diversity (ESD). Debursted images can still be coregistered, from the orbits alone.

### Subsetting

A full IW SLC product holds three sub-swaths of nine bursts each, about 1.2 GB per sub-swath and polarization. Use **swath**, **polarization** and either **bursts** (1-based indices or ranges) or **bbox** (bursts intersecting a longitude/latitude box) to import only the area of interest. The **-l** flag lists the bursts of each sub-swath with their burst ID, azimuth time and footprint, and exits. A **bursts** index beyond the number of bursts of a selected sub-swath is an error.

## NOTES

Merging the sub-swaths (*TOPSAR-Merge*) is not done: each sub-swath has its own slant range origin and is written separately.

The module requires the GDAL Python bindings and NumPy.

## EXAMPLES

List the bursts of a product:

<div id="cb1" class="sourceCode">

``` sourceCode
r.in.s1slc -l input=S1A_IW_SLC__1SDV_20230112T142507_20230112T142534_046752_059AD8_A55D.zip
```

</div>

Import the debursted complex signal of the bursts over Sharjah (UAE) from the IW2 VV image, with latitude and longitude layers:

<div id="cb2" class="sourceCode">

``` sourceCode
grass -c XY $HOME/grassdata/s1slc_sharjah -e
grass $HOME/grassdata/s1slc_sharjah/PERMANENT --exec \
    r.in.s1slc input=S1A_IW_SLC__1SDV_20230112T142507_20230112T142534_046752_059AD8_A55D.zip \
        output=s1_20230112 swath=IW2 polarization=VV bbox=55.35,25.25,55.50,25.40 \
        measure=complex geometry=latitude,longitude
```

</div>

Calibrated, noise-free sigma0 in dB of burst 5 of each sub-swath:

<div id="cb3" class="sourceCode">

``` sourceCode
r.in.s1slc -n -b input=S1A_IW_SLC__1SDV_20230112T142507_20230112T142534_046752_059AD8_A55D.zip \
    output=s1 bursts=5 measure=db calibration=sigma0
```

</div>

Geocode the result into a UTM project with the GCPs:

<div id="cb4" class="sourceCode">

``` sourceCode
r.in.s1slc input=... output=s1 swath=IW2 bursts=4-6 measure=db \
    calibration=sigma0 target=sharjah_utm40n
i.rectify -t group=s1_iw2_vv extension=_utm resolution=10
```

</div>

Import the same bursts of two acquisitions, burst by burst, for interferometry with *i.sar.coregistration* and *i.sar.interferometry*:

<div id="cb5" class="sourceCode">

``` sourceCode
r.in.s1slc -b input=S1A_IW_SLC__1SDV_20230112T142507_20230112T142534_046752_059AD8_A55D.zip \
    output=s1_20230112 swath=IW2 polarization=VV bbox=55.35,25.25,55.50,25.40
r.in.s1slc -b input=S1A_IW_SLC__1SDV_20230124T...zip \
    output=s1_20230124 swath=IW2 polarization=VV bbox=55.35,25.25,55.50,25.40
```

</div>

## REFERENCES

- ESA, *Sentinel-1 Product Specification*, S1-RS-MDA-52-7441.
- ESA, *Radiometric Calibration of S-1 Level-1 Products Generated by the S-1 IPF*, ESA-EOPG-CSCOP-TN-0002.
- ESA, *Thermal Denoising of Products Generated by the S-1 IPF*, MPC-0392.
- ESA SNAP microwave toolbox: <https://github.com/senbox-org/microwave-toolbox>

## SEE ALSO

*[i.group](https://grass.osgeo.org/grass-stable/manuals/i.group.html), [i.rectify](https://grass.osgeo.org/grass-stable/manuals/i.rectify.html), [i.sar.coregistration](i.sar.coregistration.html), [i.sar.interferometry](i.sar.interferometry.html), [i.target](https://grass.osgeo.org/grass-stable/manuals/i.target.html), [r.in.gdal](https://grass.osgeo.org/grass-stable/manuals/r.in.gdal.html), [r.in.sentinel](r.in.sentinel.html), [r.support](https://grass.osgeo.org/grass-stable/manuals/r.support.html), [r.timestamp](https://grass.osgeo.org/grass-stable/manuals/r.timestamp.html)*

## AUTHORS

Yann Chemin

## SOURCE CODE

Available at: [r.in.s1slc source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/r.in.s1slc) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/r.in.s1slc))

Latest change: Sunday Sep 27 13:58:35 2026 in commit: 74827b6b18b6b4299c01bc2b0d5f2be240594171

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
