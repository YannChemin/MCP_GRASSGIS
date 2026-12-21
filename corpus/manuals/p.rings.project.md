<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.rings.project*** - Project a raster to/from ring-plane cylindrical coordinates.  
Applies or inverts the RingCylindrical projection for planetary ring imaging (Saturn, Jupiter, Uranus). Forward: ring_radius/ring_lon → x/y map. Inverse (-i): x/y → ring_radius/ring_lon. The east,north of the current GRASS region are interpreted as ring_longitude,ring_radius respectively.

## KEYWORDS

[Planetary](Planetary.html), [Ring Plane Analysis](topic_Ring_Plane_Analysis.html), [ring plane](keywords.html#ring%20plane), [Saturn](keywords.html#Saturn), [projection](keywords.html#projection)

## SYNOPSIS

<div id="name">

**p.rings.project**  

</div>

**p.rings.project --help**  

<div id="synopsis">

**p.rings.project** \[-**ic**\] **input**=*name* **output**=*name* **center_radius**=*float* \[**center_lon**=*float*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-i**  
Inverse projection: (x,y) → (radius, longitude)

**-c**  
Clockwise ring longitude direction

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
Name of input raster map

**output**=*name* **\[required\]**  
Name for output raster map

**center_radius**=*float* **\[required\]**  
Ring radius at projection centre \[km\]

**center_lon**=*float*  
Ring longitude at centre \[deg\]

Default: *0.0*

</div>

<div class="toc">

#### Table of contents

- <a href="#p.rings.project---project-a-raster-to/from-ring-plane-cylindrical-coordinates" class="toc">p.rings.project - Project a raster to/from ring-plane cylindrical coordinates</a>
- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#usage" class="toc">USAGE</a>
- <a href="#saturn-ring-imaging-pipelines" class="toc">Saturn ring imaging pipelines</a>
  - <a href="#chain-a-—-soi-b-ring,-radlong-+-ringcylindrical-(analysis)" class="toc">Chain A — SOI B-ring, radlong + RingCylindrical (analysis)</a>
  - <a href="#chain-b-—-rev-014-b/a-ring,-polar-(display)" class="toc">Chain B — Rev 014 B/A ring, polar (display)</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

# p.rings.project - Project a raster to/from ring-plane cylindrical coordinates

## <span id="description">DESCRIPTION</span>

**p.rings.project** applies or inverts the RingCylindrical projection for planetary ring imaging. It operates on a raster that is already in ring_radius/ring_longitude coordinate space — created by **p.in.rings** — and reprojects it to a Cartesian (x, y) ring-plane map, or vice versa.

The current GRASS computational region defines the output grid. In the **forward direction** (default), east/west of the region are interpreted as ring_longitude \[deg\] and north/south as ring_radius \[km\]. In the **inverse direction** (`-i` flag), the roles are reversed.

**p.rings.project does not use SPICE** — it is a pure geometric coordinate transform. The raw-camera → ring_radius/ring_lon step is handled by **p.in.rings**.

## <span id="usage">USAGE</span>

<div class="code">

    p.rings.project input=<raster> output=<raster> \
        center_radius=<km> [center_lon=<deg>] [-i] [-c]

</div>

| Parameter       | Description                                                |
|-----------------|------------------------------------------------------------|
| `center_radius` | Ring radius at the projection centre \[km\]                |
| `center_lon`    | Ring longitude at the projection centre \[deg\], default 0 |
| `-i`            | Inverse: (x,y) → (ring_radius, ring_lon)                   |
| `-c`            | Clockwise ring longitude direction                         |

## <span id="saturn-ring-imaging-pipelines">Saturn ring imaging pipelines</span>

**p.rings.project** is Step 5 in Chain A (SOI B-ring, radlong + RingCylindrical analysis pipeline). Chain B (Rev 014, polar display) does not require this module because the `polar` projection from **p.in.rings** already produces a Cartesian km×km map with a correct aspect ratio.

### <span id="chain-a-—-soi-b-ring,-radlong-+-ringcylindrical-(analysis)">Chain A — SOI B-ring, radlong + RingCylindrical (analysis)</span>

Image `N1467344155_2.IMG`, 2004-07-01T03:11:40, inner B ring, 86 283–86 516 km. Full ready-to-run script: `$HOME/RSDATA/cassini_soi_b_ring.sh`.

<div class="code">

    # One-time: create an XY GRASS location for ring-plane coordinates
    grass -c XY ~/grassdata/saturn_rings

    # ── Step 1: SPICE kernels (p.spice.find) ──────────────────────────────────────
    p.spice.find spacecraft=CASSINI time="2004-07-01T03:11:40" \
        dest=$HOME/RSDATA/Saturn/kernels

    # ── Step 2: Raw image from OPUS (p.in.archive) ────────────────────────────
    p.in.archive opus_id=co-iss-n1467344155 output=N1467344155_raw

    # ── Step 3: Set radlong output region ────────────────────────────────────────
    # north/south = ring_radius [km],  east/west = ring_longitude [deg]
    g.region n=86550 s=86250 e=66.55 w=66.25 nsres=0.25 ewres=0.0003

    # ── Step 4: Project raw image to ring-plane space (p.in.rings) ───────────────
    KDIR="$HOME/RSDATA/Saturn/kernels"
    p.in.rings \
        input=N1467344155_raw output=N1467344155_rings \
        time="2004-07-01T03:11:40" instrument=-82360 \
        spacecraft=CASSINI body=SATURN frame=IAU_SATURN \
        projection=radlong filter="CL1/CL2" \
        kernels="${KDIR}/lsk/naif0012.tls,${KDIR}/sclk/cas00172.tsc,\
    ${KDIR}/ik/cas_iss_v10.ti,${KDIR}/fk/cas_v40.tf,\
    ${KDIR}/pck/cpck_rock_21Jan2011_merged.tpc,${KDIR}/pck/pck00010.tpc,\
    ${KDIR}/spk/040701AP_SCPSE_04173_04236.bsp,\
    ${KDIR}/ck/04183_04185ra.bc"

    # ── Step 5: RingCylindrical projection  ← this module ────────────────────────
    p.rings.project \
        input=N1467344155_rings output=N1467344155_ringcyl \
        center_radius=86400 center_lon=66.39
    r.colors map=N1467344155_ringcyl color=grey

    # ── Step 6: Radial statistics (p.rings.stats) ─────────────────────────────────
    p.rings.stats input=N1467344155_ringcyl \
        rmin=86250 rmax=86550 bin_width=5 \
        output=soi_bring_profile.csv radial=soi_bring_radial

</div>

The image covers:

- Ring radius: 86 283–86 516 km (inner B ring)
- Ring longitude: 66.27°–66.50°
- Image scale: ~0.23 km/pixel

### <span id="chain-b-—-rev-014-b/a-ring,-polar-(display)">Chain B — Rev 014 B/A ring, polar (display)</span>

Chain B uses `p.in.rings projection=polar` instead of `projection=radlong`, producing a Cartesian km×km map directly. **p.rings.project is not needed** in this chain; the display step is simply `d.rast`. See [p.in.rings](p.in.rings.html) or `$HOME/RSDATA/cassini_rev014_polar.sh` for the full polar pipeline.

## <span id="see-also">SEE ALSO</span>

- [p.spice.find](p.spice.find.html) — download NAIF kernels
- [p.in.archive](p.in.archive.html) — fetch raw PDS3 images from OPUS
- [p.in.rings](p.in.rings.html) — project raw camera image to ring_radius/ring_lon space
- [p.rings.stats](p.rings.stats.html) — statistical analysis of ring data
- [p.cam2map](p.cam2map.html) — project planetary surface images

## <span id="references">REFERENCES</span>

- Porco, C.C. et al. (2005). Cassini Imaging Science: Initial results on Saturn's rings. *Science* 307:1226–1236. doi:[10.1126/science.1108056](https://doi.org/10.1126/science.1108056)

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.rings.project source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.rings.project) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.rings.project))

Latest change: Monday Jun 22 22:33:11 2026 in commit: fe792fd1d342412fd3f5d6da307273b12ab192b2

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
