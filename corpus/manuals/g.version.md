<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.version*** - Displays GRASS version info.  
Optionally also prints build or copyright information.

## KEYWORDS

[general](general.html), [support](topic_support.html), [citing](keywords.html#citing), [copyright](keywords.html#copyright), [version](keywords.html#version), [license](keywords.html#license)

## SYNOPSIS

<div id="name">

**g.version**  

</div>

**g.version --help**  

<div id="synopsis">

**g.version** \[-**cxbreg**\] \[**format**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Print also the copyright message

**-x**  
Print also the citation options

**-b**  
Print also the build information

**-r**  
Print also the GIS library revision number and date

**-e**  
Print also extended info for additional libraries

GDAL/OGR, PROJ, GEOS

**-g**  
Print info in shell script style (including Git reference commit) \[deprecated\]

This flag is deprecated and will be removed in a future release. Use format=shell instead.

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

**format**=*name*  
Output format

Options: *plain, shell, json*

Default: *plain*

**plain**: Human readable text output

**shell**: shell script style text output

**json**: JSON (JavaScript Object Notation)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#basic-info" class="toc">Basic info</a>
  - <a href="#gis-library-info" class="toc">GIS Library info</a>
  - <a href="#full-info-in-shell-script-style" class="toc">Full info in shell script style</a>
- <a href="#citing-grass" class="toc">Citing GRASS</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.version* prints to standard output the GRASS version number, date, the GRASS copyright (**-c** flag), and GRASS build information (**-b** flag).

## <span id="notes">NOTES</span>

This program requires no command line arguments; the user simply types *g.version* on the command line to see the version number and date of the GRASS software currently being run by the user.

Information about GRASS core [GIS Library](https://grass.osgeo.org/programming8/gislib.html) can be printed by **-r** flag.

Version numbers of additional libraries like [PROJ](https://proj.org/), [GDAL/OGR](https://gdal.org/) or [GEOS](https://trac.osgeo.org/geos) are printed by **-e** flag.

See also function `version()` from [Python Scripting Library](https://grasswiki.osgeo.org/wiki/GRASS_Python_Scripting_Library).

<div class="code">

    import grass.script as gcore

    print gcore.version()

</div>

## <span id="examples">EXAMPLES</span>

### <span id="basic-info">Basic info</span>

<div class="code">

    g.version

    GRASS 8.4.0 (2024)

</div>

### <span id="gis-library-info">GIS Library info</span>

<div class="code">

    g.version -r

    GRASS 8.4.0 (2024)
    libgis revision: c9e8576cf
    libgis date: 2024-04-27T09:38:49+00:00

</div>

### <span id="full-info-in-shell-script-style">Full info in shell script style</span>

<div class="code">

    g.version -rge

    version=8.4.0
    date=2024
    revision=d57f40906
    build_date=2024-05-23
    build_platform=x86_64-pc-linux-gnu
    build_off_t_size=8
    libgis_revision=c9e8576cf
    libgis_date=2024-04-27T09:38:49+00:00
    proj=8.2.1
    gdal=3.4.3
    geos=3.9.2
    sqlite=3.36.0

</div>

Note: if `revision=exported` is reported instead of the git hash then the `git` program was not available during compilation of GRASS and the source code did not contain the `.git/` subdirectory (requires e.g. to `git clone` the GRASS [software repository](https://github.com/OSGeo/grass/).)

## <span id="citing-grass">Citing GRASS</span>

The GRASS Development Team has invested significant time and effort in creating GRASS, please cite it when using it for data analysis. The GRASS [Web site](https://grass.osgeo.org/about/license/) offers citations in different styles.

## <span id="authors">AUTHORS</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory  
Extended info by Martin Landa, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [g.version source code](https://github.com/OSGeo/grass/tree/main/general/g.version) ([history](https://github.com/OSGeo/grass/commits/main/general/g.version))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
