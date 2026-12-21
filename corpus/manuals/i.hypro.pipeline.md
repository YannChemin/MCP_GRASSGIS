<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hypro.pipeline*** - Runs the i.hypro chain of a HySpex flight, from the raw images to L2b.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [workflow](keywords.html#workflow)

## SYNOPSIS

<div id="name">

**i.hypro.pipeline**  

</div>

**i.hypro.pipeline --help**  

<div id="synopsis">

**i.hypro.pipeline** \[-**snl**\] \[**config**=*name*\] \[**steps**=*string*\[,*string*,...\]\] \[**exclude**=*string*\[,*string*,...\]\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Skip the leading steps whose outputs exist (resume); every step after the first one run is run

**-n**  
Print the commands without running them

**-l**  
List the steps (key, enabled, done) and exit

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

**config**=*name*  
Configuration (JSON, as saved by the i.hypro GUI); default: the Hourtin flight

**steps**=*string\[,*string*,...\]*  
Steps to run, by key or key prefix (e.g. radiance,merge,l2b); default: the enabled steps

**exclude**=*string\[,*string*,...\]*  
Steps not to run, by key or key prefix

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hypro.pipeline* runs the i.hypro chain of one HySpex flight (a Mjolnir V-1240 and S-620 pair), from the raw `.hyspex` images to the L2b product, from a configuration file (**config**, as saved by the i.hypro GUI; without it, the Hourtin flight of the tests).

Every step is one i.hypro module run in the flight's sensor (XY) or map project through `grass <project>/<mapset> --exec`, in this order: project creation, DEM import, L0 import and navigation, boresight, sensor model, IGM, angles, VNIR/SWIR registration, GLT, radiance, pre-classification, atmospheric lookup table (built only if the file does not exist), smile table (from the settings files by default) and smile correction, merge (L1a), orthorectification (L1b), lookup table on the L1a bands, visibility, water vapour, reflectance (L2a), BRDF normalisation, and the orthorectified L2b of the reflectance and of its nadir-view version. The configuration and the steps are those of the GUI (`hypro_chain.py` in the i.hypro `etc` directory), so the two run the same commands.

**steps** runs only the steps whose key starts with one of the given words (e.g. `radiance,merge,l2b`); **exclude** leaves some out; **-l** lists the steps, whether they run, and whether their outputs exist. **-n** prints the commands without running them.

With **-s**, the leading steps whose outputs exist are skipped (resume after an interruption); once one step runs, every later step runs, since it depends on it. A cube counts as existing once its metadata is written (after the cube is closed). Without **-s**, every selected step runs (with `--overwrite` if the configuration says so).

The chain stops at the first failing step, with its command.

The steps start their own GRASS sessions in the flight's mapsets, so the calling session must not be one of them: run the module from another project, for example a temporary one, `grass --tmp-project XY --exec i.hypro.pipeline ...`.

## <span id="examples">EXAMPLES</span>

<div class="code">

    # The whole chain of a flight.
    grass --tmp-project XY --exec i.hypro.pipeline config=hourtin_d2f4_02.json

    # Resume after an interruption.
    grass --tmp-project XY --exec i.hypro.pipeline config=hourtin_d2f4_02.json -s

    # Only the atmospheric correction, and see the commands first.
    grass --tmp-project XY --exec i.hypro.pipeline config=hourtin_d2f4_02.json \
        steps=lutresample,visibility,watervapour,reflectance,brdf,l2b -n

</div>

## <span id="see-also">SEE ALSO</span>

*[i.hypro](i.hypro.html), [i.hypro.L1a.merge](i.hypro.L1a.merge.html), [i.hypro.L2a.reflectance](i.hypro.L2a.reflectance.html), [i.hypro.L2b.ortho](i.hypro.L2b.ortho.html)*

## <span id="authors">AUTHORS</span>

Yann Chemin

## SOURCE CODE

Available at: [i.hypro.pipeline source code](https://github.com/OSGeo/grass-addons/tree/dev/i.hypro/i.hypro.pipeline) ([history](https://github.com/OSGeo/grass-addons/commits/dev/i.hypro/i.hypro.pipeline))

Latest change: Tuesday Sep 29 20:35:46 2026 in commit: 7e122a6cc9a61c582ba4b13541b64952166d1635

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
