<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***m.prism.download*** - Downloads data from the PRISM Climate Group.

## KEYWORDS

[PRISM](PRISM.html), [Climate data](topic_Climate_data.html)

## SYNOPSIS

<div id="name">

**m.prism.download**  

</div>

**m.prism.download --help**  

<div id="synopsis">

**m.prism.download** \[-**duf**\] \[**dataset**=*string*\[,*string*,...\]\] \[**start_date**=*string*\] \[**end_date**=*string*\] \[**separator**=*character*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-d**  
List supported datasets and exit

**-u**  
List URLs only without downloading

**-f**  
List filenames only without downloading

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
Dataset index or ID

**start_date**=*string*  
Start date for search in YYYY-MM-DD (today for today; first for first date of first data year)

**end_date**=*string*  
End date for search in YYYY-MM-DD (today for today; first for last date of first data year)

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

*m.prism.download* downloads data from [the PRISM Climate Group](https://prism.oregonstate.edu/).

## <span id="notes">NOTES</span>

This module anonymously logs in to [their FTP server](ftp://ftp.prism.oregonstate.edu/) ([HTTPS server](https://ftp.prism.oregonstate.edu/) for easier browsing) and download climate data for a specified time period.

## <span id="examples">EXAMPLES</span>

List supported datasets and exit:

<div class="code">

    # use indices or datasets, but indices can change between module versions
    m.prism.download -d

</div>

Download daily precipitation from 2020-01-01 to today:

<div class="code">

    # find the dataset name
    m.prism.download -d | grep "daily" # found daily/ppt

    # just list URLs for now
    m.prism.download dataset=daily/ppt start_date=2020-01-01 end_date=today -u sep=newline

    # actually download files
    m.prism.download dataset=daily/ppt start_date=2020-01-01 end_date=today

    # do something with the downloaded files
    for file in $(m.prism.download dataset=daily/ppt start_date=2020-01-01 end_date=today -f sep=newline); do
        echo $file
        unzip $file
        # more tasks...
    done

</div>

## <span id="see-also">SEE ALSO</span>

*[m.cdo.download](m.cdo.download.html), [m.tnm.download](m.tnm.download.html)*

## <span id="author">AUTHOR</span>

[Huidae Cho](mailto:grass4u@gmail%20com), New Mexico State University

## SOURCE CODE

Available at: [m.prism.download source code](https://github.com/OSGeo/grass-addons/tree/src/misc/m.prism.download) ([history](https://github.com/OSGeo/grass-addons/commits/src/misc/m.prism.download))

Latest change: Friday Feb 27 14:40:02 2026 in commit: 1de1d5fe860cd77fea7826131f2a0d53da30426f

------------------------------------------------------------------------

[Main index](index.html) \| [Miscellaneous index](miscellaneous.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
