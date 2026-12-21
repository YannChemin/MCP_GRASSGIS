<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.spiceinit*** - Attach SPICE kernel assignments to a GRASS raster map.  
Validates and stores paths to NAIF SPICE kernels (LSK, SCLK, CK, SPK, IK, FK, PCK, DSK), target body, observer, observation time, and line rate in the raster map's history metadata. p.phocube's SPICE mode (-s) reads these back automatically so kernels need not be specified repeatedly. Multiple paths per kernel type are separated by commas.

## KEYWORDS

[Planetary](Planetary.html), [Camera & Geometry](topic_Camera_&_Geometry.html), [SPICE](keywords.html#SPICE), [camera](keywords.html#camera), [geometry](keywords.html#geometry)

## SYNOPSIS

<div id="name">

**p.spiceinit**  

</div>

**p.spiceinit --help**  

<div id="synopsis">

**p.spiceinit** \[-**t**\] **map**=*name* \[**target**=*string*\] \[**observer**=*string*\] \[**time**=*string*\] \[**line_rate**=*float*\] \[**lsk**=*string*\[,*string*,...\]\] \[**sclk**=*string*\[,*string*,...\]\] \[**ck**=*string*\[,*string*,...\]\] \[**spk**=*string*\[,*string*,...\]\] \[**ik**=*string*\[,*string*,...\]\] \[**fk**=*string*\[,*string*,...\]\] \[**pck**=*string*\[,*string*,...\]\] \[**dsk**=*string*\[,*string*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-t**  
Test-load all kernels with CSPICE and report errors (recommended)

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
Raster map to attach SPICE kernels to

**target**=*string*  
Target body name (e.g. MARS, MOON) — stored for downstream modules

**observer**=*string*  
Observer/spacecraft name as known to the loaded kernels (e.g. MRO) — stored for downstream modules such as p.phocube's SPICE mode (-s)

**time**=*string*  
Observation UTC time (single mid-scene epoch, ISO 8601), e.g. 2007-01-05T01:26:56 — stored for downstream modules such as p.phocube's SPICE mode (-s)

**line_rate**=*float*  
Real scan rate, seconds per output row (optional). When given, p.phocube's SPICE mode (-s) computes each row's own ephemeris time as time= +/- (row-center_row)\*line_rate instead of using a single mid-scene epoch for the whole image. Omit for a single-epoch scene (default).

**lsk**=*string\[,*string*,...\]*  
Leapsecond kernel(s) (.tls)

**sclk**=*string\[,*string*,...\]*  
Spacecraft clock kernel(s) (.tsc)

**ck**=*string\[,*string*,...\]*  
C-kernel(s) — spacecraft pointing (.bc)

**spk**=*string\[,*string*,...\]*  
SPK kernel(s) — spacecraft/body ephemeris (.bsp)

**ik**=*string\[,*string*,...\]*  
Instrument kernel(s) (.ti)

**fk**=*string\[,*string*,...\]*  
Frame kernel(s) (.tf)

**pck**=*string\[,*string*,...\]*  
PCK kernel(s) — body constants (.tpc, .bpc)

**dsk**=*string\[,*string*,...\]*  
Digital shape kernel(s) (.bds) — real (non-ellipsoid) shape model; p.phocube's SPICE mode (-s) uses it for real surface intercepts instead of the ellipsoid approximation when present

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.spiceinit* attaches SPICE (Spacecraft Planet Instrument C-matrix Events) kernel paths, target body, observer/spacecraft name, and observation time to a GRASS raster map by appending them to the raster's history metadata (one `SPICE_<KEY>=<value>` line per item). Once attached, this is read back automatically by *p.phocube*'s SPICE mode (`-s`) so kernels and geometry parameters need not be specified repeatedly.

SPICE kernels are binary or text files maintained by NASA's Navigation and Ancillary Information Facility (NAIF). The kernel types are:

| Type | Content                                                 |
|------|---------------------------------------------------------|
| LSK  | Leap second kernel                                      |
| SCLK | Spacecraft clock kernel                                 |
| CK   | Camera orientation (C-matrix) kernel                    |
| SPK  | Spacecraft and target ephemeris                         |
| IK   | Instrument kernel                                       |
| FK   | Frames kernel                                           |
| PCK  | Planetary constants kernel                              |
| DSK  | Digital shape kernel — real (non-ellipsoid) shape model |

In addition to kernel paths, `target=` stores the target body name, `observer=` stores the observer/spacecraft name as known to the loaded kernels (e.g. `MRO`), and `time=` stores a single mid-scene UTC observation epoch (ISO 8601, e.g. `2007-01-05T01:26:56`) — all three are required for *p.phocube -s* to work. `line_rate=` (seconds per output row) is optional: when given, *p.phocube -s* computes each row's own ephemeris time relative to `time=` instead of reusing one constant epoch for the whole scene — useful for scenes long enough that real spacecraft motion during acquisition changes the geometry row-to-row. `dsk=` is also optional: when a DSK kernel is attached, *p.phocube -s* uses the real (non-ellipsoid) shape it describes instead of the ellipsoid approximation. The module validates that each kernel file is readable before attaching it; pass `-t` to additionally test-load every kernel with CSPICE itself.

## <span id="notes">NOTES</span>

*p.spiceinit* uses the `p_spice` library which wraps NAIF CSPICE N0067. CSPICE is not thread-safe; calls are serialised even when OpenMP is active elsewhere in the suite.

Each kernel-type/target/observer/time entry is appended as its own history line (`Rast_append_history`); registering kernels in multiple separate `p.spiceinit` invocations on the same map accumulates entries rather than overwriting them.

## <span id="examples">EXAMPLES</span>

Attach kernels and observation metadata to a HiRISE RDR/COG product (already georeferenced — `-s` flat-field mode works directly):

<div class="code">

    p.spiceinit map=hirise_red target=MARS observer=MRO \
        time=2007-01-05T01:26:56 \
        lsk=naif0012.tls pck=pck00010.tpc \
        sclk=MRO_SCLKSCET.00094.65536.tsc \
        ik=mro_hirise_v12.ti fk=mro_v17.tf \
        spk=mro_psp2.bsp,mar063.bsp \
        ck=mro_sc_psp_070102_070108.bc
    p.phocube -s -iep input=hirise_red output=hirise_geom
    # → hirise_geom_incidence, hirise_geom_emission, hirise_geom_phase

</div>

Attach kernels with per-scan-line timing (pushbroom sensor — each row acquired at a slightly different time) and a DSK shape model (Phobos, an irregular small body where the ellipsoid is a poor approximation):

<div class="code">

    p.spiceinit map=phobos_img target=PHOBOS observer=MRO \
        time=2008-03-23T12:45:00 line_rate=0.001 \
        lsk=naif0012.tls pck=pck00010.tpc \
        spk=mar097.bsp ck=mro_sc.bc \
        dsk=phobos_3_3.bds
    p.phocube -s -iepr input=phobos_img output=phobos_geom
    # local_radius and incidence/emission/phase now come from the real
    # Phobos shape, not a smooth ellipsoid (~1.8 km surface deviation).

</div>

Attach kernels for a raw MEX OMEGA SWIR-C cube (whiskbroom, camera mode):

<div class="code">

    # omega= downloads the .QUB to ~/RSDATA/Mars/; mirror_dn imported separately
    p.in.archive omega=orb0100_0 output=omega
    p.in.pds3 input=~/RSDATA/Mars/ORB0100_0.QUB output=omega_mirror_dn suffix_band=1
    g.region raster=omega.1
    p.spiceinit map=omega.1 target=MARS observer=-41 \
        time=2004-02-10T18:08:35 line_rate=0.401 \
        lsk=naif0012.tls sclk=MEX_260522_STEP.TSC \
        ik=MEX_OMEGA_V03.TI fk=MEX_V16.TF \
        pck=MARS_IAU2000_V0.TPC,pck00010.tpc \
        spk=MEX_ROB_040101_041231_003.BSP,de432s.bsp,mar099.bsp \
        ck=ATNM_MEASURED_040101_050101_V03.BC
    p.phocube -c -tn instrument=OMEGA_SWIR_C input=omega.1 \
        output=omega_geom mirror_dn=omega_mirror_dn

</div>

Attach kernels for a raw Cassini VIMS cube (2-axis scan, camera mode):

<div class="code">

    p.in.archive vims=titan_v1799424623 vims_channel=ir output=vims_titan_ir
    # p.in.archive already writes sampling_mode_ir, x_offset, z_offset,
    # swath_width, swath_length into vims_titan_ir.1's planetary.json.
    g.region raster=vims_titan_ir.1
    p.spiceinit map=vims_titan_ir.1 target=TITAN observer=CASSINI \
        time=2015-008T15:09:40.135 \
        lsk=naif0012.tls sclk=cas00172.tsc \
        ik=cas_vims_v06.ti,vimsAddendum04.ti fk=cas_v43.tf \
        pck=cpck_rock_21Jan2011_merged.tpc,pck00010.tpc \
        spk=150108AP_SCPSE_14365_15016.bsp ck=15008_15013ra.bc
    p.phocube -c -tn instrument=VIMS_IR input=vims_titan_ir.1 output=vims_ir_geom

</div>

Attach kernels for a raw Cassini ISS NAC frame of Saturn (2-D framing camera, camera mode; IAK contains per-filter focal length):

<div class="code">

    p.spice.find spacecraft=CASSINI instrument=ISS_NAC \
        time=2004-169T16:24:48 kernels=lsk,sclk,ik,fk,pck,spk,ck,iak \
        dest=~/RSDATA/Saturn/kernels
    p.in.archive opus_id=co-iss-n1466182140 output=iss_nac
    g.region raster=iss_nac
    p.spiceinit map=iss_nac target=SATURN observer=CASSINI \
        time=2004-169T16:24:48.262 \
        lsk=~/RSDATA/Saturn/kernels/lsk/naif0012.tls \
        sclk=~/RSDATA/Saturn/kernels/sclk/cas00172.tsc \
        ik=~/RSDATA/Saturn/kernels/ik/cas_iss_v10.ti,~/RSDATA/Saturn/kernels/iak/IssNAAddendum005.ti \
        fk=~/RSDATA/Saturn/kernels/fk/cas_v43.tf \
        pck=~/RSDATA/Saturn/kernels/pck/cpck_rock_21Jan2011_merged.tpc,~/RSDATA/Saturn/kernels/pck/pck00010.tpc \
        spk=~/RSDATA/Saturn/kernels/spk/*.bsp \
        ck=~/RSDATA/Saturn/kernels/ck/*.bc
    p.phocube -c -ieptn instrument=ISS_NAC input=iss_nac output=iss_nac_geom

</div>

## <span id="references">REFERENCES</span>

- Acton, C.H. (1996). Ancillary data services of NASA's Navigation and Ancillary Information Facility. *Planetary and Space Science* 44(1):65–70. doi:[10.1016/0032-0633(95)00107-7](https://doi.org/10.1016/0032-0633(95)00107-7)

- Acton, C. et al. (2018). A look towards the future in the handling of space science mission geometry. *Planetary and Space Science* 150:9–12. doi:[10.1016/j.pss.2017.02.013](https://doi.org/10.1016/j.pss.2017.02.013)

- NAIF SPICE Toolkit (CSPICE N0067). <https://naif.jpl.nasa.gov/naif/toolkit.html>

## <span id="see-also">SEE ALSO</span>

*[p.phocube](p.phocube.html), [p.cam2map](p.cam2map.html), [p.caminfo](p.caminfo.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.spiceinit source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.spiceinit) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.spiceinit))

Latest change: Friday Jun 26 05:50:35 2026 in commit: 4a93881aa077bd4d601a04d7663b579f6fad2e4c

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
