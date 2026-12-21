<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel.parallel.download*** - Downloads Sentinel-2 images in parallel using i.sentinel.download.

## KEYWORDS

[imagery](imagery.html), [satellite](topic_satellite.html), [Sentinel](keywords.html#Sentinel), [download](keywords.html#download), [parallel](keywords.html#parallel)

## SYNOPSIS

<div id="name">

**i.sentinel.parallel.download**  

</div>

**i.sentinel.parallel.download --help**  

<div id="synopsis">

**i.sentinel.parallel.download** \[-**sfe**\] \[**settings**=*name*\] \[**scene_name**=*string*\[,*string*,...\]\] \[**output**=*name*\] \[**clouds**=*integer*\] \[**producttype**=*string*\] \[**start**=*string*\] \[**end**=*string*\] \[**nprocs**=*integer*\] \[**datasource**=*string*\] \[**limit**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Use scenename/s instead of start/end/producttype to download specific S2 data (specify in the scene_name field)

**-f**  
Download each Sentinel-2 datasat into an individual folder within the output folder

**-e**  
Use ESA-style scenename/s to download from USGS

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

**settings**=*name*  
Full path to settings file (user, password)

Name of input file

**scene_name**=*string\[,*string*,...\]*  
Names of the scenes to be downloaded

**output**=*name*  
Name for output directory where to store downloaded Sentinel data

**clouds**=*integer*  
Maximum cloud cover percentage for Sentinel scene

Default: *20*

**producttype**=*string*  
Sentinel product type to filter

Options: *SLC, GRD, OCN, S2MSI1C, S2MSI2A, S2MSI2Ap*

Default: *S2MSI2A*

**start**=*string*  
Start date ('YYYY-MM-DD')

**end**=*string*  
End date ('YYYY-MM-DD')

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**datasource**=*string*  
Default is ESA Copernicus Open Access Hub (ESA_COAH), but Sentinel-2 L1C data can also be acquired from USGS Earth Explorer (USGS_EE) or Google Cloud Storage (GCS)

Data-Hub to download scenes from

Options: *ESA_COAH, USGS_EE, GCS*

Default: *ESA_COAH*

**limit**=*integer*  
Maximum number of scenes to filter/download

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sentinel.parallel.download* downloads Sentinel-2 data defined by scene names in parallel using *i.sentinel.download*.  
If no scene names are specified *i.sentinel.parallel.download* downloads data for the computational region set in the mapset; i.e, only products which footprint intersects the current computation region extent (area of interest, AOI) are selected.

## <span id="see-also">SEE ALSO</span>

*[i.sentinel](i.sentinel.html) module set, [i.sentinel.download](i.sentinel.download.html)*

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [i.sentinel.parallel.download source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.sentinel/i.sentinel.parallel.download) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.sentinel/i.sentinel.parallel.download))

Latest change: Thursday Sep 17 18:50:29 2026 in commit: 13b0d7e3434345796ba5e1613558712328d7aa37

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
