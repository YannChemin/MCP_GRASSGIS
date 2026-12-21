<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***m.tnm.download*** - Downloads data for specified polygon codes from The National Map (TNM).

## KEYWORDS

[USGS](USGS.html), [The National Map](topic_The_National_Map.html), [TNM](keywords.html#TNM)

## SYNOPSIS

<div id="name">

**m.tnm.download**  

</div>

**m.tnm.download --help**  

<div id="synopsis">

**m.tnm.download** \[-**dsufS**\] \[**dataset**=*string*\[,*string*,...\]\] \[**type**=*string*\] \[**code**=*string*\[,*string*,...\]\] \[**date_type**=*string*\] \[**start_date**=*string*\] \[**end_date**=*string*\] \[**separator**=*character*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
List supported datasets and exit

**-s**  
List supported states and exit

**-u**  
List URLs only without downloading

**-f**  
List filenames only without downloading

**-S**  
Compare file size for skipping downloads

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

**dataset**=*string\[,*string*,...\]*  
Dataset index, ID, or tag

**type**=*string*  
Polygon type

Options: *state, huc2, huc4, huc8*

Default: *state*

**code**=*string\[,*string*,...\]*  
Polygon code (state name, USPS code, FIPS code, or HUC number)

**date_type**=*string*  
Date type for search

Options: *created, updated, published*

Default: *published*

**start_date**=*string*  
Start date for search in YYYY-MM-DD

**end_date**=*string*  
End date for search in YYYY-MM-DD

**separator**=*character*  
Field separator

Special characters: pipe, comma, space, tab, newline

Default: *pipe*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*m.tnm.download* downloads data for specified polygon codes from [The National Map (TNM)](https://apps.nationalmap.gov/downloader/).

## <span id="notes">NOTES</span>

This module uses [the TNM Access REST APIs](https://apps.nationalmap.gov/tnmaccess/) to download TNM data.

## <span id="examples">EXAMPLES</span>

List supported datasets and exit:

<div class="code">

    # use indices, IDs, or tags to select datasets, but indices can change between
    # sessions
    m.tnm.download -d

</div>

List supported states and exit:

<div class="code">

    # use FIPS codes, USPS codes, or names to select states for type=state
    m.tnm.download -s

</div>

Download National Elevation Dataset (NED) 1-arcsecond files for Texas:

<div class="code">

    # find the dataset ID
    m.tnm.download -d | grep "NED.* 1 arc-second"
    m.tnm.download dataset=one-arc-second-dem type=state code=TX

</div>

Download National Watershed Boundary Dataset (WBD) files for HUC8 01010001:

<div class="code">

    # find the dataset ID
    m.tnm.download -d | grep WBD
    m.tnm.download dataset=watershed-boundary-dataset type=huc8 code=01010001

</div>

## <span id="see-also">SEE ALSO</span>

*[m.cdo.download](m.cdo.download.html)*

## <span id="author">AUTHOR</span>

[Huidae Cho](mailto:grass4u@gmail%20com), New Mexico State University

## SOURCE CODE

Available at: [m.tnm.download source code](https://github.com/OSGeo/grass-addons/tree/src/misc/m.tnm.download) ([history](https://github.com/OSGeo/grass-addons/commits/src/misc/m.tnm.download))

Latest change: Monday Jun 22 12:53:40 2026 in commit: 425b037ef1e9b0e72e14a0db5b7ba685ba4c21a4

------------------------------------------------------------------------

[Main index](index.html) \| [Miscellaneous index](miscellaneous.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
