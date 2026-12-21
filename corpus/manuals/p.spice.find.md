<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.spice.find*** - Find and download NAIF SPICE kernels for a spacecraft and time window.

## KEYWORDS

[Planetary](Planetary.html), [SPICE & Ephemeris](topic_SPICE_&_Ephemeris.html), [import](keywords.html#import), [kernels](keywords.html#kernels)

## SYNOPSIS

<div id="name">

**p.spice.find**  

</div>

**p.spice.find --help**  

<div id="synopsis">

**p.spice.find** \[-**lfm**\] **spacecraft**=*string* \[**instrument**=*string*\] **time**=*string* \[**kernels**=*string*\] \[**dest**=*string*\] \[**ck_type**=*string*\] \[**timeout**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-l**  
List matching kernel filenames, do not download

**-f**  
Force re-download even if file already exists

**-m**  
Write a SPICE meta-kernel (.tm) in dest referencing downloaded files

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

**spacecraft**=*string* **\[required\]**  
Spacecraft name as known to NAIF (e.g. CASSINI, MRO, LRO, VEX)

**instrument**=*string*  
Instrument name, for instruments needing extra kernels beyond the spacecraft default

Currently supported: CRISM (MRO) -- fetches the gimbal/articulation CK (mro_crm\_\*, separate from the regular spacecraft-body CK), the virtual SCLK (\*.65536.tsc, separate from the regular spacecraft SCLK), and (with kernels=...,iak) the crismAddendum IAK that CRISM's camera model needs. HIRISE (MRO) -- selects mro_hirise_v12.ti as ik= and forces the spacecraft-body CK (mro_sc_psp\_\*) as the primary CK; no extra CK, no IAK needed (all geometry in the standard IK). ISS_NAC, ISS_WAC (CASSINI) -- fetches the IssNAAddendum/IssWAAddendum IAK (with kernels=...,iak) that their pinhole camera models need. OMEGA_SWIR_C, OMEGA_SWIR_L (MEX) -- selects MEX_OMEGA_V03.TI as the ik= (no IAK exists; the whiskbroom camera model is built entirely from this public IK).

**time**=*string* **\[required\]**  
UTC time of interest (ISO 8601: YYYY-MM-DDTHH:MM:SS)

**kernels**=*string*  
Comma-separated kernel types to fetch

Supported: lsk,sclk,ik,fk,pck,spk,ck,iak. iak (instrument addendum kernel: BORESIGHT/PIXEL_PITCH/FOCAL_LENGTH for camera models) is NOT a real SPICE kernel type and is never on naif.jpl.nasa.gov -- it is fetched from the ISIS3 project's own public AWS data mirror instead (see -l output for the exact source URL).

Default: *lsk,sclk,ik,fk,pck,spk,ck*

**dest**=*string*  
Destination root directory (kernel type subdirectories created automatically)

Default: spice/ inside the active GRASS mapset. Modules check this cache first before downloading.

**ck_type**=*string*  
CK file preference: ra=reconstructed-actual, ca_ISS=camera-adjusted, pa=predict

Options: *ra, ca_ISS, pa, any*

Default: *ra*

**timeout**=*integer*  
Per-file download timeout (seconds)

Default: *600*

</div>

<div class="toc">

#### Table of contents

- <a href="#p.spice.find---find-and-download-naif-spice-kernels" class="toc">p.spice.find - Find and download NAIF SPICE kernels</a>
- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#usage" class="toc">USAGE</a>
  - <a href="#key-parameters" class="toc">Key parameters</a>
- <a href="#example" class="toc">EXAMPLE</a>
  - <a href="#instrument-addendum-kernels-(iak)----camera-model-parameters" class="toc">Instrument addendum kernels (IAK) -- camera-model parameters</a>
- <a href="#saturn-ring-imaging-pipelines" class="toc">Saturn ring imaging pipelines</a>
  - <a href="#chain-a-—-soi-b-ring,-radlong-+-ringcylindrical-(analysis)" class="toc">Chain A — SOI B-ring, radlong + RingCylindrical (analysis)</a>
  - <a href="#chain-b-—-outer-a-ring-polar-(display)" class="toc">Chain B — outer A ring polar (display)</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

# p.spice.find - Find and download NAIF SPICE kernels

## <span id="description">DESCRIPTION</span>

**p.spice.find** discovers and downloads the SPICE kernels needed to work with a spacecraft's imagery for a given UTC time. It parses the NAIF anonymous HTTP server's directory listings, selects the most accurate kernel covering the requested time (preferring reconstructed-actual over predict), and saves files into `$HOME/RSDATA/<Body>/kernels/<type>/`.

No pre-built index is required: the module derives time coverage directly from NAIF's naming convention (`YYDOY_YYDOY` or `YYMMDD_YYMMDD`).

Currently supported spacecraft: **CASSINI**, MRO, LRO, MESSENGER, VEX.

## <span id="usage">USAGE</span>

<div class="code">

    p.spice.find spacecraft=CASSINI time="2004-07-01T03:11:40" [-l] [-f] [-m]

</div>

### <span id="key-parameters">Key parameters</span>

| Parameter    | Description                                                                     |
|--------------|---------------------------------------------------------------------------------|
| `spacecraft` | Spacecraft name (CASSINI, MRO, LRO, …)                                          |
| `time`       | UTC time of interest, ISO 8601                                                  |
| `kernels`    | Comma-separated types: `lsk,sclk,ik,fk,pck,spk,ck,iak` (default: all but `iak`) |
| `dest`       | Root download directory (default: `$HOME/RSDATA/<Body>/kernels`)                |
| `ck_type`    | CK preference: `ra` reconstructed-actual (default), `ca_ISS`, `pa` predict      |
| `-l`         | List matching filenames without downloading                                     |
| `-f`         | Force re-download of existing files                                             |
| `-m`         | Write a meta-kernel (.tm) in `dest` referencing downloaded files                |

## <span id="example">EXAMPLE</span>

Fetch all kernels for the Cassini SOI ring image (N1467344155_2.IMG):

<div class="code">

    p.spice.find spacecraft=CASSINI time="2004-07-01T03:11:40" -m

</div>

This downloads:

| Type | File                           | Purpose                             |
|------|--------------------------------|-------------------------------------|
| LSK  | naif0012.tls                   | Leap-second kernel                  |
| SCLK | cas00172.tsc                   | Cassini spacecraft clock            |
| IK   | cas_iss_v10.ti                 | ISS instrument model                |
| FK   | cas_v40.tf                     | Cassini frame definitions           |
| PCK  | cpck_rock_21Jan2011_merged.tpc | Planetary constants                 |
| SPK  | 040701AP_SCPSE_04173_04236.bsp | Ephemeris (sc + planets + moons)    |
| CK   | 04183_04185ra.bc               | Reconstructed pointing, DOY 183–185 |

And writes `~/RSDATA/Saturn/kernels/cassini_2004183.tm`.

### <span id="instrument-addendum-kernels-(iak)----camera-model-parameters">Instrument addendum kernels (IAK) -- camera-model parameters</span>

Some instruments' camera models (e.g. `p.phocube`'s `-c` CRISM mode) need `BORESIGHT_LINE`/`BORESIGHT_SAMPLE`/`PIXEL_PITCH`/`FOCAL_LENGTH` values that are **not** real SPICE/NAIF kernels and are never on naif.jpl.nasa.gov -- they're an ISIS3-specific concept distributed separately, from ISIS3's own public AWS data mirror (`asc-isisdata`, found by reading `isis/scripts/downloadIsisData` and `isis/config/rclone.conf` in the ISIS3 source tree). `kernels=...,iak` fetches them directly, for any `instrument=` that has a known IAK:

<div class="code">

    p.spice.find spacecraft=MRO instrument=CRISM \
        time="2007-01-05T01:26:56" kernels=iak
    # → spice/iak/crismAddendum001.ti

    p.spice.find spacecraft=CASSINI instrument=ISS_NAC \
        time="2004-07-01T03:11:40" kernels=iak
    # → spice/iak/IssNAAddendum005.ti

</div>

Known `instrument=` values with an IAK: `CRISM` (MRO), `ISS_NAC`/ `ISS_WAC` (CASSINI, real BORESIGHT/FOCAL_LENGTH per filter -- a pinhole camera model), `VIMS` (CASSINI, but only `CK_FRAME_ID`/`NAIF_BODY_CODE` housekeeping fixes -- no boresight/focal-length; VIMS's real geometry is a 2-D scan-mirror mapping, not a pinhole, so no `p.phocube` camera model uses it yet). MEX/OMEGA has **no** IAK on this mirror -- its camera model would need its own from-scratch research, not a borrowed ISIS3 convention. See `TODO.md`.

## <span id="saturn-ring-imaging-pipelines">Saturn ring imaging pipelines</span>

**p.spice.find** is Step 1 in both Cassini ring imaging chains. The full pipelines are described in detail in the [p.in.rings](p.in.rings.html) manual; the summaries below show where this module fits in each chain.

### <span id="chain-a-—-soi-b-ring,-radlong-+-ringcylindrical-(analysis)">Chain A — SOI B-ring, radlong + RingCylindrical (analysis)</span>

Image `N1467344155_2.IMG`, 2004-07-01T03:11:40, inner B ring, ≈86 400 km. Full ready-to-run script: `$HOME/RSDATA/cassini_soi_b_ring.sh`.

<div class="code">

    # One-time: create an XY GRASS location for ring-plane coordinates
    grass -c XY ~/grassdata/saturn_rings

    # ── Step 1: SPICE kernels  ← this module ─────────────────────────────────────
    p.spice.find spacecraft=CASSINI time="2004-07-01T03:11:40" \
        dest=$HOME/RSDATA/Saturn/kernels

    # ── Step 2: Raw image from OPUS (p.in.archive) ────────────────────────────
    p.in.archive opus_id=co-iss-n1467344155 output=N1467344155_raw

    # ── Step 3: Set radlong output region (p.in.rings) ───────────────────────────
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

    # ── Step 6: Radial statistics (p.rings.stats) ─────────────────────────────────
    p.rings.stats input=N1467344155_ringcyl \
        rmin=86250 rmax=86550 bin_width=5 \
        output=soi_bring_profile.csv radial=soi_bring_radial

</div>

### <span id="chain-b-—-outer-a-ring-polar-(display)">Chain B — outer A ring polar (display)</span>

Image `N1467346624_2.IMG`, 2004-07-01T03:52:49, observer ring elevation +26.9°. Shows the outer A ring (Keeler Gap region) as an arc in polar ring-plane coordinates. Full ready-to-run script: `$HOME/RSDATA/cassini_rev014_polar.sh`.

<div class="code">

    # One-time: create an XY GRASS location for ring-plane coordinates
    grass -c XY ~/grassdata/saturn_rings

    KDIR="$HOME/RSDATA/Saturn/kernels"
    IMAGE_MID_TIME="2004-07-01T03:52:49"
    OPUS_ID="co-iss-n1467346624"
    RAWMAP="N1467346624_polar_raw"
    POLMAP="N1467346624_polar"

    # ── Step 1: SPICE kernels  ← this module ─────────────────────────────────────
    # Parses NAIF directory listings, selects the reconstructed-actual SPK and CK
    # covering DOY 2004-183, downloads all 8 kernel types into $KDIR/type/.
    # The output lines "selected: <file>" are parsed below to build KERNELS=.
    SPICE_OUT=$(p.spice.find spacecraft=CASSINI time="${IMAGE_MID_TIME}" \
        dest="${KDIR}" 2>&1)
    SPK_BASE=$(echo "${SPICE_OUT}" | grep -oP '(?<=selected: )\S+\.bsp' | tail -1)
    CK_BASE=$( echo "${SPICE_OUT}" | grep -oP '(?<=selected: )\S+\.bc'  | tail -1)
    LSK=$(find  "${KDIR}/lsk"  -name "*.tls"          | sort | tail -1)
    SCLK=$(find "${KDIR}/sclk" -name "cas*.tsc"       | sort | tail -1)
    IK=$(find   "${KDIR}/ik"   -name "cas_iss*.ti"    | sort | tail -1)
    FK=$(find   "${KDIR}/fk"   -name "cas_v*.tf"      | sort | tail -1)
    PCK1=$(find "${KDIR}/pck"  -name "cpck_rock*.tpc" | sort | tail -1)
    PCK2=$(find "${KDIR}/pck"  -name "pck[0-9]*.tpc"  | sort | tail -1)
    KERNELS="${LSK},${SCLK},${IK},${FK},${PCK1},${PCK2},\
    ${KDIR}/spk/${SPK_BASE},${KDIR}/ck/${CK_BASE}"

    # ── Step 2: Fetch raw image from OPUS (p.in.archive) ──────────────────────
    # product=raw: CISSCAL 4.0beta flags almost all ring pixels as sentinel values;
    # the raw PDS3 image + per-column destripe (Step 3) is the usable path.
    p.in.archive opus_id="${OPUS_ID}" output="${RAWMAP}" \
        product=raw --overwrite
    g.region raster="${RAWMAP}"

    # ── Step 3: Per-column destripe ────────────────────────────────────────────────
    # ISS NAC CCD column-to-column bias (~10–50 DN/column) projects as diagonal
    # stripes at 26.9° ring elevation.  Column baseline is estimated from
    # background pixels only (below global 70th percentile) to exclude ring signal.
    python3 - "${RAWMAP}" << 'PYEOF'
    import sys, tempfile, os
    import numpy as np
    import grass.script as gs

    name = sys.argv[1]
    reg  = gs.region()
    nr, nc = int(reg["rows"]), int(reg["cols"])
    tmp = tempfile.mktemp(suffix=".bin")
    gs.run_command("r.out.bin", input=name, output=tmp,
                   bytes=4, flags="f", null="-9999", quiet=True)
    raw = np.fromfile(tmp, dtype=np.float32).reshape(nr, nc).astype(np.float64)
    null_mask = (raw == -9999.0)
    raw[null_mask] = np.nan
    global_thresh = np.nanpercentile(raw, 70)
    background    = np.where(raw < global_thresh, raw, np.nan)
    col_bias      = np.nanmedian(background, axis=0)
    all_bright    = np.isnan(col_bias)
    if np.any(all_bright):
        col_bias[all_bright] = np.nanmedian(raw[:, all_bright], axis=0)
    raw -= col_bias[np.newaxis, :]
    raw[null_mask] = -9999.0
    raw.astype(np.float32).tofile(tmp)
    gs.run_command("r.in.bin", input=tmp, output=name, bytes=4, flags="f",
                   north=reg["n"], south=reg["s"], east=reg["e"], west=reg["w"],
                   rows=nr, cols=nc, anull="-9999", overwrite=True, quiet=True)
    os.unlink(tmp)
    PYEOF

    # ── Step 4: Set polar ring-plane output region (km × km) ─────────────────────
    # Image centre → r=136 504 km, lon=67.17° → x≈52 970 km, y≈125 808 km.
    # 455 × 435 km box at 1 km/pixel captures the outer A ring arc.
    g.region n=126024 s=125589 e=53198 w=52743 nsres=1 ewres=1

    # ── Step 5: Project to polar ring-plane coordinates (p.in.rings) ─────────────
    p.in.rings \
        input="${RAWMAP}" output="${POLMAP}" \
        time="${IMAGE_MID_TIME}" instrument=-82360 \
        spacecraft=CASSINI body=SATURN frame=IAU_SATURN \
        projection=polar filter="CL1/CL2" \
        kernels="${KERNELS}" grid=9 --overwrite

    # ── Step 6: Display ────────────────────────────────────────────────────────────
    r.colors -e map="${POLMAP}" color=grey
    d.mon start=wx0 && d.rast "${POLMAP}"

</div>

## <span id="see-also">SEE ALSO</span>

- [p.in.archive](p.in.archive.html) — fetch raw PDS3 images from OPUS
- [p.in.rings](p.in.rings.html) — project raw camera image to ring-plane space
- [p.rings.project](p.rings.project.html) — RingCylindrical projection
- [p.rings.stats](p.rings.stats.html) — radial brightness statistics
- [p.in.spice](p.in.spice.html) — download generic planetary kernels (Moon, Mars…)
- [p.spice.config](p.spice.config.html) — set per-mapset SPICE configuration
- [p.spiceinit](p.spiceinit.html) — attach kernels to a GRASS raster map

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.spice.find source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.spice.find) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.spice.find))

Latest change: Wednesday Jul 01 13:52:59 2026 in commit: 192dc87b7d2c95842275d11e6637e4f09b327c61

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
