<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***m.crawl.thredds*** - List dataset urls from a Thredds Data Server (TDS) catalog.

## KEYWORDS

[temporal](temporal.html), [import](topic_import.html), [download](keywords.html#download), [data](keywords.html#data), [metadata](keywords.html#metadata), [netcdf](keywords.html#netcdf), [thredds](keywords.html#thredds), [opendap](keywords.html#opendap)

## SYNOPSIS

<div id="name">

**m.crawl.thredds**  

</div>

**m.crawl.thredds --help**  

<div id="synopsis">

**m.crawl.thredds** **input**=*string* \[**print**=*string*\[,*string*,...\]\] **services**=*string*\[,*string*,...\] \[**filter**=*string*\] \[**skip**=*string*\[,*string*,...\]\] \[**output**=*name*\] \[**separator**=*character*\] \[**modified_before**=*string*\] \[**modified_after**=*string*\] \[**authentication**=*name*\] \[**nprocs**=*Number of cores*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*string* **\[required\]**  
URL of a catalog on a thredds server

**print**=*string\[,*string*,...\]*  
Additional information to print

Options: *service, dataset_size*

**services**=*string\[,*string*,...\]* **\[required\]**  
Services of thredds server to crawl

Comma separated list of services names (lower case) of thredds server to crawl, typical services are: httpserver, netcdfsubset, opendap, wms

Default: *httpserver*

**filter**=*string*  
Regular expression for filtering dataset and catalog URLs

Default: *.\**

**skip**=*string\[,*string*,...\]*  
Regular expression(s) for skipping sub-catalogs / URLs (e.g. ".\*jpeg.\*,.\*metadata.\*)"

**output**=*name*  
Name of the output file (stdout if omitted)

Default: *-*

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

**modified_before**=*string*  
Latest modification timestamp of datasets to include in the output

ISO-formated date or timestamp (e.g. "2000-01-01T12:12:55.03456Z" or "2000-01-01")

**modified_after**=*string*  
Earliest modification timestamp of datasets to include in the output

ISO-formated date or timestamp (e.g. "2000-01-01T12:12:55.03456Z" or "2000-01-01")

**authentication**=*name*  
Authentication for thredds server

File with authentication information (username and password) for thredds server

**nprocs**=*Number of cores*  
Number of cores to use for crawling thredds server

Default: *1*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

An increasing amount of spatio-temporal data, like climate observations and forecast data or satellite imagery is provided through [Thredds Data Servers (TDS)](https://www.unidata.ucar.edu/software/tds/).

*m.crawl.thredds* crawls the catalog of a Thredds Data Server (TDS) starting from the catalog-URL provided in the **input**. It is a wrapper module around the Python library [thredds_crawler](https://github.com/ioos/thredds_crawler). *m.crawl.thredds* returns a list of dataset URLs, optionally with additional information on the service type and data size. Depending on the format of the crawled datasets, the output of *m.crawl.thredds* may be used as input to *t.rast.import.netcdf*.

The returned list of datasets can be filtered:

- based on the modification time of the dataset using a range of relevant timestamps defined by the **modified_before** and **modified_after** option(s)
- based on the file name using a regular expression in the **filter** option.

When crawling larger Thredds installations, skipping irrelevant branches of the server's tree of datasets can greatly speed-up the process. In the **skip** option, branches (and also leaf datasets) can be excluded from the search by a comma-separated list of regular expression strings, e.g. ".\*metadata.\*" would direct the module to not look for datasets inside a "metadata" directory.

Authentication to the Thredds Server (if required) can be provided either through a text-file, where the first line contains the username and the second the password, or by interactive user input (if *authentication=-*). Alternatively, username and password can be passed through environment variables *THREDDS_USER* and *THREDDS_PASSWORD*.

## <span id="notes">NOTES</span>

The Thredds data catalog is crawled recursively. Providing the URL to the root of a catalog on a Thredds server with many hierarchies and datasets can therefore be quite time consuming, even if executed in parallel (**nprocs** \> 1).

## <span id="examples">EXAMPLES</span>

List modelled climate observation datasets from the Norwegian Meteorological Institute (met.no)

<div class="code">

    # Get a list of all data for "seNorge"
    m.crawl.thredds input="https://thredds.met.no/thredds/catalog/senorge/seNorge_2018/Archive/catalog.xml"
    https://thredds.met.no/thredds/fileServer/senorge/seNorge_2018/Archive/seNorge2018_2021.nc
    (...)
    https://thredds.met.no/thredds/fileServer/senorge/seNorge_2018/Archive/seNorge2018_1957.nc

    # Get a list of the most recent data for "seNorge"
    m.crawl.thredds input="https://thredds.met.no/thredds/catalog/senorge/seNorge_2018/Archive/catalog.xml" modified_after="2021-02-01"
    https://thredds.met.no/thredds/fileServer/senorge/seNorge_2018/Archive/seNorge2018_2021.nc
    https://thredds.met.no/thredds/fileServer/senorge/seNorge_2018/Archive/seNorge2018_2020.nc

    # Get a list of the most recent data for "seNorge" that match a regular expression
    # Note the "." beofor the "*"
    m.crawl.thredds input="https://thredds.met.no/thredds/catalog/senorge/seNorge_2018/Archive/catalog.xml" \
    modified_after="2021-02-01" filter=".*2018_202.*"
    https://thredds.met.no/thredds/fileServer/senorge/seNorge_2018/Archive/seNorge2018_2021.nc
    https://thredds.met.no/thredds/fileServer/senorge/seNorge_2018/Archive/seNorge2018_2020.nc

</div>

List Sentinel-2A data from the Norwegian Ground Segment (NBS) for the 2. Feb 2021

<div class="code">

    # Get a list of all Sentinel-2A data for 2. Feb 2021 with dataset size
    m.crawl.thredds input="https://nbstds.met.no/thredds/catalog/NBS/S2A/2021/02/28/catalog.xml" print="data_size"
    https://nbstds.met.no/thredds/fileServer/NBS/S2A/2021/02/28/S2A_MSIL1C_20210228T103021_N0202_R108_T35WPU_20210228T201033_DTERRENGDATA.nc|107.6
    (...)
    https://nbstds.met.no/thredds/fileServer/NBS/S2A/2021/02/28/S2A_MSIL1C_20210228T103021_N0202_R108_T32VNL_20210228T201033_DTERRENGDATA.nc|166.1

    # Get a list of WMS end-points to all Sentinel-2A data for 2. Feb 2021
    m.crawl.thredds input="https://nbstds.met.no/thredds/catalog/NBS/S2A/2021/02/28/catalog.xml" services="wms"
    https://nbstds.met.no/thredds/wms/NBS/S2A/2021/02/28/S2A_MSIL1C_20210228T103021_N0202_R108_T35WPU_20210228T201033_DTERRENGDATA.nc
    (...)
    https://nbstds.met.no/thredds/wms/NBS/S2A/2021/02/28/S2A_MSIL1C_20210228T103021_N0202_R108_T32VNL_20210228T201033_DTERRENGDATA.nc

</div>

## <span id="requirements">REQUIREMENTS</span>

*m.crawl.thredds* is a wrapper around the [thredds_crawler](https://github.com/ioos/thredds_crawler) Python library.

## <span id="see-also">SEE ALSO</span>

*[i.sentinel.download](https://grass.osgeo.org/grass-stable/manuals/addons/i.sentinel.download.html), [t.rast.import.netcdf](https://grass.osgeo.org/grass-stable/manuals/addons/t.rast.import.netcdf.html)*

## <span id="authors">AUTHORS</span>

Stefan Blumentrath, [Norwegian Institute for Nature Research (NINA), Oslo](https://www.nina.no/Kontakt/Ansatte/Ansattinformasjon.aspx?AnsattID=14230)

## SOURCE CODE

Available at: [m.crawl.thredds source code](https://github.com/OSGeo/grass-addons/tree/src/misc/m.crawl.thredds) ([history](https://github.com/OSGeo/grass-addons/commits/src/misc/m.crawl.thredds))

Latest change: Friday Feb 27 14:40:02 2026 in commit: 1de1d5fe860cd77fea7826131f2a0d53da30426f

------------------------------------------------------------------------

[Main index](index.html) \| [Miscellaneous index](miscellaneous.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
