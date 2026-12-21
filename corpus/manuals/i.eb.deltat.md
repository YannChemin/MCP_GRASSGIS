<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.eb.deltat*** - Computes the difference of temperature between surface skin temperature and air temperature at 2m as part of sensible heat flux calculations.

## KEYWORDS

[imagery](imagery.html), [energy balance](topic_energy_balance.html), [SEBAL](keywords.html#SEBAL), [SEBS](keywords.html#SEBS), [delta T](keywords.html#delta%20T)

## SYNOPSIS

<div id="name">

**i.eb.deltat**  

</div>

**i.eb.deltat --help**  

<div id="synopsis">

**i.eb.deltat** \[-**w**\] **tempk**=*name* **delta**=*name* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-w**  
Wim's generic table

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

**tempk**=*name* **\[required\]**  
Name of the surface skin temperature map \[Kelvin\]

Default: *tempk*

**delta**=*name* **\[required\]**  
Name of the output delta layer

Default: *delta*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#todo" class="toc">TODO</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.eb.deltat* calculates the difference of temperature between two heights. Generally considered between surface skin temperature and air temperature ~2m above the skin (soil/canopy/etc). This approximation is found in Pawan (2004) and is used for initialization of the sensible heat flux iterations in SEBAL (Bastiaanssen, 1995).

## <span id="notes">NOTES</span>

This is found in Pawan (2004). This is the case of a Landsat satellite image of Oct 8, 2003, located in Portugal. He also mentions a strange equation for MODIS of January 13, 2003. delta T = -3440.37 +12.18404 \* LST. Of course the intercept looks like the LST band is still in storage format (\*10000). Additionally, it is worth menitoning that Pawan only created this map once, and used it all the time. This is certainly because he created the relationship from some field data and found it reliable enough not to modify this parameter anymore, leading to a simplified iteration process of SEBAL, changing only the rah parameter through the iterations of H,L,psi,rah.

## <span id="todo">TODO</span>

## <span id="see-also">SEE ALSO</span>

*[i.eb.h0](i.eb.h0.html)*

## <span id="author">AUTHOR</span>

Yann Chemin, Asian Institute of Technology, Thailand

## SOURCE CODE

Available at: [i.eb.deltat source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.eb.deltat) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.eb.deltat))

Latest change: Thursday Mar 05 14:47:35 2026 in commit: 4c42dd04e997b9d499eadc436b12d18c1083a461

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
