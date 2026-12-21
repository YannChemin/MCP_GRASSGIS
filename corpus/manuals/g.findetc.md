<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.findetc*** - Searches for GRASS support files.

## KEYWORDS

[general](general.html), [map management](topic_map_management.html), [scripts](keywords.html#scripts)

## SYNOPSIS

<div id="name">

**g.findetc**  

</div>

**g.findetc --help**  

<div id="synopsis">

**g.findetc** **file**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**file**=*string* **\[required\]**  
Name of an file or directory

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#output" class="toc">OUTPUT</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.findetc* is designed for Bourne shell scripts that need to search for support data, programs and subfoldrs in any number of directories as specified in GRASS_ADDON_ETC, plus the GRASS application etc/ directory. This is designed for addon scripts that are installed outside the GRASS application directory, such as a user's home or a system addon directory.

## <span id="output">OUTPUT</span>

*g.findetc* writes the full path to the file or directory to standard output

## <span id="see-also">SEE ALSO</span>

*[g.filename](g.filename.html), [g.findfile](g.findfile.html), [g.gisenv](g.gisenv.html), [g.mapsets](g.mapsets.html)*

## <span id="author">AUTHOR</span>

William Kyngesburye

## SOURCE CODE

Available at: [g.findetc source code](https://github.com/OSGeo/grass/tree/main/general/g.findetc) ([history](https://github.com/OSGeo/grass/commits/main/general/g.findetc))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
