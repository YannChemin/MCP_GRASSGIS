<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.gravity*** - Bouguer gravity anomaly computation (full slab).

## KEYWORDS

[imagery](imagery.html), [gravity](topic_gravity.html), [Bouguer](keywords.html#Bouguer), [Eotvos](keywords.html#Eotvos), [Free Air](keywords.html#Free%20Air)

## SYNOPSIS

<div id="name">

**i.gravity**  

</div>

**i.gravity --help**  

<div id="synopsis">

**i.gravity** **gravity_obs**=*name* **elevation**=*name* **latitude**=*name* **flight_azimuth**=*name* **flight_velocity**=*name* **slab_density**=*name* **terrain_corr**=*name* **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**--overwrite**  
Allow output files to overwrite existing files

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

**gravity_obs**=*name* **\[required\]**  
Name of the observed gravity map \[mGal\]

Default: *gravity_obs*

**elevation**=*name* **\[required\]**  
Name of the elevation map \[m\]

Default: *dem*

**latitude**=*name* **\[required\]**  
Name of the latitude map \[dd.ddd\]

Default: *lat*

**flight_azimuth**=*name* **\[required\]**  
Name of the flight azimuth map (clockwise from North) \[dd.ddd\]

Default: *flight_azimuth*

**flight_velocity**=*name* **\[required\]**  
Name of the flight velocity \[kph\]

Default: *flight_velocity*

**slab_density**=*name* **\[required\]**  
Name of the slab density \[kg/m3\]

Default: *slab_density*

**terrain_corr**=*name* **\[required\]**  
Name of the terrain correction map \[\]

Default: *terrain_corr*

**output**=*name* **\[required\]**  
Name of the Bouguer gravity anomaly \[mGal\]

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.gravity* calculates the Bouguer gravity anomaly (after Mussett and Khan).  
Bouguer anomaly computation require:

- g_obs=observed gravity
- freeair_corr=free air correction
- bouguer_corr=bouguer correction
- terrain_corr=terrain correction
- latitude_corr=latitude correction
- eotvos_corr=eotvos correction

## <span id="notes">NOTES</span>

- International Gravity Formula (mGal), lambda=latitude (dd)
- Eotvos correction (mGal), v=velocity (kph), lambda=latitude (dd), alpha=direction of travel measured clockwise from North
- Free air Correction (mGal), h=height (m)
- Bouguer Correction (mGal), rho=density of slab (Mg/m3), h=height (m)
- 

For more details on the algorithms see \[1\].

## <span id="see-also">SEE ALSO</span>

*[i.latlon](i.latlon.html)*

## <span id="references">REFERENCES</span>

\[1\] Mussett, A.E. and Khan, M.A, M.A. Looking into the Earth: An Introduction to Geological Geophysics.

## <span id="author">AUTHOR</span>

Yann Chemin, University of London at Birkbeck, United Kingdom.

## SOURCE CODE

Available at: [i.gravity source code](https://github.com/OSGeo/grass-addons/tree/src/imagery/i.gravity) ([history](https://github.com/OSGeo/grass-addons/commits/src/imagery/i.gravity))

Latest change: Wednesday Jun 17 14:49:28 2026 in commit: fea334c4c856ed717c54791c537c7e3634ae2ecb

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
