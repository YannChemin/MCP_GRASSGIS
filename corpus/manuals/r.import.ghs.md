<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.import.ghs*** - Downloads and imports Global Human Settlement data (provided by the JRC, European Commission).

## KEYWORDS

[raster](raster.html), [import](topic_import.html), [land cover](keywords.html#land%20cover), [classification](keywords.html#classification)

## SYNOPSIS

<div id="name">

**r.import.ghs**  

</div>

**r.import.ghs --help**  

<div id="synopsis">

**r.import.ghs** \[-**r**\] \[**ghs_built**=*name*\] \[**ghs_built_s1**=*name*\] \[**ghs_built_s2**=*name*\] \[**directory**=*name*\] \[**memory**=*memory in MB*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-r**  
Use region resolution instead of input resolution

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

**ghs_built**=*name*  
Output raster map name for GHS-BUILT map

Name for output raster map

**ghs_built_s1**=*name*  
Output raster map name for GHS-BUILT-S1 map

Name for output raster map

**ghs_built_s2**=*name*  
Output raster map name for GHS-BUILT-S2 map

Name for output raster map

**directory**=*name*  
Directory path where to download and temporarily store the data. If not set the data will be downloaded to a temporary directory. The downloaded data will be removed after the import

Name of input directory

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
  - <a href="#wget-from-python3" class="toc">wget from Python3</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#import-the-ghs-built-s2-dataset-for-the-current-computational-region:" class="toc">Import the GHS-BUILT-S2 dataset for the current computational region:</a>
  - <a href="#import-all-datasets-for-the-current-computational-region:" class="toc">Import all datasets for the current computational region:</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.import.ghs* downloads and imports Global Human Settlement (GHS) data representing built-up area from the [JRC-GHS](https://ghsl.jrc.ec.europa.eu/download.php?ds=bu) website. Data will only be imported for the current computational region. Three datasets are currently supported for download and import:

- [GHS-BUILT](https://ghsl.jrc.ec.europa.eu/ghs_bu2019.php), built-up areas derived from Landsat data, 30m resolution
- [GHS-BUILT-S1](https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/GHSL/GHS_BUILT_S1NODSM_GLOBE_R2018A/GHS_BUILT_S1NODSM_GLOBE_R2018A_3857_20/V1-0/), built-up areas derived from Sentinel-1 data, 10m resolution
- [GHS-BUILT-S2](https://ghsl.jrc.ec.europa.eu/ghs_bu_s2_2018.php), built-up area probability map derived from Sentinel-2 data, 10m resolution

See also the [GHSL Data Package 2019 report](https://ghsl.jrc.ec.europa.eu/documents/GHSL_Data_Package_2019.pdf?t=1478q532234372) for further information on the datasets.

## <span id="requirements">REQUIREMENTS</span>

### <span id="wget-from-python3">wget from Python3</span>

<div class="code">

    pip3 install wget

</div>

## <span id="examples">EXAMPLES</span>

### <span id="import-the-ghs-built-s2-dataset-for-the-current-computational-region:">Import the GHS-BUILT-S2 dataset for the current computational region:</span>

<div class="code">

    r.import.ghs ghs_built_s2=ghs_built_s2_map directory=some_tempdir

</div>

### <span id="import-all-datasets-for-the-current-computational-region:">Import all datasets for the current computational region:</span>

<div class="code">

    r.import.ghs ghs_built=ghs_built_map ghs_built_s1=ghs_built_s1_map ghs_built_s2=ghs_built_s2_map directory=some_tempdir

</div>

## <span id="see-also">SEE ALSO</span>

*[r.import](https://grass.osgeo.org/grass-stable/manuals/r.import.html), [v.select](https://grass.osgeo.org/grass-stable/manuals/v.select.html), [v.in.region](https://grass.osgeo.org/grass-stable/manuals/v.in.region.html)*

## <span id="references">REFERENCES</span>

- [download source](https://ghsl.jrc.ec.europa.eu/download.php?ds=buS2)
- [GHSL Data Package 2019 report](https://ghsl.jrc.ec.europa.eu/documents/GHSL_Data_Package_2019.pdf?t=1478q532234372)

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [r.import.ghs source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/r.import.ghs) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/r.import.ghs))

Latest change: Tuesday Sep 15 14:23:35 2026 in commit: f60f95254202a34ac5d625e150f7005cc5299d32

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
