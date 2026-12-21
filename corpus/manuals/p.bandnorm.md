<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.bandnorm*** - Band-by-band normalisation for planetary hyperspectral cubes.  
Divides each band of a multi-band planetary raster cube (input.1, .2, ...) by a reference band or by a solar irradiance value from a CSV file. Used to convert radiance to reflectance factor.

## KEYWORDS

[Planetary](Planetary.html), [Noise & Calibration](topic_Noise_&_Calibration.html), [normalisation](keywords.html#normalisation), [multi-band](keywords.html#multi-band), [spectral](keywords.html#spectral)

## SYNOPSIS

<div id="name">

**p.bandnorm**  

</div>

**p.bandnorm --help**  

<div id="synopsis">

**p.bandnorm** **input**=*string* **output**=*string* \[**refband**=*integer*\] \[**irradiance**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*string* **\[required\]**  
Base name of input band rasters

**output**=*string* **\[required\]**  
Base name for output band rasters

**refband**=*integer*  
Reference band number (0=use band means)

Default: *0*

**irradiance**=*string*  
CSV file with solar irradiance per band (overrides refband)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.bandnorm* normalises each band of a multi-band GRASS imagery group to a common reference. Each pixel is divided by the mean (or median) of a user-specified reference band, or by the mean of all bands. The result preserves spectral shape while removing illumination variations across the scene.

This step is applied before spectral analysis (e.g., *p.spectral.planet*, *p.mineral.indices*) to make band ratios and spectral angles insensitive to absolute brightness variations.

## <span id="examples">EXAMPLES</span>

Normalise OMEGA bands to band 10 (1.07 µm continuum):

<div class="code">

    p.bandnorm group=omega_cube reference_band=10 \
        output_group=omega_normalized

</div>

## <span id="notes">NOTES</span>

This module is the GRASS equivalent of the ISIS3 *bandnorm* application, which has long been used in CRISM, OMEGA, and Mariner Mars Coordinated Lander (MOLA-context) workflows to remove illumination-dependent brightness variations from multi-band cubes.

## <span id="references">REFERENCES</span>

- Pelkey, S. M., Mustard, J. F., Murchie, S., et al. (2007). "CRISM Multispectral Summary Products: Parameterizing Mineral Diversity on Mars from Reflectance." *Journal of Geophysical Research*, 112(E8), E08S14. [doi:10.1029/2006JE002831](https://doi.org/10.1029/2006JE002831)
- Sides, S. H., Becker, T. L., Becker, K. J., et al. (2017). "The USGS Integrated Software for Imagers and Spectrometers (ISIS3) Instrument Support, New Capabilities, and Releases." *Lunar and Planetary Science Conference*, 48, Abstract \#2739.
- USGS Astrogeology Science Center. "ISIS3 bandnorm Application." <https://isis.astrogeology.usgs.gov/Application/presentation/Tabbed/bandnorm/bandnorm.html>

## <span id="see-also">SEE ALSO</span>

*[p.cubenorm](p.cubenorm.html), [p.spectral.planet](p.spectral.planet.html), [p.mineral.indices](p.mineral.indices.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.bandnorm source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.bandnorm) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.bandnorm))

Latest change: Wednesday Jun 10 16:04:42 2026 in commit: b1a0e1bb2af44a90ca4cb419a7e5a8776cd07058

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
