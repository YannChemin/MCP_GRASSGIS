<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.spice.subpoint*** - Sub-solar / sub-observer point of a body at a UTC epoch via SPICE.

## KEYWORDS

[Planetary](Planetary.html), [SPICE & Ephemeris](topic_SPICE_&_Ephemeris.html), [subpoint](keywords.html#subpoint)

## SYNOPSIS

<div id="name">

**p.spice.subpoint**  

</div>

**p.spice.subpoint --help**  

<div id="synopsis">

**p.spice.subpoint** \[-**g**\] **epoch**=*string* \[**point**=*string*\] \[**meta**=*name*\] \[**target**=*string*\] \[**frame**=*string*\] \[**observer**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Print in shell/script style (key=value)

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

**epoch**=*string* **\[required\]**  
UTC epoch (ISO-8601, e.g. 2028-06-01T00:00:00)

**point**=*string*  
Which sub-point(s) to report

Options: *sun, observer, both*

Default: *both*

**meta**=*name*  
Meta-kernel to load (default: the mapset's configured meta-kernel)

Name of input file

**target**=*string*  
Target body (default: mapset config, e.g. MOON)

**frame**=*string*  
Body-fixed frame (default: mapset config, e.g. MOON_ME)

**observer**=*string*  
Observer body for the sub-observer point (default: mapset config or EARTH)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#sub-solar-and-sub-earth-point-of-the-moon-(using-mapset-config)" class="toc">Sub-solar and sub-Earth point of the Moon (using mapset config)</a>
  - <a href="#script-style-output-for-one-epoch" class="toc">Script-style output for one epoch</a>
  - <a href="#override-target/frame-without-touching-the-mapset-config" class="toc">Override target/frame without touching the mapset config</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.spice.subpoint** prints the **sub-solar** and/or **sub-observer** (typically sub-Earth) point of a body at a given UTC epoch, computed with the adopted CSPICE library. It is both a teaching/debugging tool — to inspect the exact geometry a particular time produces — and the shared SPICE backend that *p.illumination.sunfraction* and *p.visibility.earth* call when run with `ephemeris=spice`.

By default the target body, body-fixed frame, observer and meta-kernel are taken from the mapset's SPICE configuration (set with *p.spice.config*); any of them can be overridden on the command line.

Longitudes are reported east-positive, in the planetocentric convention of the chosen body-fixed frame.

## <span id="parameters">PARAMETERS</span>

| Parameter | Type   | Default                  | Description                                      |
|-----------|--------|--------------------------|--------------------------------------------------|
| epoch     | string | *required*               | UTC epoch, ISO-8601 (e.g. `2028-06-01T00:00:00`) |
| point     | string | both                     | `sun`, `observer`, or `both`                     |
| meta      | file   | mapset config            | Meta-kernel to load                              |
| target    | string | mapset config / MOON     | Target body                                      |
| frame     | string | mapset config / IAU_MOON | Body-fixed frame                                 |
| observer  | string | mapset config / EARTH    | Observer body for the sub-observer point         |

## <span id="flags">FLAGS</span>

| Flag | Description                               |
|------|-------------------------------------------|
| -g   | Print in shell/script style (`key=value`) |

## <span id="examples">EXAMPLES</span>

### <span id="sub-solar-and-sub-earth-point-of-the-moon-(using-mapset-config)">Sub-solar and sub-Earth point of the Moon (using mapset config)</span>

<div class="code">

    p.spice.subpoint epoch=2028-06-01T00:00:00

</div>

### <span id="script-style-output-for-one-epoch">Script-style output for one epoch</span>

<div class="code">

    p.spice.subpoint epoch=2028-06-01T00:00:00 point=sun -g

</div>

### <span id="override-target/frame-without-touching-the-mapset-config">Override target/frame without touching the mapset config</span>

<div class="code">

    p.spice.subpoint epoch=2030-01-01T00:00:00 target=MARS frame=IAU_MARS \
        meta=$HOME/.grass8/p_spice/meta/mars.tm

</div>

## <span id="notes">NOTES</span>

The meta-kernel (`mk=`) must furnish LSK, PCK, SPK, and (if required) FK kernels for both the observer and the target body. NAIF SPICE error messages are forwarded directly to the GRASS error stream; consult the NAIF "SPICE Required Reading" documents for kernel diagnostics. Use *p.spice.config* to set the default meta-kernel for a mapset.

## <span id="see-also">SEE ALSO</span>

*[p.in.spice](p.in.spice.html), [p.spice.config](p.spice.config.html), [p.illumination.sunfraction](p.illumination.sunfraction.html), [p.visibility.earth](p.visibility.earth.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.spice.subpoint source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.spice.subpoint) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.spice.subpoint))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
