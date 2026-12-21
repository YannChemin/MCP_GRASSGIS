<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.landsat.download*** - Downloads Landsat TM, ETM and OLI data from EarthExplorer using landsatxplore library

## KEYWORDS

[imagery](imagery.html), [satellite](topic_satellite.html), [Landsat](keywords.html#Landsat), [download](keywords.html#download)

## SYNOPSIS

<div id="name">

**i.landsat.download**  

</div>

**i.landsat.download --help**  

<div id="synopsis">

**i.landsat.download** \[-**l**\] \[**settings**=*name*\] \[**output**=*name*\] \[**map**=*name*\] \[**datasource**=*string*\] \[**clouds**=*integer*\] \[**dataset**=*string*\] \[**start**=*string*\] \[**end**=*string*\] \[**id**=*string*\[,*string*,...\]\] \[**tier**=*string*\[,*string*,...\]\] \[**sort**=*string*\[,*string*,...\]\] \[**order**=*string*\] \[**timeout**=*integer*\] \[**limit**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List filtered products and exit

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

'-' for standard input

**output**=*name*  
Name for output directory where to store downloaded Landsat data

**map**=*name*  
Name of input vector map to define Area of Interest (AOI)

If not given then current computational extent is used

**datasource**=*string*  
Data source to use for searching and downloading landsat scenes

Options: *planetary_computer, usgs*

Default: *planetary_computer*

**clouds**=*integer*  
Maximum cloud cover percentage for Landsat scene

Default: *100*

**dataset**=*string*  
Landsat dataset to search for

Options: *landsat_tm_c2_l1, landsat_tm_c2_l2, landsat_etm_c2_l1, landsat_etm_c2_l2, landsat_8_ot_c2_l1, landsat_8_ot_c2_l2, landsat_9_ot_c2_l1, landsat_9_ot_c2_l2*

Default: *landsat_9_ot_c2_l2*

**start**=*string*  
Start date ('YYYY-MM-DD')

**end**=*string*  
End date ('YYYY-MM-DD')

**id**=*string\[,*string*,...\]*  
List of scenes IDs to download

**tier**=*string\[,*string*,...\]*  
Tiers

Options: *RT, T1, T2*

**sort**=*string\[,*string*,...\]*  
Sort by values in given order

Options: *acquisition_date, cloud_cover*

Default: *cloud_cover,acquisition_date*

**order**=*string*  
Sort order (see sort parameter)

Options: *asc, desc*

Default: *asc*

**timeout**=*integer*  
Download timeout in seconds

Default: *300*

**limit**=*integer*  
maximum number of Landsat scenes

Default: *50*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#settings" class="toc">Settings</a>
  - <a href="#usgs-earthexplorer" class="toc">USGS EarthExplorer</a>
  - <a href="#planetary-computer" class="toc">Planetary Computer</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#requirements" class="toc">REQUIREMENTS</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.landsat.download* allows to search and download Landsat TM, ETM and OLI data from [USGS EarthExplorer](https://earthexplorer.usgs.gov/) and [Planetary Computer](https://planetarycomputer.microsoft.com/) using [EODAG](https://eodag.readthedocs.io/en/stable/) Python library.

Landsat data are organized in tiers: Newly-acquired Landsat scenes are placed in the Real-Time (RT) tier. After reprocessing they are transitioned to either Tier 1 (T1; scenes with the highest available data quality, considered suitable for time-series analysis) or Tier 2 (T2; less accurate geometry). The Tier designation (T1, T2, RT) is indicated at the end of the Landsat Product Identifier.

The supported Landsat satellites include (see also [Landsat satellite chronology](https://en.wikipedia.org/wiki/Landsat_program#Satellite_chronology)):

- Landsat 5 (TM): 1984 to 2013
- Landsat 7 (ETM+): 1999 to present (note: [Landsat 7 ETM+ SLC-off error](https://www.usgs.gov/core-science-systems/nli/landsat/landsat-7) after May 31, 2003)
- Landsat 8 (OLI): 2013 to present
- Landsat 9 (OLI-2): 2021 to present

The dataset names and IDs are:

| Dataset Name                        | Dataset ID           |
|-------------------------------------|----------------------|
| Landsat 5 TM Collection 2 Level 1   | `landsat_tm_c2_l1`   |
| Landsat 5 TM Collection 2 Level 2   | `landsat_tm_c2_l2`   |
| Landsat 7 ETM+ Collection 2 Level 1 | `landsat_etm_c2_l1`  |
| Landsat 7 ETM+ Collection 2 Level 2 | `landsat_etm_c2_l2`  |
| Landsat 8 Collection 2 Level 1      | `landsat_8_ot_c2_l1` |
| Landsat 8 Collection 2 Level 2      | `landsat_8_ot_c2_l2` |
| Landsat 9 Collection 2 Level 1      | `landsat_9_ot_c2_l1` |
| Landsat 9 Collection 2 Level 2      | `landsat_9_ot_c2_l2` |

By default, only products which footprint intersects current computation region extent (area of interest, AOI) are filtered. The AOI can be optionally defined by a vector **map**. In this case, the vector will be used as AOI.

To only list available scenes, **l** flag must be set. If no **start** or **end** dates are provided, the module will search scenes from the past 60 days.

To download all scenes found within the time frame provided, the user must remove the **l** flag and provide an **output** directory. Otherwise, files will be downloaded into */tmp* directory. To download only selected scenes, one or more IDs must be provided through the **id** option, along with an **output** directory. In addition, a **timeout** (in seconds) can be set to define how long a request should wait for a response before aborting (default is 300 seconds).

## <span id="notes">NOTES</span>

### <span id="settings">Settings</span>

*i.landsat.download* reads the user credentials either from the terminal or from the **settings** file. This file must contain two lines in case of USGS provider, or one line in case of Planetary Computer provider.

User credentials can be also defined interactively when **settings=-** is given. Note that interactive prompt does not work in the graphical user interface.

Alternatively, if the settings option is not specified *i.landsat.download* will attempt to use credentials stored in the default EODAG configuration file in `$HOME/.config/eodag/eodag.yml`. Note any parameter set in the configuration file, e.g. 'extract' to specify whether to extract the downloaded scenes or not, will be used by *i.landsat.download*, unless overriden by user options. **Exception:** output parameter in EODAG configuration file is not used by *i.landsat.download*, and the default output directory is the current working directory.

### <span id="usgs-earthexplorer">USGS EarthExplorer</span>

To connect to EarthExplorer both a *username* and a *password* are required. See the [register](https://ers.cr.usgs.gov/register) page for signing up.

**USGS Settings File**

<div class="code">

    myusername
    mypassword

</div>

**USGS Interactive Settings**

<div class="code">

    Insert username: myusername
    Insert password:

</div>

### <span id="planetary-computer">Planetary Computer</span>

Most datasets are anonymously accessible, but a subscription key may be needed to [increase rate limits and access private datasets.](https://planetarycomputer.microsoft.com/docs/concepts/sas/#rate-limits-and-access-restrictions) Users can create an account [here](https://planetarycomputer.microsoft.com/account/request), and then view their keys by signing in with their Microsoft account [here](https://planetarycomputer.developer.azure-api.net/).

**Planetary Computer Settings File**

<div class="code">

    apikey

</div>

**Planetary Computer Interactive Settings**

<div class="code">

    Insert API key:

</div>

Note: to use Plantery Computer anonymously the settings option should not be used.

## <span id="examples">EXAMPLES</span>

Search available scenes:

<div class="code">

    i.landsat.download -l settings=credentials.txt \
        dataset=landsat_8_ot_c2_l2 clouds=15 \
        datasource=usgs start='2018-08-24' end='2018-12-21'

</div>

Download all available scenes:

<div class="code">

    i.landsat.download settings=credentials.txt \
        dataset=landsat_8_ot_c2_l2 clouds=15 \
        datasource=usgs start='2018-08-24' end='2018-12-21' \
        timeout=600

</div>

Download selected scenes by ID anonymously from Planetary Computer:

<div class="code">

    i.landsat.download datasource=planetary_computer \
        id=LC09_L2SP_015035_20240529_02_T1,LC09_L2SP_015035_20240614_02_T1 \
        output=/tmp

</div>

## <span id="requirements">REQUIREMENTS</span>

- [EODAG library](https://eodag.readthedocs.io/en/stable/getting_started_guide/install.html) (install with `pip install eodag`)
- [PyYAML](https://pypi.org/project/PyYAML/) (install with `pip install pyyaml`)
- [i.eodag](i.eodag.html) addon (install with `g.extension i.eodag`)

## <span id="see-also">SEE ALSO</span>

*[Overview of i.landsat tools](i.landsat.html)*

*[i.landsat.import](i.landsat.import.html), [i.landsat.qa](i.landsat.qa.html), [i.landsat.toar](https://grass.osgeo.org/grass-stable/manuals/i.landsat.toar.html)*

*[Landsat Collection 1 info](https://www.usgs.gov/core-science-systems/nli/landsat/landsat-collection-1?qt-science_support_page_related_con=1#qt-science_support_page_related_con)*

*[Landsat Collection 2 info](https://www.usgs.gov/core-science-systems/nli/landsat/landsat-collection-2?qt-science_support_page_related_con=2#qt-science_support_page_related_con)*

## <span id="author">AUTHOR</span>

<a href="https://veroandreo.gitlab.io/" target="_blank">Veronica Andreo</a>, CONICET, Argentina.

## SOURCE CODE

Available at: [i.landsat.download source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.landsat/i.landsat.download) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.landsat/i.landsat.download))

Latest change: Tuesday Nov 10 19:11:07 2026 in commit: f75f0c4250ee2a7e77e397d024e47beed767f48b

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
