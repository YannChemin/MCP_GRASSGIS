<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1a.angles*** - Computes the view and sun angles of every pixel of an L0 HySpex cube in sensor geometry.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [geometry](keywords.html#geometry), [sun position](keywords.html#sun%20position), [L1a](keywords.html#L1a)

## SYNOPSIS

<div id="name">

**i.hypro.L1a.angles**  

</div>

**i.hypro.L1a.angles --help**  

<div id="synopsis">

**i.hypro.L1a.angles** **input**=*name* **igm**=*string* **navigation**=*name* **map_project**=*string* \[**map_mapset**=*string*\] **dem_datum**=*string* \[**date**=*YYYY-MM-DD*\] **output**=*basename* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*name* **\[required\]**  
L0 cube (for its acquisition date)

**igm**=*string* **\[required\]**  
Base name of the IGM rasters \<igm\>\_x, \_y, \_z (i.hypro.L1a.igm)

**navigation**=*name* **\[required\]**  
Name of input vector map

Navigation in the map project (from i.hypro.L0.navigation)

**map_project**=*string* **\[required\]**  
Project (in the current database) holding the navigation

**map_mapset**=*string*  
Mapset of the map project

Default: *PERMANENT*

**dem_datum**=*string* **\[required\]**  
Vertical datum of the DEM used for the IGM (as in i.hypro.L1a.igm)

Options: *ellipsoidal, orthometric*

**date**=*YYYY-MM-DD*  
UTC acquisition date (default: from the cube's metadata)

**output**=*basename* **\[required\]**  
Base name of the rasters \<name\>\_vza, \_vaa, \_sza, \_saa (degrees)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L1a.angles* computes the view and sun angles of every pixel of an L0 HySpex cube, in sensor geometry, from its input geometry map (IGM, from *i.hypro.L1a.igm*) and its navigation (from *i.hypro.L0.navigation*). It writes four rasters, in degrees:

- `<output>_vza`: view zenith angle, from nadir, of the line from the camera to the ground point;
- `<output>_vaa`: view azimuth of that line, clockwise from true north;
- `<output>_sza`: sun zenith angle;
- `<output>_saa`: sun azimuth, clockwise from true north.

The view angles use the camera position of the pixel's scan line and the ground point of the IGM; **dem_datum** must be the one used for the IGM, so that the camera height is in the same vertical datum. The sun position is computed for every scan line, at its own position and GPS time converted to UTC (GPS time minus the leap seconds, 18 s since 2017), with the PSA algorithm of Blanco-Muriel et al. (2001). The date comes from the cube's metadata (acquisition time written by *i.hypro.L0.import*) or from **date**.

## <span id="notes">NOTES</span>

Differences from HyPro `GeoReferencing.calculate_sca` and `Geography.get_sun_angles`:

- The view azimuth is referred to true north, like the sun azimuth. HyPro referred it to grid north (the map's y axis), which differs by the grid convergence (-3 degrees at Hourtin in Lambert-93).
- View zenith angles of 40 degrees or more are kept. HyPro replaced them by 39 degrees, a limit of its atmospheric lookup table.
- The sun position is computed for every scan line, from UTC. HyPro used one position for the whole image and took GPS time as UTC (18 s late: 0.016 degree in zenith and 0.075 degree in azimuth at Hourtin).
- Null IGM pixels have null view angles.

With the same IGM and navigation, the view zenith angles equal HyPro's to within 1e-6 degree and the grid-referred azimuths to within 1e-4 degree.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L1a.angles input=hourtin_d2f4_02_vnir_L0 \
        igm=hourtin_d2f4_02_vnir_igm navigation=hourtin_d2f4_02_vnir_nav \
        map_project=lambert93 dem_datum=orthometric \
        output=hourtin_d2f4_02_vnir

</div>

## <span id="references">REFERENCES</span>

- Blanco-Muriel M, Alarcón-Padilla DC, López-Moratalla T & Lara-Coira M (2001). Computing the solar vector. Solar Energy 70(5): 431–441.

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L0.navigation](i.hypro.L0.navigation.html), [i.hypro.L1a.igm](i.hypro.L1a.igm.html), [r.sunmask](r.sunmask.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1a.angles source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1a.angles) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1a.angles))

Latest change: Tuesday Sep 29 07:07:38 2026 in commit: a4cf1ca92701dcb4b448bf5b7b795b633d08846a

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
