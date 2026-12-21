<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***v.link.precip*** - Links time-windows to vector link map.

## KEYWORDS

[vector](vector.html)

## SYNOPSIS

<div id="name">

**v.link.precip**  

</div>

**v.link.precip --help**  

<div id="synopsis">

**v.link.precip** \[-**capr**\] **schema**=*string* \[**time**=*string*\] **type**=*string*\[,*string*,...\] **vector**=*string*\[,*string*,...\] \[**layername**=*string*\] \[**color**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-c**  
Create vector map

**-a**  
Create vector maps for all timewin

**-p**  
Print attribut table

**-r**  
Remove temp file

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

**schema**=*string* **\[required\]**  
Set schema name containing timewindows

**time**=*string*  
Set time "YYYY-MM-DD H:M:S"

**type**=*string\[,*string*,...\]* **\[required\]**  
Choose object type to connect

Options: *raingauge, links*

Default: *links*

**vector**=*string\[,*string*,...\]* **\[required\]**  
Choose MV representation

Options: *lines, points*

Default: *points*

**layername**=*string*  
Name of points layer to connect

**color**=*name*  
Set color table

Name of input file

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

## <span id="author">AUTHOR</span>

Matej Krejci, Czech Technical University in Prague, Czech Republic

## SOURCE CODE

Available at: [v.link.precip source code](https://github.com/OSGeo/grass-addons/tree/src/vector/v.link.precip) ([history](https://github.com/OSGeo/grass-addons/commits/src/vector/v.link.precip))

Latest change: Tuesday Feb 17 14:54:26 2026 in commit: 051b9c19442e746e2b51f9c5382809a45230b4c0

------------------------------------------------------------------------

[Main index](index.html) \| [Vector index](vector.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
