<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.extension.github*** - Downloads and installs extensions from GRASS Addons repository using g.extension

## KEYWORDS

[general](general.html), [installation](topic_installation.html), [extensions](keywords.html#extensions), [addons](keywords.html#addons), [download](keywords.html#download), [github](keywords.html#github)

## SYNOPSIS

<div id="name">

**g.extension.github**  

</div>

**g.extension.github --help**  

<div id="synopsis">

**g.extension.github** \[-**sf**\] **extension**=*name* **operation**=*string* \[**url**=*url*\] \[**submodule**=*string*\] \[**reference**=*Branch or commit hash as reference*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Install system-wide (may need system administrator rights)

**-f**  
Force removal when uninstalling extension (operation=remove)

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

**extension**=*name* **\[required\]**  
Name of extension to install or remove

Name of toolbox (set of extensions) when -t flag is given

**operation**=*string* **\[required\]**  
Operation to be performed

Options: *add, remove*

Default: *add*

**url**=*url*  
URL or directory to get the extension from (supported only on Linux and Mac)

The official repository is used by default. User can specify a ZIP file, directory or a repository on common hosting services. If not identified, Subversion repository is assumed. See manual for all options.

**submodule**=*string*  
Submodule of Multi-Addon to be installed

**reference**=*Branch or commit hash as reference*  
Specific branch or commit hash to fetch addon

Default: *main*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#download-and-install-of-a-specific-version-of-a-grass-extension" class="toc">Download and install of a specific version of a GRASS extension</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.extension.github* downloads and installs, removes or updates extensions (addons) from the official [GRASS GIS Addons repository](https://grass.osgeo.org/grass8/manuals/addons/). It uses *g.extension*. If a commit hash is set as **reference** then the addon downloads the extension from GitHub according to this hash and uses *g.extension* to install it.

## <span id="examples">EXAMPLES</span>

### <span id="download-and-install-of-a-specific-version-of-a-grass-extension">Download and install of a specific version of a GRASS extension</span>

Download and install a specific version of *i.sentinel* (identified via GitHub commit hash) into current GRASS GIS installation:

<div class="code">

    g.extension.github extension=i.sentinel -f reference=aff69a9a0dac8c68ccb877858675d84588b35bd2

</div>

## <span id="see-also">SEE ALSO</span>

*[g.extension](https://grass.osgeo.org/grass-stable/manuals/g.extension.html)*

## <span id="author">AUTHOR</span>

Anika Weinmann, [mundialis](https://www.mundialis.de/), Germany

## SOURCE CODE

Available at: [g.extension.github source code](https://github.com/OSGeo/grass-addons/tree/community/mundialis/g.extension.github) ([history](https://github.com/OSGeo/grass-addons/commits/community/mundialis/g.extension.github))

Latest change: Wednesday Sep 16 17:51:50 2026 in commit: 318b27d093d598c5ddb75a434ddf94a319a740c5

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
