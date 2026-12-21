<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***r.colors.out_sld*** - Exports the color table associated with a raster map layer in SLD format.

## KEYWORDS

[raster](raster.html), [export](topic_export.html), [color table](keywords.html#color%20table)

## SYNOPSIS

<div id="name">

**r.colors.out_sld**  

</div>

**r.colors.out_sld --help**  

<div id="synopsis">

**r.colors.out_sld** \[-**n**\] **map**=*name* \[**style_name**=*string*\] \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Propagate NULLs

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

**map**=*name* **\[required\]**  
Name of raster map

**style_name**=*string*  
Name for style

A name for the style which might be displayed on the server

Default: *GRASS GIS color table*

**output**=*name*  
Name for output SLD rules file

"-" to write to stdout

Default: *-*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

The module *r.colors.out_sld* exports the colors of a raster map into the Styled Layer Description (SLD) format according to OGC standard.

For raster maps of type CELL also labels are exported. The export of labels requires that the input map is entirely read and may thus take a bit longer than the export of continuous color rules (ramp).

Only if the flag **n** is given, the NaN values are written into the generated SLD file which leads e.g. in GeoServer to an error when using such SLD.

Currently only SLD v1.0.0 is implemented.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Exporting a color ramp
    r.colors.out_sld map=testmap style_name=Celsius

</div>

## <span id="see-also">SEE ALSO</span>

[r.colors.out](https://grass.osgeo.org/grass-stable/manuals/r.colors.out.html)

## <span id="references">REFERENCES</span>

<https://www.ogc.org/standard/sld>

## <span id="authors">AUTHORS</span>

Hamish Bowman  
Stefan Blumentrath, Norwegian Institute for Nature Research, Oslo, Norway

## SOURCE CODE

Available at: [r.colors.out_sld source code](https://github.com/OSGeo/grass-addons/tree/src/raster/r.colors.out_sld) ([history](https://github.com/OSGeo/grass-addons/commits/src/raster/r.colors.out_sld))

Latest change: Wednesday Mar 11 08:17:30 2026 in commit: 2a14bbb9928039c7c7d0ac539d42b08ff72c88f7

------------------------------------------------------------------------

[Main index](index.html) \| [Raster index](raster.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
