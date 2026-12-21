<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel.coverage*** - Checks the area coverage of Sentinel-1 or Sentinel-2 scenes selected by filters.

## KEYWORDS

[imagery](imagery.html), [satellite](topic_satellite.html), [Sentinel](keywords.html#Sentinel), [geometry](keywords.html#geometry), [spatial query](keywords.html#spatial%20query), [area](keywords.html#area)

## SYNOPSIS

<div id="name">

**i.sentinel.coverage**  

</div>

**i.sentinel.coverage --help**  

<div id="synopsis">

**i.sentinel.coverage** **settings**=*name* **area**=*name* \[**start**=*string*\] \[**end**=*string*\] \[**producttype**=*string*\] \[**clouds**=*integer*\] \[**minpercent**=*integer*\] \[**names**=*string*\[,*string*,...\]\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**settings**=*name* **\[required\]**  
Full path to settings file (user, password)

Name of input file

**area**=*name* **\[required\]**  
Name of input vector map

Area input vector maps

**start**=*string*  
Start date ('YYYY-MM-DD')

**end**=*string*  
End date ('YYYY-MM-DD')

**producttype**=*string*  
Sentinel product type to filter

Options: *SLC, GRD, OCN, S2MSI1C, S2MSI2A, S2MSI2Ap*

Default: *S2MSI2A*

**clouds**=*integer*  
Maximum cloud cover percentage for Sentinel scene

**minpercent**=*integer*  
Minimal percentage of coverage for Sentinel scene; error otherwise

**names**=*string\[,*string*,...\]*  
Sentinel-1 or Sentinel-2 names

**output**=*name*  
Output file with a list of Sentinel-1 or Sentinel-2 scene names

Name for output file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#check-sentinel-1-scenes-by-region,-start-and-end-time" class="toc">Check Sentinel-1 scenes by region, start and end time</a>
  - <a href="#check-sentinel-2-scenes-by-region,-cloud-coverage,-start-and-end-time" class="toc">Check Sentinel-2 scenes by region, cloud coverage, start and end time</a>
  - <a href="#check-sentinel-2-scenes-by-names" class="toc">Check Sentinel-2 scenes by names</a>
  - <a href="#use-retrieved-sentinel-2-scene-names-for-import" class="toc">Use retrieved Sentinel-2 scene names for import</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sentinel.coverage* is a GRASS GIS addon Python script to check the area coverage by Sentinel scenes selected by a filter.

The coverage test considers only the geometric coverage by Sentinel scene footprints and does not include the cloud covered pixels.

## <span id="examples">EXAMPLES</span>

### <span id="check-sentinel-1-scenes-by-region,-start-and-end-time">Check Sentinel-1 scenes by region, start and end time</span>

Note that only the last 12 months of Sentinel data are online available ESA Hub, older scenes are stored in the Long Term Archive (LTA) and cannot be retrieved immediately. The example is based on the North Carolina dataset:

<div class="code">

    # extract Durham (NC) county
    v.extract input=boundary_county output=county_durham where="NAME = 'DURHAM'"

    # simplify geometry (needed for ESA Hub)
    v.generalize input=county_durham output=county_durham_dp1000 method=douglas threshold=1000

    # search for SLC scenes in certain period of time
    i.sentinel.coverage settings=credentials.txt output=s1names.txt \
      producttype=SLC minpercent=95 area=county_durham_dp1000 start=2020-10-01 end=2021-01-31

</div>

### <span id="check-sentinel-2-scenes-by-region,-cloud-coverage,-start-and-end-time">Check Sentinel-2 scenes by region, cloud coverage, start and end time</span>

Note that only the last 12 months of Sentinel data are online available ESA Hub, older scenes are stored in the Long Term Archive (LTA) and cannot be retrieved immediately. The example is based on the North Carolina dataset:

<div class="code">

    # extract Durham (NC) county
    v.extract input=boundary_county output=county_durham where="NAME = 'DURHAM'"

    # simplify geometry (needed for ESA Hub)
    v.generalize input=county_durham output=county_durham_dp1000 method=douglas threshold=1000

    # search for L2A scenes with minimal clouds in certain period of time
    i.sentinel.coverage settings=credentials.txt output=s2names.txt \
      producttype=S2MSI2A clouds=10 minpercent=95 area=county_durham_dp1000 start=2020-10-01 end=2021-01-31

</div>

### <span id="check-sentinel-2-scenes-by-names">Check Sentinel-2 scenes by names</span>

<div class="code">

    i.sentinel.coverage settings=credentials.txt output=s2names.txt \
      names=S2A_MSIL2A_20200104T024111_N0213_R089_T49MGU_20200104T061337,S2B_MSIL2A_20200129T023939_N0213_R089_T49MGU_20200201T153252 \
      producttype=S2MSI2A clouds=20 minpercent=95 area=mangkawuk

</div>

### <span id="use-retrieved-sentinel-2-scene-names-for-import">Use retrieved Sentinel-2 scene names for import</span>

When storing the list of scenes into a file, this resulting file can be used for a parallelized import, using the [t.sentinel](https://github.com/mundialis/t.sentinel) set of addons:

<div class="code">

    # install t.sentinel.import and related addons
    g.extension extension=t.sentinel url=https://github.com/mundialis/t.sentinel

    # download and import into space-time cube (STRDS), using 4 CPUs
    t.sentinel.import settings=credentials.txt s2names=s2names.txt nprocs=4 \
      pattern='B(02_10|03_10|04_10|08_10)m' strds_output=s2_myarea directory=s2_data/

</div>

## <span id="see-also">SEE ALSO</span>

*[i.sentinel.download](i.sentinel.download.html), [v.dissolve](v.dissolve.html), [v.overlay](v.overlay.html), [v.to.db](v.to.db.html)*

## <span id="author">AUTHOR</span>

Anika Weinmann, [mundialis](https://www.mundialis.de/)

## SOURCE CODE

Available at: [i.sentinel.coverage source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.sentinel/i.sentinel.coverage) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.sentinel/i.sentinel.coverage))

Latest change: Wednesday Jun 17 14:05:16 2026 in commit: 2b69c1e5403d2a3377c287af027fcbad020a088c

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
