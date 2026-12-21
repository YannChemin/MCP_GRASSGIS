<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.vi.mpi*** - Calculates different types of vegetation indices (mpi)  
13 types of vegetation indices from red and nir,and only some requiring additional bands

## KEYWORDS

[vegetation index](vegetation_index.html), [biophysical parameters](topic_biophysical_parameters.html)

## SYNOPSIS

<div id="name">

**i.vi.mpi**  

</div>

**i.vi.mpi --help**  

<div id="synopsis">

**i.vi.mpi** **viname**=*string* **red**=*name* **nir**=*name* \[**green**=*name*\] \[**blue**=*name*\] \[**chan5**=*name*\] \[**chan7**=*name*\] \[**tmp**=*integer*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**viname**=*string* **\[required\]**  
Name of VI

Options: *dvi, evi, gvi, gari, gemi, ipvi, msavi, msavi2, ndvi, pvi, savi, sr, vari, wdvi*

Default: *ndvi*

**dvi**: Difference Vegetation Index

**evi**: Enhanced Vegetation Index

**gvi**: Green Vegetation Index

**gari**: Green atmospherically resistant vegetation index

**gemi**: Global Environmental Monitoring Index

**ipvi**: Infrared Percentage Vegetation Index

**msavi**: Modified Soil Adjusted Vegetation Index

**msavi2**: second Modified Soil Adjusted Vegetation Index

**ndvi**: Normalized Difference Vegetation Index

**pvi**: Perpendicular Vegetation Index

**savi**: Soil Adjusted Vegetation Index

**sr**: Simple Ratio

**vari**: Visible Atmospherically Resistant Index

**wdvi**: Weighted Difference Vegetation Index

**red**=*name* **\[required\]**  
Name of the RED Channel surface reflectance map \[0.0;1.0\]

Range: \[0.0;1.0\]

**nir**=*name* **\[required\]**  
Name of the NIR Channel surface reflectance map \[0.0;1.0\]

Range: \[0.0;1.0\]

**green**=*name*  
Name of the GREEN Channel surface reflectance map \[0.0;1.0\]

Range: \[0.0;1.0\]

**blue**=*name*  
Name of the BLUE Channel surface reflectance map \[0.0;1.0\]

Range: \[0.0;1.0\]

**chan5**=*name*  
Name of the CHAN5 Channel surface reflectance map \[0.0;1.0\]

Range: \[0.0;1.0\]

**chan7**=*name*  
Name of the CHAN7 Channel surface reflectance map \[0.0;1.0\]

Range: \[0.0;1.0\]

**tmp**=*integer*  
User input for number of operation

**output**=*name* **\[required\]**  
Name of the output vi layer

Name for output raster map

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#description" class="toc">Description</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.vi* calculates vegetation indices based on biophysical parameters.

- RVI: ratio vegetation index:
- NDVI: Normalized Difference Vegetation Index
- IPVI: Infrared Percentage Vegetation Index
- DVI: Difference Vegetation Index
- PVI: Perpendicular Vegetation Index
- WDVI: Weighted Difference Vegetation Index
- SAVI: Soil Adjusted Vegetation Index
- GARI: Green atmospherically resistant vegetation index
- MSAVI: Modified Soil Adjusted Vegetation Index
- MSAVI2: second Modified Soil Adjusted Vegetation Index
- GEMI: Global Environmental Monitoring Index
- ARVI: atmospherically resistant vegetation indices
- GVI: Green Vegetation Index

## <span id="description">Description</span>

NDVI

- Data Type Band Numbers (\[IR, Red\])
- TM Bands= \[4,3\]
- MSS Bands = \[7, 5\]
- AVHRR Bands = \[2, 1\]
- SPOT XS Bands = \[3, 2\]
- AVIRIS Bands = \[51, 29\]
- example: (AVHRR) NDVI = (channel 2 - channel 1) / (channel 2 + channel 1)

## <span id="notes">NOTES</span>

Originally from kepler.gps.caltech.edu  
A FAQ on Vegetation in Remote Sensing  
Written by Terrill W. Ray  
Div. of Geological and Planetary Sciences  
California Institute of Technology  
email: terrill@mars1.gps.caltech.edu  
Snail Mail: Terrill Ray  
Division of Geological and Planetary Sciences  
Caltech  
Mail Code 170-25  
Pasadena, CA 91125  

## <span id="todo">TODO</span>

## <span id="see-also">SEE ALSO</span>

*[i.albedo](https://grass.osgeo.org/grass-stable/manuals/i.albedo.html)*

## <span id="author">AUTHOR</span>

GRASS Development Team.

## SOURCE CODE

Available at: [i.vi.mpi source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.vi.mpi) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.vi.mpi))

Latest change: Friday Feb 21 12:27:42 2025 in commit: 8fce680a2170ee81eff27fdf4315079b10a10f83

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
