<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.rings.stats*** - Compute azimuthal and radial statistics for a ring-plane raster.  
Given a ring-plane raster (north=ring_radius, east=ring_lon), computes radial profile (mean DN vs ring radius) and azimuthal profile (mean DN vs ring longitude). Profiles are written to text files.

## KEYWORDS

[Planetary](Planetary.html), [Ring Plane Analysis](topic_Ring_Plane_Analysis.html), [ring plane](keywords.html#ring%20plane), [statistics](keywords.html#statistics), [Saturn](keywords.html#Saturn)

## SYNOPSIS

<div id="name">

**p.rings.stats**  

</div>

**p.rings.stats --help**  

<div id="synopsis">

**p.rings.stats** **input**=*name* \[**output**=*name*\] \[**radial_profile**=*string*\] \[**azimuth_profile**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
Name of input raster map

**output**=*name*  
Output azimuthal-mean raster (optional, fills each row with azimuthal mean)

**radial_profile**=*string*  
Output text file: ring_radius mean_DN \[km, DN\]

**azimuth_profile**=*string*  
Output text file: ring_lon mean_DN \[deg, DN\]

</div>

<div class="toc">

#### Table of contents

- <a href="#p.rings.stats---radial-statistics-of-ring-brightness" class="toc">p.rings.stats - Radial statistics of ring brightness</a>
- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#saturn-ring-imaging-pipeline-—-chain-a-(full-context)" class="toc">Saturn ring imaging pipeline — Chain A (full context)</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

# p.rings.stats - Radial statistics of ring brightness

## <span id="description">DESCRIPTION</span>

*p.rings.stats* computes radial statistics of ring brightness from a ring-plane projected raster (output of *p.rings.project*). Pixels are binned into annular rings of width **bin_width** (km) from **rmin** to **rmax**, and statistics (mean, median, standard deviation, min, max) are computed for each radial bin, optionally as a function of longitude.

Output: a CSV table and optionally a radial profile GRASS raster of ring brightness versus radius.

## <span id="examples">EXAMPLES</span>

Compute a 5 km-wide radial brightness profile of the SOI B-ring:

<div class="code">

    p.rings.stats input=N1467344155_ringcyl \
        rmin=86250 rmax=86550 bin_width=5 \
        output=soi_bring_profile.csv radial=soi_bring_radial

</div>

## <span id="saturn-ring-imaging-pipeline-—-chain-a-(full-context)">Saturn ring imaging pipeline — Chain A (full context)</span>

**p.rings.stats** is the final analysis step in Chain A (SOI B-ring, radlong + RingCylindrical pipeline). It consumes the output of **p.rings.project**. Full ready-to-run script: `$HOME/RSDATA/cassini_soi_b_ring.sh`.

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

    # ── Step 5: RingCylindrical projection (p.rings.project) ─────────────────────
    p.rings.project \
        input=N1467344155_rings output=N1467344155_ringcyl \
        center_radius=86400 center_lon=66.39
    r.colors map=N1467344155_ringcyl color=grey

    # ── Step 6: Radial statistics  ← this module ──────────────────────────────────
    p.rings.stats input=N1467344155_ringcyl \
        rmin=86250 rmax=86550 bin_width=5 \
        output=soi_bring_profile.csv radial=soi_bring_radial

</div>

The CSV output columns are: `r_km`, `mean`, `median`, `std`, `min`, `max` (plus `lon_deg` when longitude binning is enabled). The optional radial raster `soi_bring_radial` is in the same DN units as the input map and can be displayed or analysed with standard GRASS raster tools.

## <span id="notes">NOTES</span>

The input raster must be in ring-plane coordinates produced by *p.rings.project* (Chain A, radlong path). The `polar` output of *p.in.rings* (Chain B) is in km×km Cartesian space; to compute radial profiles from it, convert to ring_radius first with `p.rings.project -i`.

## <span id="references">REFERENCES</span>

- Hedman, M.M. & Nicholson, P.D. (2013). Kronoseismology: Using density waves in Saturn's C ring to probe the planet's interior. *Astronomical Journal* 146(1):12. doi:[10.1088/0004-6256/146/1/12](https://doi.org/10.1088/0004-6256/146/1/12)

## <span id="see-also">SEE ALSO</span>

- [p.spice.find](p.spice.find.html) — download NAIF SPICE kernels
- [p.in.archive](p.in.archive.html) — fetch raw PDS3 images from OPUS
- [p.in.rings](p.in.rings.html) — project raw camera image to ring-plane space
- [p.rings.project](p.rings.project.html) — RingCylindrical projection (prerequisite)

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.rings.stats source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.rings.stats) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.rings.stats))

Latest change: Monday Jun 22 22:33:11 2026 in commit: fe792fd1d342412fd3f5d6da307273b12ab192b2

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
