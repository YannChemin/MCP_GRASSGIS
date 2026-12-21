<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.target.info*** - Display physical constants for a solar system body.  
Reports radii, GM, rotation period, NAIF body-fixed frame name, and recommended GRASS map projection for a named planetary body. Use -j for JSON output or -g to print g.proj parameters.

## KEYWORDS

[Planetary](Planetary.html), [Utilities](topic_Utilities.html), [body constants](keywords.html#body%20constants), [SPICE](keywords.html#SPICE), [target](keywords.html#target)

## SYNOPSIS

<div id="name">

**p.target.info**  

</div>

**p.target.info --help**  

<div id="synopsis">

**p.target.info** \[-**jg**\] **body**=*string* \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-j**  
Print JSON output

**-g**  
Print g.proj command for this body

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
Target body name

Options: *Mercury, Venus, Moon, Mars, Phobos, Deimos, Vesta, Ceres, Enceladus, Titan, Pluto*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.target.info* prints physical and geometric properties of a planetary target body using SPICE PCK (Planetary Constants Kernel) data. For a given NAIF body name or ID, the module reads the PCK kernel and reports:

- Tri-axial radii (a, b, c) in km
- Mean radius and volumetric mean radius
- Gravitational parameter GM (km³/s²)
- Rotation period (hours)
- Reference frame name
- IAU working-group report year

Optionally writes the properties to a GRASS raster's history metadata.

## <span id="examples">EXAMPLES</span>

Print properties of Mars using pck00010.tpc:

<div class="code">

    p.target.info target=MARS pck=pck00010.tpc

</div>

Write Moon properties to a raster's metadata:

<div class="code">

    p.target.info target=MOON pck=pck00010.tpc \
        attach_to=lola_dem

</div>

## <span id="references">REFERENCES</span>

- Archinal, B.A. et al. (2018). Report of the IAU Working Group on Cartographic Coordinates and Rotational Elements: 2015. *Celestial Mechanics and Dynamical Astronomy* 130(3):22. doi:[10.1007/s10569-017-9805-5](https://doi.org/10.1007/s10569-017-9805-5)

- Acton, C.H. (1996). Ancillary data services of NASA's NAIF. *Planetary and Space Science* 44(1):65–70. doi:[10.1016/0032-0633(95)00107-7](https://doi.org/10.1016/0032-0633(95)00107-7)

## <span id="notes">NOTES</span>

PCK data coverage varies by body; body constants for recent missions are in `pck00011.tpc` (Cassini/Juno era). If the requested body is not in the loaded kernels the module exits with a SPICE error. Standard NAIF body IDs are used (Moon = 301, Mars = 499, Titan = 606); named aliases are resolved via the loaded FK kernel.

## <span id="see-also">SEE ALSO</span>

*[p.spiceinit](p.spiceinit.html), [p.caminfo](p.caminfo.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.target.info source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.target.info) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.target.info))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
