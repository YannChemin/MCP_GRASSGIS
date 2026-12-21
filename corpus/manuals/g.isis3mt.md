<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***g.isis3mt*** - Generates an ISIS3 map template file according to the current GRASS GIS coordinate reference system.

## KEYWORDS

[coordinates](coordinates.html), [projection](topic_projection.html)

## SYNOPSIS

<div id="name">

**g.isis3mt**  

</div>

**g.isis3mt --help**  

<div id="synopsis">

**g.isis3mt** \[-**a**\] **body**=*string* **out**=*string* \[**outres**=*float*\] \[**restype**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-a**  
Align ISIS3 data to the extents of the current GRASS region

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

**body**=*string* **\[required\]**  
Target planetary body

Options: *MOON, MERCURY, VENUS, MARS, Phobos, Deimos, JUPITER, Amalthea, Io, Europa, Ganymede, Callisto, SATURN, Janus, Epimetheus, Mimas, Enceladus, Tethys, Dione, Rhea, Titan, Hyperion, Iapetus, URANUS, Miranda, Ariel, Umbriel, Titania, Oberon, NEPTUNE*

**out**=*string* **\[required\]**  
Filename for the ISIS3 maptemplate to be generated

**outres**=*float*  
Resolution of the ISIS3 projected data (default is: camera resolution)

**restype**=*string*  
Resolution type: meters per pixel (mpp) or pixels per degree (ppd)

Options: *mpp, ppd*

Default: *mpp*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#note" class="toc">NOTE</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*g.isis3mt* Generates an ISIS3 map template file according to the current GRASS projection parameters

## <span id="note">NOTE</span>

The ISIS3 user should use `matchmap=yes` in `cam2mapi`.

## <span id="authors">AUTHORS</span>

Alessandro Frigeri, INA, Ispra, Italy  
Added to GRASS 7 by Yann Chemin

## SOURCE CODE

Available at: [g.isis3mt source code](https://github.com/OSGeo/grass-addons/tree/src/general/g.isis3mt) ([history](https://github.com/OSGeo/grass-addons/commits/src/general/g.isis3mt))

Latest change: Saturday Feb 28 09:16:42 2026 in commit: 911fb31e84a75ec9192a43f6e7118295636f5bdc

------------------------------------------------------------------------

[Main index](index.html) \| [General index](general.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
