<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.in.spice*** - Download and manage NAIF SPICE kernels and build a meta-kernel for the planetary suite.

## KEYWORDS

[Planetary](Planetary.html), [SPICE & Ephemeris](topic_SPICE_&_Ephemeris.html), [import](keywords.html#import), [kernels](keywords.html#kernels)

## SYNOPSIS

<div id="name">

**p.in.spice**  

</div>

**p.in.spice --help**  

<div id="synopsis">

**p.in.spice** \[-**ldmf**\] \[**bundle**=*string*\] \[**dest**=*name*\] \[**timeout**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List available kernel bundles and exit

**-d**  
Download missing kernels for the bundle from NAIF

**-m**  
(Re)build the meta-kernel only, from kernels already present

**-f**  
Force re-download even if a kernel file already exists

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

**bundle**=*string*  
Kernel bundle to install / build a meta-kernel for

moon-me = lunar mean-Earth frame (matches LOLA DEMs); moon-iau = IAU_MOON (text PCK only); mars / generic for other bodies.

Options: *moon-me, moon-iau, mars, generic*

**dest**=*name*  
Override cache directory (default: spice/ inside the active GRASS mapset)

Name of input directory

**timeout**=*integer*  
Per-file download timeout (seconds)

Default: *600*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#kernel-cache-location-and-structure" class="toc">KERNEL CACHE LOCATION AND STRUCTURE</a>
- <a href="#scope:-generic-bodies-vs-spacecraft-missions" class="toc">SCOPE: GENERIC BODIES VS SPACECRAFT MISSIONS</a>
- <a href="#bundles" class="toc">BUNDLES</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
  - <a href="#list-bundles" class="toc">List bundles</a>
  - <a href="#download-the-lunar-mean-earth-bundle-and-build-its-meta-kernel" class="toc">Download the lunar mean-Earth bundle and build its meta-kernel</a>
  - <a href="#rebuild-a-meta-kernel-from-manually-downloaded-kernels" class="toc">Rebuild a meta-kernel from manually-downloaded kernels</a>
  - <a href="#activate-the-meta-kernel-for-the-current-mapset" class="toc">Activate the meta-kernel for the current mapset</a>
  - <a href="#saturn-ring-chain-processing-example" class="toc">Saturn ring chain processing example</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.in.spice** downloads and manages the NAIF SPICE kernels needed for *real-ephemeris* computations (sub-solar and sub-Earth points) used by *p.illumination.sunfraction*, *p.visibility.earth* and *p.spice.subpoint*. It fetches a named **bundle** of kernels from the NAIF generic-kernels server and writes a **meta-kernel** (`.tm`) that the other modules load through the adopted CSPICE shared library.

Kernels can also be placed in the cache manually; in that case run the module with **-m** to (re)build the meta-kernel from the files already present.

## <span id="kernel-cache-location-and-structure">KERNEL CACHE LOCATION AND STRUCTURE</span>

Kernels and meta-kernels are stored under the **GRASS user configuration directory** — the directory that contains your `GISRC` file, typically `~/.grass8/` (or `~/.grass8.6/` depending on your GRASS version) — in a `p_spice/` subdirectory:

<div class="code">

    <grass-config-dir>/p_spice/
    ├── kernels/                         # raw kernel files (shared by all bundles)
    │   ├── naif0012.tls                 # leapseconds (time system)
    │   ├── pck00011.tpc                 # planetary constants / orientation (text)
    │   ├── de440s.bsp                   # Sun/planet/Moon ephemeris (positions)
    │   ├── moon_080317.tf               # lunar frame kernel (defines MOON_ME)
    │   └── moon_pa_de421_1900-2050.bpc  # lunar binary orientation (PA, DE421)
    └── meta/                            # generated meta-kernels (one per bundle)
        ├── moon-me.tm
        └── moon-iau.tm

</div>

Override the root with `dest=` or the `$P_SPICE_CACHE` environment variable. The cache is shared across all GRASS Locations/mapsets; the *active* meta-kernel for a given mapset is selected with *p.spice.config*.

## <span id="scope:-generic-bodies-vs-spacecraft-missions">SCOPE: GENERIC BODIES VS SPACECRAFT MISSIONS</span>

**p.in.spice** provides kernels for *generic planetary bodies* (Moon, Mars, any IAU-orientation body) and sub-solar/sub-Earth geometry. It uses the NAIF generic-kernels server and does not know about specific spacecraft missions or time-dependent pointing data.

For **spacecraft-specific missions** — such as Cassini ring images, MRO surface swaths, or LRO camera footprints — use **p.spice.find** instead. `p.spice.find` parses the NAIF mission-kernel directories, selects the correct CK (pointing) and SPK (ephemeris) files for a given UTC time, and downloads them automatically.

| Need                                              | Module                        |
|---------------------------------------------------|-------------------------------|
| Sub-solar / sub-Earth point (Moon, Mars, generic) | `p.in.spice`                  |
| Raw-camera → ring-plane projection (Cassini ISS)  | `p.spice.find` + `p.in.rings` |
| Raw-camera → surface projection (any spacecraft)  | `p.spice.find` + `p.cam2map`  |

## <span id="bundles">BUNDLES</span>

| Bundle     | Frame        | Notes                                                                                                              |
|------------|--------------|--------------------------------------------------------------------------------------------------------------------|
| `moon-me`  | `MOON_ME`    | Lunar mean-Earth/polar-axis frame (DE421). **Matches LOLA/LRO DEM cartographic frame — recommended for the Moon.** |
| `moon-iau` | `IAU_MOON`   | Lower-precision IAU orientation from the text PCK only (no binary kernels).                                        |
| `mars`     | `IAU_MARS`   | Mars body-fixed frame from the text PCK.                                                                           |
| `generic`  | `IAU_<BODY>` | Ephemeris + planetary constants for any body with `IAU_<BODY>` orientation.                                        |

List bundles and their kernel files with **-l**.

## <span id="parameters">PARAMETERS</span>

| Parameter | Type      | Default                  | Description                                             |
|-----------|-----------|--------------------------|---------------------------------------------------------|
| bundle    | string    | —                        | Kernel bundle: `moon-me`, `moon-iau`, `mars`, `generic` |
| dest      | directory | `<grass-config>/p_spice` | Override cache root                                     |
| timeout   | integer   | 600                      | Per-file download timeout (seconds)                     |

## <span id="flags">FLAGS</span>

| Flag | Description                                                  |
|------|--------------------------------------------------------------|
| -l   | List available bundles and exit                              |
| -d   | Download missing kernels for the bundle from NAIF            |
| -m   | (Re)build the meta-kernel only, from kernels already present |
| -f   | Force re-download even if a kernel file already exists       |

## <span id="notes">NOTES</span>

- The kernels are public NASA/NAIF data but are **not** redistributed inside the package — they are fetched on first use (or placed manually), keeping the install small. Total size of the `moon-me` bundle is ~33 MB (most of it `de440s.bsp`).
- Download requires network access to `naif.jpl.nasa.gov`. For offline or air-gapped systems, copy the listed files into the `kernels/` directory and run with **-m**.
- The `moon-me` bundle reproduces the *"DE421 mean Earth/polar axis frame"* in which the LOLA polar DEMs are defined, so SPICE sub-point longitudes come out in the same east-positive selenographic convention as the DEM.

## <span id="examples">EXAMPLES</span>

### <span id="list-bundles">List bundles</span>

<div class="code">

    p.in.spice -l

</div>

### <span id="download-the-lunar-mean-earth-bundle-and-build-its-meta-kernel">Download the lunar mean-Earth bundle and build its meta-kernel</span>

<div class="code">

    p.in.spice bundle=moon-me -d

</div>

### <span id="rebuild-a-meta-kernel-from-manually-downloaded-kernels">Rebuild a meta-kernel from manually-downloaded kernels</span>

<div class="code">

    p.in.spice bundle=moon-me -m

</div>

### <span id="activate-the-meta-kernel-for-the-current-mapset">Activate the meta-kernel for the current mapset</span>

<div class="code">

    p.spice.config meta=$HOME/.grass8/p_spice/meta/moon-me.tm -a

</div>

### <span id="saturn-ring-chain-processing-example">Saturn ring chain processing example</span>

For spacecraft-camera to ring-plane projection `p.in.spice` is **not** used. The chain uses `p.spice.find` (spacecraft-specific kernels), `p.in.rings` (ring-plane projection) and `p.rings.project` (RingCylindrical projection). A ready-to-run script is at `$HOME/RSDATA/cassini_soi_b_ring.sh`.

<div class="code">

    # 0. Create XY GRASS location (before starting GRASS)
    grass -c XY ~/grassdata/saturn_rings

    # 1. Download mission-specific SPICE kernels (use p.spice.find, NOT p.in.spice)
    p.spice.find spacecraft=CASSINI time="2004-07-01T03:11:40" \
        dest=$HOME/RSDATA/Saturn/kernels

    # 2. Import raw PDS3 image
    r.in.gdal -o input=$HOME/RSDATA/Saturn/N1467344155_2.IMG \
                  output=N1467344155_raw

    # 3. Set ring-plane region (north/south = ring_radius [km], east/west = ring_lon [deg])
    g.region n=86550 s=86250 e=66.55 w=66.25 nsres=0.25 ewres=0.0003

    # 4. Project to ring_radius / ring_lon space
    p.in.rings \
        input=N1467344155_raw output=N1467344155_rings \
        time="2004-07-01T03:11:40.288" instrument=-82360 \
        spacecraft=CASSINI body=SATURN frame=IAU_SATURN \
        kernels="$HOME/RSDATA/Saturn/kernels/lsk/naif0012.tls,\
    $HOME/RSDATA/Saturn/kernels/sclk/cas00172.tsc,\
    $HOME/RSDATA/Saturn/kernels/ik/cas_iss_v10.ti,\
    $HOME/RSDATA/Saturn/kernels/fk/cas_v40.tf,\
    $HOME/RSDATA/Saturn/kernels/pck/cpck_rock_21Jan2011_merged.tpc,\
    $HOME/RSDATA/Saturn/kernels/pck/pck00010.tpc,\
    $HOME/RSDATA/Saturn/kernels/spk/040701AP_SCPSE_04173_04236.bsp,\
    $HOME/RSDATA/Saturn/kernels/ck/04183_04185ra.bc"

    # 5. Apply RingCylindrical projection
    p.rings.project input=N1467344155_rings output=N1467344155_ringcyl \
        center_radius=86400 center_lon=66.39
    r.colors map=N1467344155_ringcyl color=grey

</div>

See [p.spice.find](p.spice.find.html) and [p.in.rings](p.in.rings.html) for details.

## <span id="see-also">SEE ALSO</span>

*[p.spice.config](p.spice.config.html), [p.spice.subpoint](p.spice.subpoint.html), [p.illumination.sunfraction](p.illumination.sunfraction.html), [p.visibility.earth](p.visibility.earth.html), [p.spice.find](p.spice.find.html), [p.in.rings](p.in.rings.html), [p.rings.project](p.rings.project.html)*

## <span id="references">REFERENCES</span>

- Acton, C.H. (1996) Ancillary data services of NASA's Navigation and Ancillary Information Facility. *Planetary and Space Science* 44, 65–70.
- NAIF generic kernels: <https://naif.jpl.nasa.gov/pub/naif/generic_kernels/>

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.in.spice source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.in.spice) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.in.spice))

Latest change: Saturday Jun 13 15:30:58 2026 in commit: 23de396c0f3b0d95931a862dff35a9eaeae3f6c8

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
