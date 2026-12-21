<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.sentinel_1.download_asf*** - Searches and downloads SAR data from the Alaska Satellite Facility.

## KEYWORDS

[imagery](imagery.html), [satellite](topic_satellite.html), [download](keywords.html#download), [SAR](keywords.html#SAR), [Sentinel](keywords.html#Sentinel)

## SYNOPSIS

<div id="name">

**i.sentinel_1.download_asf**  

</div>

**i.sentinel_1.download_asf --help**  

<div id="synopsis">

**i.sentinel_1.download_asf** \[-**l**\] \[**output**=*string*\] **credentials**=*string* \[**start**=*string*\] \[**end**=*string*\] **platform**=*string* \[**processinglevel**=*string*\] \[**polarization**=*string*\] \[**flight_dir**=*string*\] \[**limit**=*integer*\] \[**granules**=*string*\[,*string*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
Only list available products and exit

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

**output**=*string*  
Directory where to store downloaded data

Name for output directory where to store downloaded Sentinel data

**credentials**=*string* **\[required\]**  
File has to contain NASA EARTHDATA credentials in the format 'http-user=\<USER\>\nhttp-passwd=\<PW\>'

Path to NASA EARTHDATA credentials file

**start**=*string*  
Start date ('YYYY-MM-DD')

**end**=*string*  
End date ('YYYY-MM-DD')

**platform**=*string* **\[required\]**  
Currently only Sentinel-1 is supported

Satellite platform

Options: *Sentinel-1*

Default: *Sentinel-1*

**processinglevel**=*string*  
Ground-Range-Detected (GRD) or Single-Look-Complex (SLC)

SAR processing level

Options: *GRD, SLC*

Default: *GRD*

**polarization**=*string*  
Vertical (VV), Horizontal (HH), and combinations (e.g. VH)

SAR polarization

Options: *VV, VH, VV+VH*

Default: *VV+VH*

**flight_dir**=*string*  
Satellite orbit direction during data acquisition

Satellite orbit direction during data acquisition

Options: *ASCENDING, DESCENDING*

**limit**=*integer*  
Maximum results to display/download

Maximum results to display/download

**granules**=*string\[,*string*,...\]*  
List of Sentinel-1 granules to download

Downloads granules regardless of computational region and time

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#example" class="toc">EXAMPLE</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.sentinel_1.download_asf* searches and downloads SAR data from the Alaska Satellite Facility (ASF) using the [ASF-API](https://asf.alaska.edu/api/). The current GRASS GIS region is used to define the search area. Currently, *i.sentinel_1.download_asf* only allows the search and download of Sentinel-1 data. The benefit of this addon compared to [i.sentinel.download](i.sentinel.download.html) is that the latter uses the Copernicus Open Access Hub, where Sentinel-1 data is consecutively moved into a long-term archive. Users need to trigger the re-upload of the data which can take up to 24 hours. ASF's Distributed Active Archive Center does not have these restrictions.

## <span id="requirements">REQUIREMENTS</span>

- The download utility [aria2](https://aria2.github.io/) has to be installed on the system.
- Login-credentials for [NASA Earthdata](https://urs.earthdata.nasa.gov/) have to be saved in a file in the format
  <div class="code">

            http-user=username
            http-passwd=password
          

  </div>
- Define a (thematic) study area in your [NASA Earthdata](https://urs.earthdata.nasa.gov/) profile settings.
- Add *Alaska Satellite Facility Data Access* to your list of authorized applications in your [NASA Earthdata](https://urs.earthdata.nasa.gov/) profile settings.

## <span id="example">EXAMPLE</span>

<div class="code">

    # List all Sentinel-1 SLC data from June 2016 that intersect with the current region
    i.sentinel_1.download_asf -l credentials=credentials start=2016-06-01 end=2016-06-30 processinglevel=SLC

    # Download the first 5 Sentinel-1 GRD datasets from an ASCENDING orbit from June 2016
    # that intersects with the current region
    i.sentinel_1.download_asf output=output_folder credentials=credentials start=2016-06-01 end=2016-06-30 processinglevel=GRD flight_dir=ASCENDING limit=5

    # Download a specific Sentinel-1 granule regardless of computational region
    i.sentinel_1.download_asf output=output_folder credentials=credentials granules=S1A_IW_GRDH_1SDV_20201010T135633_20201010T135658_034735_040BF5_B2E9

</div>

## <span id="see-also">SEE ALSO</span>

*[i.sentinel.download](i.sentinel.download.html) (addon)*

## <span id="author">AUTHOR</span>

Guido Riembauer, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [i.sentinel_1.download_asf source code](https://github.com/OSGeo/grass-addons/tree/mundialis/i.sentinel_1/i.sentinel_1.download_asf) ([history](https://github.com/OSGeo/grass-addons/commits/mundialis/i.sentinel_1/i.sentinel_1.download_asf))

Latest change: Friday Sep 11 09:50:16 2026 in commit: 6b846e1cc72642be1c7e23047da1e9291b69913a

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
