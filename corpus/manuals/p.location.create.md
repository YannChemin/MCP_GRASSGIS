<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.location.create*** - Create a GRASS GIS location for a planetary body.  
Creates a new GRASS location configured with the correct ellipsoid (from the built-in body database or custom radii) and projection for a solar system body. Sets a sensible default region (full-globe or polar cap) at the requested resolution. Must be run from inside any existing GRASS session.

## KEYWORDS

[Planetary](Planetary.html), [Setup & Location](topic_Setup_&_Location.html), [location](keywords.html#location), [projection](keywords.html#projection), [ellipsoid](keywords.html#ellipsoid)

## SYNOPSIS

<div id="name">

**p.location.create**  

</div>

**p.location.create --help**  

<div id="synopsis">

**p.location.create** \[-**p**\] \[**body**=*string*\] \[**location**=*string*\] \[**projection**=*string*\] \[**res**=*float*\] \[**lon_0**=*float*\] \[**lat_0**=*float*\] \[**lat_1**=*float*\] \[**lat_2**=*float*\] \[**semi_major**=*float*\] \[**semi_minor**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-p**  
Print the PROJ.4 string that would be used and exit (dry run)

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

**body**=*string*  
Planetary body (mars\|moon\|venus\|mercury\|titan\|ceres\|enceladus\|europa\|custom)

Reads semi-major/minor axes from the built-in body database. Use custom with semi_major= and semi_minor=.

Options: *mars, moon, venus, mercury, titan, ceres, enceladus, europa, custom*

Default: *mars*

**location**=*string*  
Name of the new GRASS location (default: body name)

**projection**=*string*  
Map projection

Options: *latlong, eqc, sinu, north_stereo, south_stereo, merc, lcc, laea, ortho*

Default: *latlong*

**latlong**: Geographic lat/lon (degrees)

**eqc**: Equidistant cylindrical (simple cylindrical) — standard planetary base map

**sinu**: Sinusoidal equal-area — low-distortion for full-globe maps

**north_stereo**: North polar stereographic

**south_stereo**: South polar stereographic

**merc**: Mercator — low-latitude strips

**lcc**: Lambert Conformal Conic — regional maps at mid-latitudes

**laea**: Lambert Azimuthal Equal-Area — hemispheric maps

**ortho**: Orthographic — visualisation

**res**=*float*  
Resolution (degrees for latlong, metres for projected; 0=skip region setup)

Default: *0.01*

**lon_0**=*float*  
Central / reference longitude (degrees)

Default: *0.0*

**lat_0**=*float*  
Projection centre latitude (for lcc/laea/ortho/stere)

Default: *0.0*

**lat_1**=*float*  
First standard parallel for lcc (degrees)

Default: *30.0*

**lat_2**=*float*  
Second standard parallel for lcc (degrees)

Default: *60.0*

**semi_major**=*float*  
Custom equatorial radius in metres (body=custom)

**semi_minor**=*float*  
Custom polar radius in metres (body=custom; default = semi_major)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#body-database" class="toc">Body database</a>
  - <a href="#projections" class="toc">Projections</a>
  - <a href="#resolution" class="toc">Resolution</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.location.create* creates a new GRASS GIS location configured with the correct ellipsoid and projection for a solar system body. It sets a full-body default region at the requested resolution so the new location is immediately usable without additional `g.region` setup.

**Must be run from inside an existing GRASS session** (any location/mapset). The new location is created in the same GISDBASE as the current session.

### <span id="body-database">Body database</span>

Built-in bodies (IAU 2015/2018 reference radii):

| `body=`     | Name      | a (m)         | b (m)              |
|-------------|-----------|---------------|--------------------|
| `mars`      | Mars      | 3 396 190     | 3 376 200          |
| `moon`      | Moon      | 1 737 400     | 1 737 400 (sphere) |
| `venus`     | Venus     | 6 051 800     | 6 051 800 (sphere) |
| `mercury`   | Mercury   | 2 439 700     | 2 439 700 (sphere) |
| `titan`     | Titan     | 2 574 730     | 2 574 730 (sphere) |
| `ceres`     | Ceres     | 482 060       | 445 940            |
| `enceladus` | Enceladus | 256 600       | 248 300            |
| `europa`    | Europa    | 1 562 090     | 1 562 090 (sphere) |
| `custom`    | —         | `semi_major=` | `semi_minor=`      |

### <span id="projections">Projections</span>

| `projection=`  | PROJ.4                       | Typical use                                      |
|----------------|------------------------------|--------------------------------------------------|
| `latlong`      | `+proj=longlat`              | GIS analysis, band-depth maps, baselines         |
| `eqc`          | Equidistant cylindrical      | Standard planetary base map (simple cylindrical) |
| `sinu`         | Sinusoidal                   | Equal-area full-globe maps                       |
| `north_stereo` | Polar stereographic N        | Arctic / north polar cap                         |
| `south_stereo` | Polar stereographic S        | South polar cap                                  |
| `merc`         | Mercator                     | Low-latitude navigation strips                   |
| `lcc`          | Lambert Conformal Conic      | Regional mid-latitude maps (two std. parallels)  |
| `laea`         | Lambert Azimuthal Equal-Area | Hemispheric equal-area                           |
| `ortho`        | Orthographic                 | Visualisation only                               |

### <span id="resolution">Resolution</span>

For `latlong`, `res=` is in **degrees**. For all projected modes, `res=` is in **metres**. Set `res=0` to skip region setup (e.g. if you will import a raster and align the region to it with `g.region raster=...`).

## <span id="parameters">PARAMETERS</span>

| Parameter     | Default     | Description                                             |
|---------------|-------------|---------------------------------------------------------|
| `body=`       | mars        | Planetary body                                          |
| `location=`   | (body name) | New GRASS location name                                 |
| `projection=` | latlong     | Map projection                                          |
| `res=`        | 0.01        | Resolution (degrees or metres)                          |
| `lon_0=`      | 0.0         | Central / reference longitude                           |
| `lat_0=`      | 0.0         | Centre latitude (for lcc/laea/ortho)                    |
| `lat_1=`      | 30.0        | First standard parallel (lcc)                           |
| `lat_2=`      | 60.0        | Second standard parallel (lcc)                          |
| `semi_major=` |             | Custom equatorial radius in metres                      |
| `semi_minor=` |             | Custom polar radius (default = semi_major)              |
| `-p`          |             | Print PROJ.4 string and exit (dry run, no GRASS needed) |

## <span id="examples">EXAMPLES</span>

Mars location, geographic lat/lon at 0.01° (≈ 600 m at equator):

<div class="code">

    p.location.create body=mars projection=latlong res=0.01

</div>

Moon, simple cylindrical at 500 m/pixel (typical global mosaic):

<div class="code">

    p.location.create body=moon projection=eqc res=500 location=moon_eqc

</div>

Mars, north polar stereographic at 1 km for OMEGA north cap analysis:

<div class="code">

    p.location.create body=mars projection=north_stereo res=1000 location=mars_nps

</div>

Venus custom — large-scale regional sinusoidal map:

<div class="code">

    p.location.create body=venus projection=sinu res=2000 lon_0=0 location=venus_sinu

</div>

Dry-run: print PROJ.4 without creating anything:

<div class="code">

    p.location.create -p body=titan projection=lcc lat_1=30 lat_2=60

</div>

## <span id="notes">NOTES</span>

- After creation, switch to the new location with `g.mapset -c mapset=PERMANENT location=<name>`.
- If you will import a specific instrument raster (e.g. via p.in.archive), use `res=0` then `g.region raster=<imported_map>` to align exactly to that product.
- The default region covers the full planetary surface (or full hemisphere for polar projections). Import a regional scene, then `g.region raster=<scene>` to zoom in.
- The `eqc` projection with `lat_ts=0` is the IAU/PDS standard "simple cylindrical" (also called equirectangular at 0° standard parallel), as used by USGS Astropedia and CTX global mosaics.

## <span id="see-also">SEE ALSO</span>

*g.proj*, *g.region*, *p.in.archive*, *p.target.info*

## SOURCE CODE

Available at: [p.location.create source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.location.create) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.location.create))

Latest change: Monday Jun 29 08:35:36 2026 in commit: 4991ce830166ab286a4823994ee9b148cac18065

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
