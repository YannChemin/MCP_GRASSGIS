<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.spice.config*** - Set or show the per-mapset SPICE configuration (meta-kernel, target body, body-fixed frame, observer).

## KEYWORDS

[Planetary](Planetary.html), [SPICE & Ephemeris](topic_SPICE_&_Ephemeris.html), [configuration](keywords.html#configuration)

## SYNOPSIS

<div id="name">

**p.spice.config**  

</div>

**p.spice.config --help**  

<div id="synopsis">

**p.spice.config** \[-**pa**\] \[**meta**=*name*\] \[**target**=*string*\] \[**frame**=*string*\] \[**observer**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Print the current mapset SPICE configuration and exit

**-a**  
Auto-detect target body and body-fixed frame from the Location CRS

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

**meta**=*name*  
SPICE meta-kernel (.tm) to activate for this mapset

Name of input file

**target**=*string*  
SPICE target body name (e.g. MOON, MARS)

**frame**=*string*  
Body-fixed reference frame (e.g. MOON_ME, IAU_MOON, IAU_MARS)

**observer**=*string*  
Observer body for sub-observer/visibility (default EARTH)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#auto-detection-from-the-crs" class="toc">Auto-detection from the CRS</a>
- <a href="#stored-keys" class="toc">STORED KEYS</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#auto-detect-body/frame-and-activate-a-meta-kernel" class="toc">Auto-detect body/frame and activate a meta-kernel</a>
  - <a href="#show-the-current-configuration" class="toc">Show the current configuration</a>
  - <a href="#configure-mars-explicitly" class="toc">Configure Mars explicitly</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.spice.config** sets or shows the active SPICE configuration for the **current GRASS mapset**: which meta-kernel to load, the target body, the body-fixed reference frame, and the observer body. The settings are stored in the mapset `VAR` file (via `g.gisenv store=mapset`), so every module that does real-ephemeris work — *p.illumination.sunfraction*, *p.visibility.earth*, *p.spice.subpoint* — reads one shared source of truth instead of taking raw kernel paths on each call.

### <span id="auto-detection-from-the-crs">Auto-detection from the CRS</span>

With the **-a** flag the module infers the **target body** and **body-fixed frame** from the Location's coordinate reference system (the semi-major axis reported by `g.proj -g`). For example a sphere of radius 1 737 400 m is recognised as the Moon with frame `MOON_ME`. This guarantees the SPICE sub-point longitudes are produced in the same east-positive planetocentric convention as the DEM, which is the usual source of silent errors when mixing SPICE with GIS data. Explicit `target=`/`frame=` options override detection.

If `frame=` is not given and the meta-kernel was produced by *p.in.spice*, the frame recorded in the meta-kernel's comment block is used.

## <span id="stored-keys">STORED KEYS</span>

| Key (mapset VAR)   | Meaning                                         |
|--------------------|-------------------------------------------------|
| `P_SPICE_META`     | Absolute path to the active meta-kernel (`.tm`) |
| `P_SPICE_TARGET`   | Target body name (e.g. `MOON`, `MARS`)          |
| `P_SPICE_FRAME`    | Body-fixed frame (e.g. `MOON_ME`, `IAU_MARS`)   |
| `P_SPICE_OBSERVER` | Observer body for visibility (default `EARTH`)  |

## <span id="parameters">PARAMETERS</span>

| Parameter | Type   | Default | Description                                         |
|-----------|--------|---------|-----------------------------------------------------|
| meta      | file   | —       | Meta-kernel (`.tm`) to activate (from *p.in.spice*) |
| target    | string | —       | SPICE target body name                              |
| frame     | string | —       | Body-fixed reference frame                          |
| observer  | string | EARTH   | Observer body for sub-observer/visibility           |

## <span id="flags">FLAGS</span>

| Flag | Description                                             |
|------|---------------------------------------------------------|
| -p   | Print the current mapset configuration and exit         |
| -a   | Auto-detect target body and frame from the Location CRS |

## <span id="notes">NOTES</span>

- The configuration is **per-mapset**: different mapsets in the same Location can use different kernels or frames.
- When a meta-kernel is set and the CSPICE library is available, the module runs a quick test sub-solar computation and reports it, so you get immediate feedback that the kernels load and the frame is valid.

## <span id="examples">EXAMPLES</span>

### <span id="auto-detect-body/frame-and-activate-a-meta-kernel">Auto-detect body/frame and activate a meta-kernel</span>

<div class="code">

    p.spice.config meta=$HOME/.grass8/p_spice/meta/moon-me.tm -a

</div>

### <span id="show-the-current-configuration">Show the current configuration</span>

<div class="code">

    p.spice.config -p

</div>

### <span id="configure-mars-explicitly">Configure Mars explicitly</span>

<div class="code">

    p.spice.config meta=.../mars.tm target=MARS frame=IAU_MARS

</div>

## <span id="see-also">SEE ALSO</span>

*[p.in.spice](p.in.spice.html), [p.spice.subpoint](p.spice.subpoint.html), [p.illumination.sunfraction](p.illumination.sunfraction.html), [p.visibility.earth](p.visibility.earth.html), [g.proj](https://grass.osgeo.org/grass-stable/manuals/g.proj.html), [g.gisenv](https://grass.osgeo.org/grass-stable/manuals/g.gisenv.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.spice.config source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.spice.config) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.spice.config))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
