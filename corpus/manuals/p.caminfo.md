<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.caminfo*** - Report real SPICE camera geometry for a planetary image.  
For a raw camera image with kernels attached via p.spiceinit, computes and prints: centre/corner lat/lon, illumination (incidence/emission/phase) at centre, sub-solar and sub-spacecraft points, solar distance, pixel ground resolution, and north azimuth -- all from real per-pixel camera rays via the loaded SPICE kernels, the same camera model p.phocube -c and p.cam2map -c use.

## KEYWORDS

[Planetary](Planetary.html), [Camera & Geometry](topic_Camera_&_Geometry.html), [camera](keywords.html#camera), [SPICE](keywords.html#SPICE), [geometry](keywords.html#geometry)

## SYNOPSIS

<div id="name">

**p.caminfo**  

</div>

**p.caminfo --help**  

<div id="synopsis">

**p.caminfo** \[-**j**\] **input**=*name* \[**output**=*string*\] **instrument**=*string* \[**filter1**=*string*\] \[**filter2**=*string*\] \[**mirror_dn**=*name*\] \[**sampling_mode**=*string*\] \[**x_offset**=*integer*\] \[**z_offset**=*integer*\] \[**swath_width**=*integer*\] \[**swath_length**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-j**  
Print output in JSON format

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

**output**=*string*  
Output JSON file path (optional)

**instrument**=*string* **\[required\]**  
Instrument camera model to use

Options: *CRISM_VNIR, CRISM_IR, ISS_NAC, ISS_WAC, OMEGA_SWIR_C, OMEGA_SWIR_L, OMEGA_VNIR, VIMS_IR, VIMS_VIS*

**filter1**=*string*  
ISS_NAC/ISS_WAC: first filter wheel position (else from the raster's planetary.json, else DEFAULT_FOCAL_LENGTH)

**filter2**=*string*  
ISS_NAC/ISS_WAC: second filter wheel position

**mirror_dn**=*name*  
OMEGA_SWIR_C/SWIR_L/VNIR: mirror position (DN) raster

Per-sample scanning mirror position raster (band-suffix sideplane imported via p.in.pds3 suffix_band=1); required when instrument=OMEGA\_\*.

**sampling_mode**=*string*  
VIMS_IR/VIMS_VIS: real label SAMPLING_MODE_ID (else read from planetary.json via p.in.archive's vims=)

Options: *NORMAL, HI-RES*

**x_offset**=*integer*  
VIMS_IR/VIMS_VIS: real label X_OFFSET

**z_offset**=*integer*  
VIMS_IR/VIMS_VIS: real label Z_OFFSET

**swath_width**=*integer*  
VIMS_IR/VIMS_VIS: real label SWATH_WIDTH

**swath_length**=*integer*  
VIMS_IR/VIMS_VIS: real label SWATH_LENGTH

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.caminfo* reports real SPICE-derived camera geometry for a raw, *p.spiceinit*'d planetary camera image. It evaluates the same per-instrument camera model `p.phocube -c`/`p.cam2map -c` use at the image's centre pixel and its four corners, plus body-wide quantities that don't need a camera ray at all (sub-solar point, sub-spacecraft point, solar distance).

Supported instruments: `CRISM_VNIR`, `CRISM_IR` (MRO/CRISM, 1-D pushbroom pinhole); `ISS_NAC`, `ISS_WAC` (Cassini ISS, 2-D framing pinhole with K1 radial distortion and per-filter-pair focal length); `OMEGA_SWIR_C`, `OMEGA_SWIR_L`, `OMEGA_VNIR` (MEX OMEGA, whiskbroom scanning mirror — requires `mirror_dn=` raster); `VIMS_IR`, `VIMS_VIS` (Cassini VIMS, 2-axis angular scan — requires `sampling_mode=` and swath metadata).

For OMEGA, `mirror_dn=` must be a raster imported from the QUBE's band-suffix sideplane via `p.in.pds3 suffix_band=1`. For VIMS, `sampling_mode=`, `x_offset=`, `z_offset=`, `swath_width=`, and `swath_length=` can be omitted when the raster was imported via `p.in.archive vims=` (which writes them to the raster's `planetary.json` metadata).

Reported quantities:

- Centre and four corner pixels: real camera-ray surface intercept (planetocentric latitude/longitude), via `sincpt`
- Illumination at centre: solar incidence, emission, phase angles (`ilumin`)
- Sub-solar point: latitude/longitude of the point on the target nearest the Sun (`subslr`)
- Sub-spacecraft point: latitude/longitude of the point on the target nearest the observer (`subpnt`)
- Solar distance: distance from the Sun to the target body, in AU
- Pixel resolution: ground-sample distance at the centre pixel (instantaneous-FOV x range), in m/pixel
- North azimuth: clockwise angle from image "up" to true north at the centre pixel (approximates the local surface normal as the centre-to-spoint direction -- exact for a sphere, a small approximation for a flattened ellipsoid)

A pixel with no camera-ray surface intercept (e.g. a corner pointed off the target's disk) is reported as a miss, not a fabricated value.

## <span id="examples">EXAMPLES</span>

Report geometry for a real Cassini ISS NAC frame of Saturn:

<div class="code">

    p.spiceinit map=iss_nac target=SATURN observer=CASSINI time=2004-169T16:24:48.262 \
        lsk=naif0012.tls sclk=cas00172.tsc ik=cas_iss_v10.ti,IssNAAddendum005.ti \
        fk=cas_v43.tf pck=cpck_rock_21Jan2011_merged.tpc,pck00010.tpc \
        spk=040615AP_SCPSE_04167_04186.bsp ck=04168_04171ra.bc

    p.caminfo input=iss_nac instrument=ISS_NAC filter1=P0 filter2=CB2

</div>

Report geometry for a raw CRISM VNIR cube (MRO, Mars) and save as JSON:

<div class="code">

    p.spiceinit map=crism_frt.1 target=MARS observer=MRO \
        time=2007-01-05T01:26:56.855 line_rate=0.266667 \
        lsk=naif0012.tls sclk=MRO_SCLKSCET.00119.tsc fk=mro_v17.tf \
        ik=mro_crism_v10.ti,crismAddendum001.ti pck=pck00010.tpc \
        spk=mro_psp2.bsp,mar063.bsp ck=mro_sc_psp_070102_070108.bc

    p.caminfo -j input=crism_frt.1 instrument=CRISM_VNIR > crism_mawrth_geom.json

</div>

Report geometry for a raw MEX OMEGA SWIR-C cube (Mars, requires scanning mirror sideplane from the QUBE band-suffix):

<div class="code">

    p.in.archive omega=orb0100_0 output=omega
    p.in.pds3 input=~/RSDATA/Mars/ORB0100_0.QUB output=omega_mirror_dn suffix_band=1
    p.spiceinit map=omega.1 target=MARS observer=-41 \
        time=2004-02-10T18:08:35 line_rate=0.401 \
        lsk=naif0012.tls sclk=MEX_260522_STEP.TSC \
        ik=MEX_OMEGA_V03.TI fk=MEX_V16.TF \
        pck=MARS_IAU2000_V0.TPC,pck00010.tpc \
        spk=MEX_ROB_040101_041231_003.BSP,de432s.bsp,mar099.bsp \
        ck=ATNM_MEASURED_040101_050101_V03.BC

    p.caminfo input=omega.1 instrument=OMEGA_SWIR_C mirror_dn=omega_mirror_dn

</div>

Report geometry for a Cassini VIMS IR cube (Titan flyby):

<div class="code">

    p.in.archive vims=titan_v1799424623 vims_channel=ir output=vims_titan_ir
    p.spiceinit map=vims_titan_ir.1 target=TITAN observer=CASSINI \
        time=2015-008T15:09:40.135 \
        lsk=naif0012.tls sclk=cas00172.tsc \
        ik=cas_vims_v06.ti,vimsAddendum04.ti fk=cas_v43.tf \
        pck=cpck_rock_21Jan2011_merged.tpc,pck00010.tpc \
        spk=150108AP_SCPSE_14365_15016.bsp ck=15008_15013ra.bc

    # sampling_mode/x_offset/z_offset/swath_width/swath_length are read
    # automatically from vims_titan_ir.1's planetary.json (set by p.in.archive):
    p.caminfo input=vims_titan_ir.1 instrument=VIMS_IR

</div>

## <span id="notes">NOTES</span>

This module works on the raw, un-georeferenced camera image (real sample/line indices), the same convention `p.phocube -c`/`p.cam2map -c` use -- not a map-projected product. The `input=` option name matches `p.phocube`/`p.cam2map`'s own convention.

## <span id="references">REFERENCES</span>

- Acton, C.H. (1996). Ancillary data services of NASA's NAIF. *Planetary and Space Science* 44(1):65-70. doi:[10.1016/0032-0633(95)00107-7](https://doi.org/10.1016/0032-0633(95)00107-7)

## <span id="see-also">SEE ALSO</span>

*[p.spiceinit](p.spiceinit.html), [p.phocube](p.phocube.html), [p.cam2map](p.cam2map.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.caminfo source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.caminfo) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.caminfo))

Latest change: Friday Jun 26 05:50:35 2026 in commit: 4a93881aa077bd4d601a04d7663b579f6fad2e4c

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
