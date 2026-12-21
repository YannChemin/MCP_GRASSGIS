<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sen2bathy*** - Generates satellite-derived bathymetry from Sentinel-2 imagery using Stumpf and Lyzenga methods (Saeed et al. 2026).

## KEYWORDS

[imagery](imagery.html), [bathymetry](topic_bathymetry.html), [Sentinel-2](keywords.html#Sentinel-2), [satellite](keywords.html#satellite)

## SYNOPSIS

<div id="name">

**i.sen2bathy**  

</div>

**i.sen2bathy --help**  

<div id="synopsis">

**i.sen2bathy** \[-**cf**\] **start**=*string* **end**=*string* \[**clouds**=*integer*\] \[**method**=*string*\] **calibration**=*name* **column**=*name* **output**=*name* \[**prefix**=*string*\] \[**resolution**=*integer*\] \[**scale**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Use cloud masking

**-f**  
Force re-download/import even if data exists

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

**start**=*string* **\[required\]**  
Start date (YYYY-MM-DD)

**end**=*string* **\[required\]**  
End date (YYYY-MM-DD)

**clouds**=*integer*  
Maximum cloud cover percentage

Default: *20*

**method**=*string*  
Bathymetry method

Options: *stumpf, lyzenga, hybrid*

Default: *stumpf*

**calibration**=*name* **\[required\]**  
Name of input vector map

Vector points map with known depths for calibration

**column**=*name* **\[required\]**  
Numeric column with depth values, all positive or all negative downwards

**output**=*name* **\[required\]**  
Output bathymetry raster name

**prefix**=*string*  
Prefix for temporary/imported raster maps

Default: *s2bathy*

**resolution**=*integer*  
Output resolution in meters

Default: *10*

**scale**=*float*  
Divisor from band values to reflectance

10000 for maps imported by r.in.sentinel, 1 for maps already in reflectance

Default: *10000*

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

## DESCRIPTION

*i.sen2bathy* estimates water depth from Sentinel-2 imagery with the Stumpf log-ratio and the Lyzenga transform, among the methods compared by Saeed et al. (2026), fitted to known depths.

The module uses the maps \*{prefix}\_B02*,* {prefix}\_B03*,* {prefix}\_B08\* and \*{prefix}\_SCL*, or the same names with a date as* r.in.sentinel\* writes them (\*{prefix}\_{date}\_B02*). When none exist, or with the **-f** flag, it imports Sentinel-2 L2A scenes of the current region between **start** and **end** with* r.in.sentinel\*, with at most **clouds** percent cloud cover and at **resolution** metres. The radiometric offset of the L2A products is removed, and the **-c** flag masks clouds with the scene classification.

Band values are divided by **scale** to give the reflectance R. Only water cells are kept: class 6 of the scene classification (SCL) or, without that map, a positive NDWI of B03 and B08.

The **method** option selects the model:

- **stumpf** (default): depth = m0 + m1 p, with p = ln(1000 R<sub>B02</sub>) / ln(1000 R<sub>B03</sub>);
- **lyzenga**: depth = a0 + a1 X<sub>B02</sub> + a2 X<sub>B03</sub>, with X = ln(R - R<sub>deep</sub>), where R<sub>deep</sub> is the reflectance of the darkest 2 percent of the water cells of the band;
- **hybrid**: 0.7 of the Stumpf depth plus 0.3 of the Lyzenga depth.

The coefficients are fitted by least squares to the depths in **column** of the **calibration** points that fall on water cells with values. At least 10 such points are needed. Depths can be all positive or all negative; the output is positive downwards. The number of points, R2, RMSE and coefficients are printed.

Cells where R<sub>B03</sub> is below 0.015, and depths below 0 or above 25 m, are set to null in **output**.

## NOTES

R2 and RMSE are those of the fitted points, not an independent validation, and neighbouring points make them too good: keep part of the soundings, from another area, to test the map. Saeed et al. (2026) could not read the seabed beyond 11 m in turbid water.

**scale** is 10000 for maps imported by *r.in.sentinel*, and 1 for maps already in reflectance.

The scene classification can miss bright shallow water. No sun glint, tide or turbidity correction is made: reduce the soundings to the water level of the scene first.

When several dates are found, the first is used, with a warning; choose **prefix**, **start** and **end** to select another. The computational region and the calibration map are not changed.

## EXAMPLES

<div id="cb1" class="sourceCode">

``` sourceCode
g.region n=2740000 s=2730000 e=240000 w=230000 res=10
i.sen2bathy start=2026-01-01 end=2026-01-31 clouds=10 method=stumpf \
    calibration=soundings column=depth output=depth -c
r.univar map=depth
```

</div>

## REFERENCES

- Saeed et al. (2026). Satellite-derived bathymetry of Arabian Gulf ports under leakage-free validation. arXiv:2610.33609v1.
- Stumpf et al. (2003) and Lyzenga (1978, 1985).

## SEE ALSO

*[r.in.sentinel](r.in.sentinel.html), [r.quantile](https://grass.osgeo.org/grass-stable/manuals/r.quantile.html), [r.univar](https://grass.osgeo.org/grass-stable/manuals/r.univar.html)*

## AUTHORS

Yann Chemin

## SOURCE CODE

Available at: [i.sen2bathy source code](https://github.com/OSGeo/grass-addons/tree/yann/dev/i.sen2bathy) ([history](https://github.com/OSGeo/grass-addons/commits/yann/dev/i.sen2bathy))

Latest change: Wednesday Dec 02 17:52:28 2026 in commit: f9d7316264e62b40ed47ca4b431fe6ba925674be

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
