<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***t.rast.vi*** - Calculate vegetation indices for temporal datasets

## KEYWORDS

[temporal](temporal.html), [vegetation](topic_vegetation.html), [raster](keywords.html#raster), [time](keywords.html#time)

## SYNOPSIS

<div id="name">

**t.rast.vi**  

</div>

**t.rast.vi --help**  

<div id="synopsis">

**t.rast.vi** \[**red**=*string*\] \[**green**=*string*\] \[**blue**=*string*\] \[**nir**=*string*\] \[**band5**=*string*\] \[**band7**=*string*\] **output**=*name* \[**prefix**=*name*\] \[**clouds**=*string*\] \[**shadows**=*string*\] \[**viname**=*string*\] \[**where**=*sql_query*\] \[**soil_line_slope**=*float*\] \[**soil_line_intercept**=*float*\] \[**soil_noise_reduction**=*float*\] \[**nprocs**=*integer*\] \[**memory**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**red**=*string*  
Name of the input space time raster dataset with red band

**green**=*string*  
Name of the input space time raster dataset with green band

**blue**=*string*  
Name of the input space time raster dataset with blue band

**nir**=*string*  
Name of the input space time raster dataset with nir band

**band5**=*string*  
Name of the input space time raster dataset with 5th channel surface reflectance band

**band7**=*string*  
Name of the input space time raster dataset with 7th channel surface reflectance band

**output**=*name* **\[required\]**  
Name of the output space time raster dataset

**prefix**=*name*  
Prefix of the output raster names within the space time raster dataset

**clouds**=*string*  
Name of the input space time dataset with clouds

**shadows**=*string*  
Name of the input space time dataset with shadow

**viname**=*string*  
Type of vegetation index

Options: *arvi, dvi, evi, evi2, gvi, gari, gemi, ipvi, msavi, msavi2, ndvi, ndwi, pvi, savi, sr, vari, wdvi*

Default: *ndvi*

**where**=*sql_query*  
WHERE conditions of SQL statement without 'where' keyword used in the temporal GIS framework

Example: start_time \> '2001-01-01 12:30:00'

**soil_line_slope**=*float*  
Value of the slope of the soil line (MSAVI only)

**soil_line_intercept**=*float*  
Value of the intercept of the soil line (MSAVI only)

**soil_noise_reduction**=*float*  
Value of the factor of reduction of soil noise (MSAVI only)

**nprocs**=*integer*  
Number of parallel processes to run

Default: *1*

**memory**=*integer*  
Maximum memory to be used if vector to raster operation is needed (in MB)

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

This module calculates vegetation indices from several space time raster datasets, using *i.vi* module.  
It can apply cloud and shadow masks stored as space time datasets (raster or vector). The output space time raster dataset can be a new dataset or an existing one, in this case the new created maps will be added to the existing space time raster dataset.

## <span id="example">EXAMPLE</span>

Calculate the NDVI for your Red and NIR STDRS bands

<div class="code">

    t.rast.vi red=red_monthly nir=nir_monthly output=ndvi_monthly viname=ndvi \
        prefix=ndvimonthly
        

</div>

If you have to calculate different index that require more info, such as EVI or MSAVI, you need to set the correct parameters.

<div class="code">

    t.rast.vi red=red_monthly nir=nir_monthly blue=blue_monthly output=evi_monthly viname=evi \
        prefix=evimonthly
        

</div>

<div class="code">

    t.rast.vi red=red_monthly nir=nir_monthly output=evi_monthly viname=msavi \
        prefix=msavimonthly soil_line_slope=0.8 soil_line_intercept=0.5 soil_noise_reduction=1
        

</div>

## <span id="see-also">SEE ALSO</span>

*[i.vi](https://grass.osgeo.org/grass-stable/manuals/i.vi.html),*

## <span id="author">AUTHOR</span>

Luca Delucchi, Fondazione Edmund Mach

## SOURCE CODE

Available at: [t.rast.vi source code](https://github.com/OSGeo/grass-addons/tree/src/temporal/t.rast.vi) ([history](https://github.com/OSGeo/grass-addons/commits/src/temporal/t.rast.vi))

Latest change: Friday Jul 17 18:23:02 2026 in commit: 921afb42ab5ddc938e24d9ffd98af46266fea482

------------------------------------------------------------------------

[Main index](index.html) \| [Temporal index](temporal.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
