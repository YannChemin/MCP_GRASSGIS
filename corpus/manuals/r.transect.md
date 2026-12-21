<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.transect*** - Outputs raster map layer values lying along user defined transect line(s).

## KEYWORDS

[raster](raster.html), [profile](topic_profile.html), [transect](keywords.html#transect)

## SYNOPSIS

<div id="name">

**r.transect**  

</div>

**r.transect --help**  

<div id="synopsis">

**r.transect** \[-**g**\] **map**=*name* **line**=*east,north,azimuth,distance*\[,*east,north,azimuth,distance*,...\] \[**null_value**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Output easting and northing in first two columns of four column output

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

**map**=*name* **\[required\]**  
Raster map to be queried

**line**=*east,north,azimuth,distance\[,*east,north,azimuth,distance*,...\]* **\[required\]**  
Transect definition

**null_value**=*string*  
String representing NULL value

Default: *\**

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*r.transect* outputs, in ASCII, the values in a raster map which lie along one or more user-defined transect lines. The transects are described by their starting coordinates, azimuth, and distance.

The **line** parameter is a definition of (each) transect line, specified by the geographic coordinates of its starting point (*easting, northing*), the angle and direction of its travel (*azimuth*), and its distance (*distance*).

The *azimuth* is an angle, in degrees, measured to the east of north. The *distance* is in map units (meters for a metered database, like UTM).

The **null** parameter can optionally be set to change the character string representing null values.

## <span id="notes">NOTES</span>

This program is a front-end to the *[r.profile](r.profile.html)* program. It simply converts the azimuth and distance to an ending coordinate and then runs *[r.profile](r.profile.html)*. There once were **width=** and **result=***raw\|median\|average* options which are not currently implemented.

## <span id="see-also">SEE ALSO</span>

*[r.profile](r.profile.html), [wxGUI profile tool](wxGUI.html)*

## <span id="author">AUTHOR</span>

Michael Shapiro, U.S. Army Construction Engineering Research Laboratory

## SOURCE CODE

Available at: [r.transect source code](https://github.com/OSGeo/grass/tree/main/raster/r.transect) ([history](https://github.com/OSGeo/grass/commits/main/raster/r.transect))

Latest change: Wednesday Sep 02 22:25:59 2026 in commit: ba172cdc5e8f3bd458e070d5098b7421a937f932

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
