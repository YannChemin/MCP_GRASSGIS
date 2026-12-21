<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.in.ahn*** - Imports dtm, dsm or chm from the AHN (Actueel Hoogtebestand Nederland (AHN), versions 2–6.

## KEYWORDS

[dem](dem.html), [raster](topic_raster.html), [import](keywords.html#import)

## SYNOPSIS

<div id="name">

**r.in.ahn**  

</div>

**r.in.ahn --help**  

<div id="synopsis">

**r.in.ahn** \[-**g**\] **product**=*string* **version**=*string* **resolution**=*float* **output**=*name* \[**memory**=*memory in MB*\] \[**nprocs**=*integer*\] \[**max_inputs**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Set to original computational region

After downloading and importing, set the region back to the original computation region.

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

**product**=*string* **\[required\]**  
Product

Choose which product to download (dtm, dsm or chm)

Options: *dtm, dsm, chm*

**version**=*string* **\[required\]**  
AHN version

AHN version to download

Options: *2, 3, 4, 5, 6*

Default: *4*

**resolution**=*float* **\[required\]**  
Resolution

Resolution in meters (0.5 or 5)

Options: *0.5, 5*

Default: *0.5*

**output**=*name* **\[required\]**  
Name for output raster map

**memory**=*memory in MB*  
Maximum memory to be used (in MB)

Cache size for raster rows

Default: *300*

**nprocs**=*integer*  
Number of threads for parallel computing

0: use OpenMP default; \>0: use nprocs; \<0: use MAX-nprocs

Default: *0*

**max_inputs**=*integer*  
Maximum number of rasters passed to a single r.patch call

Larger values reduce number of intermediate batches but may exceed OS command length limits

Default: *250*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#example-1" class="toc">Example 1</a>
  - <a href="#example-2" class="toc">Example 2</a>
  - <a href="#example-3" class="toc">Example 3</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.in.ahn* r.in.ahn imports elevation data from the Actueel Hoogtebestand Nederland (AHN). AHN is the national digital elevation model of the Netherlands and provides both a digital terrain model (DTM) and a digital surface model (DSM) at resolutions of 0.5 m and 5 m. The dataset is available in multiple versions (AHN2 through AHN6), each corresponding to a different acquisition period and processing specification. An overview of these versions is provided on the [AHN](https://www.ahn.nl) wThe dataset is available in multiple versions (AHN2 through AHN6), eacebsite.

The user specifies the AHN version, the product (*dtm*, *dsm*, or *chm*), and the desired resolution. When chm is selected, the module first downloads and imports both the DTM and DSM and then computes the canopy height model (CHM) as the difference between DSM and DTM. In this case, all three layers are retained and written to the mapset using the user-defined output name with the suffixes *\_dtm*, *\_dsm*, or *\_chm*.

The module determines which 1 × 1 km tiles intersect the current computational region, downloads the required tiles, imports them into the GRASS mapset and combines them in one layer. During this process, the computational region is (temporarily) adjusted so that the imported raster aligns with the native AHN grid and uses the selected resolution. The resulting raster always covers the original region (or the portion overlapping the AHN extent). When the **-g** flag is used, the original computational region is restored after the import is completed.

## <span id="note">NOTE</span>

This module can only be used in a location based on the Amersfoort / RD New coordinate reference system (EPSG:28992). Running it in a location with a different CRS will result in an error.

The computational region is modified during import to ensure that the resulting raster aligns with the AHN grid and matches the chosen resolution (0.5 m or 5 m). If the **-g** flag is provided, the region is reset to its original extent after the import.

All AHN versions are provided as 1 x 1 km tiles. Earlier datasets (AHN2 -AHN5), originally published as larger map sheets (5 x 6.25 km), have been reprocessed as 1 x 1 km tiles following the AHN6 specification. In the 0.5 m DTM, cell values represent an unweighted average of ground-level points; in the 0.5 m DSM, cell values represent the highest point. The earlier versions retain the original differences related to high-voltage structures: AHN4 DSM excludes high-voltage power lines but includes pylons, while AHN2 and AHN3 DSM include both lines and pylons. See the documentation on the [AHN dataroom](https://www.ahn.nl/dataroom)

Versions 5 and 6 do not cover the whole of the Netherlands yet. Check the [AHN website](https://www.ahn.nl/) for information about which parts are covered.

## <span id="example">EXAMPLE</span>

### <span id="example-1">Example 1</span>

Import the DTM for Fort Crèvecoeur, an fortress where the river *Old Dieze* flows into the *Maas* river.

<div class="code">

    # Set the region for Fort Crèvecoeur
    g.region n=416562 s=415957 w=145900 e=147003 res=0.5

    # Download the DSM
    r.in.ahn product=dtm output=dtm_crevecoeur resolution=0.5 version=4

</div>

<div align="center" style="margin: 10px">

[<img src="r_in_ahn_01.png" data-border="0" width="600" alt="r.in.ahn example" />](r_in_ahn_01.png)  
*Figure: DTM map of Fort Crèvecoeur*

</div>

### <span id="example-2">Example 2</span>

Import the DSM version 5 with a resolution of 5 meter. Set the **-g flag** flag to keep the current computation region after importing the requested data. Note, the imported data will still have the resolution of, and will be aligned to, the original AHN data.

<div class="code">

    r.in.ahn -g product=dsm output=dsm_crevecoeur resolution=5 version=4

</div>

<div align="center" style="margin: 10px">

[<img src="r_in_ahn_02.png" data-border="0" width="600" alt="r.in.ahn example" />](r_in_ahn_02.png)  
*Figure: DSM map of Fort Crèvecoeur with a resolution of 5m.*

</div>

### <span id="example-3">Example 3</span>

Import the CHM based on version 4 of DTM and DSM with a resolution of 0.5 meter.

<div class="code">

    r.in.ahn product=chm output=chm_crevecoeur resolution=0.5 version=4

</div>

<div align="center" style="margin: 10px">

[<img src="r_in_ahn_03.png" data-border="0" width="600" alt="r.in.ahn example" />](r_in_ahn_03.png)  
*Figure: CHM map of Fort Crèvecoeur*

</div>

## <span id="references">REFERENCES</span>

See the [AHN](https://ahn.nl) webpage for more information about the AHN data (in Dutch).

## <span id="see-also">SEE ALSO</span>

*[r.in.srtm](https://grass.osgeo.org/grass-stable/manuals/r.in.srtm.html), [r.in.nasadem](https://grass.osgeo.org/grass-stable/manuals/r.in.nasadem.html), [r.in.pdal](https://grass.osgeo.org/grass-stable/manuals/r.in.pdal.html), [v.in.pdal](https://grass.osgeo.org/grass-stable/manuals/v.in.pdal.html)*

## <span id="author">AUTHOR</span>

Paulo van Breugel \| [HAS green academy](https://has.nl), University of Applied Sciences \| [Climate-robust Landscapes research group](https://www.has.nl/en/research/professorships/climate-robust-landscapes-professorship/) \| [Innovative Bio-Monitoring research group](https://www.has.nl/en/research/professorships/innovative-bio-monitoring-professorship/) \| Contact: [Ecodiv.earth](https://ecodiv.earth)

## SOURCE CODE

Available at: [r.in.ahn source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.in.ahn) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.in.ahn))

Latest change: Friday Apr 24 12:41:45 2026 in commit: 55ee2dde6dcc303a6a0f85627ec708115eb2d8e9

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
