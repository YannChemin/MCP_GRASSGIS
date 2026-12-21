<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.download.project*** - Download GRASS project from the web  
Get GRASS project from an URL or file path

## KEYWORDS

[general](general.html), [data](topic_data.html), [download](keywords.html#download), [import](keywords.html#import)

## SYNOPSIS

<div id="name">

**g.download.project**  

</div>

**g.download.project --help**  

<div id="synopsis">

**g.download.project** **url**=*string* \[**name**=*name*\] \[**path**=*path*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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

**url**=*string* **\[required\]**  
URL of the archive with a project to be downloaded

URL of ZIP, TAR.GZ, or other similar archive

**name**=*name*  
Project (location) name

Project name (not path to project)

**path**=*path*  
GRASS database directory

Default: path to the current GRASS database

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#download-the-full-grass-sample-project-within-a-running-session" class="toc">Download the full GRASS sample project within a running session</a>
  - <a href="#download-the-full-grass-sample-project-in-a-temporary-session" class="toc">Download the full GRASS sample project in a temporary session</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.download.project* downloads an archived (e.g., `.zip` or `.tar.gz`) project (previously called location) from a given URL and unpacks it to a specified or current GRASS Spatial Database. The URL can be also an archive on the local disk given with the `file://` scheme. If the archive contains a directory which contains a project, the module will recognize that and use the project automatically. The first directory which is a project is used. Other projects or any other files are ignored.

## <span id="examples">EXAMPLES</span>

### <span id="download-the-full-grass-sample-project-within-a-running-session">Download the full GRASS sample project within a running session</span>

Download and unpack the full North Carolina sample project into the user's HOME directory:

<div class="code">

    g.download.project url=https://grass.osgeo.org/sampledata/north_carolina/nc_spm_full_v2beta1.tar.gz path=$HOME

</div>

### <span id="download-the-full-grass-sample-project-in-a-temporary-session">Download the full GRASS sample project in a temporary session</span>

In a temporary session, download and unpack the full North Carolina sample project into the user's HOME directory:

<div class="code">

    grass --tmp-project XY --exec g.download.project url=https://grass.osgeo.org/sampledata/north_carolina/nc_spm_full_v2beta1.tar.gz path=$HOME

</div>

## <span id="see-also">SEE ALSO</span>

*[g.mapset](g.mapset.html), [g.mapsets](g.mapsets.html), [r.proj](r.proj.html), [v.proj](v.proj.html), [g.proj.all](https://grass.osgeo.org/grass-stable/manuals/addons/g.proj.all.html)*

## <span id="author">AUTHOR</span>

Vaclav Petras, [NCSU GeoForAll Lab](http://geospatial.ncsu.edu/geoforall/)

## SOURCE CODE

Available at: [g.download.project source code](https://github.com/OSGeo/grass/tree/main/scripts/g.download.project) ([history](https://github.com/OSGeo/grass/commits/main/scripts/g.download.project))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
