<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1a.boresight*** - Reads the boresight angles of a HySpex camera from its PARGE .gcs calibration file.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [geometry](keywords.html#geometry), [calibration](keywords.html#calibration), [L1a](keywords.html#L1a)

## SYNOPSIS

<div id="name">

**i.hypro.L1a.boresight**  

</div>

**i.hypro.L1a.boresight --help**  

<div id="synopsis">

**i.hypro.L1a.boresight** \[-**g**\] **gcs**=*name* \[**input**=*name*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-g**  
Print in shell script style (roll=, pitch=, heading=)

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

**gcs**=*name* **\[required\]**  
PARGE boresight calibration file (.gcs) of the camera

**input**=*name*  
L0 cube of the same camera, in the current mapset: checks its serial number and stores the angles in its metadata for i.hypro.L1a.igm

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.L1a.boresight* reads the boresight of a HySpex camera, the small roll, pitch and heading misalignment between the IMU and the camera's line of sight, from its PARGE calibration file (**gcs**). It prints the three angles in degrees, as `roll,pitch,heading` (or `roll=`, `pitch=`, `heading=` with **-g**), ready for the **boresight** option of *i.hypro.L1a.igm*.

With **input**, the L0 cube of the same camera, the module also:

- checks that the file is the calibration of the cube's camera: the serial number in the file name (`..._SN5106_...`) must be the cube's; a file name without one gives a warning;
- stores the angles in the cube's metadata (`extended_metadata.calibration.boresight`), where *i.hypro.L1a.igm* finds them when **boresight** is not given.

A `.gcs` file is an IDL SAVE file holding the PARGE project state. The boresight is the `BORESIGHT` tag of the `SENSOR` structure: three Euler angles in radians (`SENSOR.AUX1` must be `Euler`). The module reads the IDL SAVE records, and fails on a compressed, truncated or foreign file.

## <span id="notes">NOTES</span>

HyPro `Boresight.read_gcs_boresight` finds the angles by a byte pattern: three big-endian doubles 48 bytes before the first `Euler` string. On the delivered files (PRJ2413-DDI-0002 A1) both methods give the same values:

| Camera                | Roll  | Pitch  | Heading  |
|-----------------------|-------|--------|----------|
| Mjolnir V1240, SN5106 | 0.057 | -0.325 | -0.30775 |
| Mjolnir S620, SN7141  | 0.048 | -0.333 | -0.31475 |

The camera is checked from the file name only: the path saved inside the delivered VNIR file (`Boresight_VNIR_to_GEO_SN7141_20250703.gcs`) names the SWIR camera's serial number.

The boresight is taken as calibrated by the vendor. Estimating it from ground control points (HyPro `Boresight.boresight_calibration`) is not ported yet.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Print the VNIR boresight.
    i.hypro.L1a.boresight gcs=Boresight_VNIR_to_GEO_SN5106_20250704.gcs

    # Store it with the L0 cube, then compute the IGM with it.
    i.hypro.L1a.boresight input=hourtin_d2f4_02_vnir_L0 \
        gcs=Boresight_VNIR_to_GEO_SN5106_20250704.gcs
    i.hypro.L1a.igm input=hourtin_d2f4_02_vnir_L0 ...

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L0.import](i.hypro.L0.import.html), [i.hypro.L1a.igm](i.hypro.L1a.igm.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1a.boresight source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1a.boresight) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1a.boresight))

Latest change: Tuesday Sep 29 05:40:59 2026 in commit: eb45e4ec67022d831fa80f7e5ab6f268236518ab

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
