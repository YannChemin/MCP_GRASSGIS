<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.L1a.sensormodel*** - Writes the view angle of every sample of an L0 HySpex cube (sensor model).

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [geometry](keywords.html#geometry), [HySpex](keywords.html#HySpex), [L1a](keywords.html#L1a)

## SYNOPSIS

<div id="name">

**i.hypro.L1a.sensormodel**  

</div>

**i.hypro.L1a.sensormodel --help**  

<div id="synopsis">

**i.hypro.L1a.sensormodel** **input**=*name* \[**settings**=*name*\] \[**model**=*name*\] \[**grid**=*string*\] **output**=*name* \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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
L0 cube (from i.hypro.L0.import)

**settings**=*name*  
HySpex settings file (.set) used in flight: angles of every detector sample

**model**=*name*  
PARGE sensor model (pixel, across-track and along-track angles in radians)

**grid**=*string*  
Angle grid taken from the settings file

Options: *raw, resampled*

Default: *raw*

**raw**: One angle per detector sample (sensormodel), for a raw cube

**resampled**: Resampled grid (resampled_central_pixels), for a cube resampled onto it

**output**=*name* **\[required\]**  
Sensor model for the cube (PARGE format: pixel, across-track and along-track angles in radians)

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

*i.hypro.L1a.sensormodel* writes the sensor model of an L0 HySpex cube: the view angle of every sample (detector column), across and along track, in radians. The output is a text file in the PARGE format read by *i.hypro.L1a.igm* (and by HyPro):

<div class="code">

    pixel vinkelx vinkely
    0 -0.17146310457743910161 0.00000000000000000000
    ...

</div>

The angles come either from the HySpex settings file (**settings**) or from a PARGE sensor model (**model**).

With **settings**, **grid** chooses the angle grid:

- **grid=raw** (default): the `sensormodel` section, one angle per detector sample (1392 for the Mjolnir V-1240, 640 for the S-620). This is the grid of a raw cube from *i.hypro.L0.import*.
- **grid=resampled**: the `resampled_central_pixels` section (1240 or 620 angles), for a cube resampled onto it. The settings file stores it mirrored with respect to the `sensormodel` section and the PARGE convention (reversed and negated); it is converted.

## <span id="notes">NOTES</span>

The model must fit the cube, and is never rescaled to fit:

- It must have one angle per sample of the cube. The 1240 (620) sample resampled grid spans the full field of view of the 1392 (640) detector samples at a coarser pitch; pairing it with a raw cube misplaces the samples by up to 37 mrad (10 mrad) at the swath edge.
- The settings file must be of the camera of the cube (serial number) and be the one named in the image header, i.e. the one used in flight (e.g. the S-620 high-gain file, not the low-gain one).
- A PARGE model named with another serial number (`..._SN5109_...` for an SN5106 cube) is refused.

## <span id="examples">EXAMPLES</span>

<div class="code">

    i.hypro.L1a.sensormodel input=hourtin_d2f4_02_vnir_L0 \
        settings=Mjolnir_V1240_SN5106_Plane_2025-06-02T104907.set \
        output=hourtin_vnir_sensormodel.txt

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L0.import](i.hypro.L0.import.html), [i.hypro.L1a.igm](i.hypro.L1a.igm.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.L1a.sensormodel source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.L1a.sensormodel) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.L1a.sensormodel))

Latest change: Monday Sep 28 21:56:33 2026 in commit: cdda51b3353c3f9b6008dc39dfd556834874ed9c

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
