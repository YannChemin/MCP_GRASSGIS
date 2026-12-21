<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***i.hyper.composite*** - Create RGB/CIR/SWIR and custom false color composites from a hyperspectral 3D raster map.

## KEYWORDS

[imagery](imagery.html), [hyperspectral](topic_hyperspectral.html), [composite](keywords.html#composite)

## SYNOPSIS

<div id="name">

**i.hyper.composite**  

</div>

**i.hyper.composite --help**  

<div id="synopsis">

**i.hyper.composite** **map**=*name* **output**=*string* \[**composites**=*string*\[,*string*,...\]\] \[**composites_custom**=*string*\] \[**strength**=*integer*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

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
Input hyperspectral 3D raster map

**output**=*string* **\[required\]**  
Output name prefix for composites

**composites**=*string\[,*string*,...\]*  
Which composites to generate

Options: *rgb, cir, swir_agriculture, swir_geology*

**composites_custom**=*string*  
Custom wavelengths (nm) as R,G,B (e.g., 2200,848,572)

**strength**=*integer*  
i.colors.enhance 'strength' (0-100). RGB uses -p; others no -p.

Default: *96*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
- <a href="#functionality" class="toc">FUNCTIONALITY</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#options" class="toc">OPTIONS</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#authors" class="toc">AUTHORS</a>

</div>

## <span id="description">DESCRIPTION</span>

*i.hyper.composite* creates RGB, CIR, SWIR and custom false-color composites from a hyperspectral 3D raster map (`raster_3d`). The module reads per-band wavelength metadata from `hyper.json` (as written by [i.hyper.import](i.hyper.import.html) / [i.hyper.preproc](i.hyper.preproc.html)). It then selects the nearest available bands to requested wavelengths, enhances contrast, and composes a 2D color raster.

Internally, the cube is temporarily exploded into 2D rasters (one per band) using `r3.to.rast`. For each composite, the nearest bands to target wavelengths are chosen, optional color enhancement is applied with `i.colors.enhance`, and the final composite is produced with `r.composite`. Temporary rasters and the temporary region are automatically cleaned up.

Predefined composites are provided for common use-cases; custom triplets (R,G,B in nm) are supported for sensor-agnostic workflows.

## <span id="functionality">FUNCTIONALITY</span>

Built-in composites (target wavelengths in nm):

- **rgb** — \[660, 572, 478\] (true color)
- **cir** — \[848, 660, 572\] (color-infrared)
- **swir_agriculture** — \[848, 1653, 660\] (vegetation/wetness contrast)
- **swir_geology** — \[2200, 848, 572\] (mineral/rock contrast)

**Custom composite:** specify `composites_custom=R,G,B` (wavelengths in nm), e.g. `2200,848,572` or `560,860,1640`. The module selects the nearest available band to each requested wavelength; it does not resample spectrally.

## <span id="notes">NOTES</span>

- The input 3D raster must contain per-band wavelength metadata in `hyper.json`.
- Nearest-band selection is used (no spectral resampling). If your cube’s wavelengths differ from the requested targets, the closest bands are chosen.
- `i.colors.enhance` is run with the provided `strength` (0–100). For the **rgb** composite, the `-p` flag is used to preserve natural RGB balance; other composites run without `-p`.
- A temporary 3D region is set to the cube; the original region is restored. Temporary 2D rasters are removed on exit.
- Requires at least 3 bands in the input cube.

## <span id="options">OPTIONS</span>

- `map` — input hyperspectral 3D raster map (required).
- `output` — output name prefix for generated composites (required).
- `composites=rgb,cir,swir_agriculture,swir_geology` — list of presets to create (optional, multiple allowed).
- `composites_custom=R,G,B` — custom wavelengths in nm, e.g. `2200,848,572` (optional).
- `strength` — enhancement strength for `i.colors.enhance` (0–100, default: 96).

## <span id="examples">EXAMPLES</span>

<div class="code">

    # Set the region
    g.region raster_3d=prisma

    # Example 1: True color (RGB) and CIR from PRISMA
    i.hyper.composite map=prisma output=prisma \
                      composites=rgb,cir

    # Console output:
    Generated composite raster: prisma_rgb
    Generated composite raster: prisma_cir

</div>

<div class="code">

    # Example 2: SWIR geology composite from EnMAP

    # Set the region
    g.region raster_3d=enmap

    i.hyper.composite map=enmap output=enmap \
                      composites=swir_geology strength=90

    # Console output:
    Generated composite raster: enmap_swir_geology

</div>

<div class="code">

    # Example 3: Custom Snow/Ice composite (Green–NIR–SWIR)

    # Set the region
    g.region raster_3d=tanager

    # Uses nearest bands to 560, 860, and 1640 nm
    i.hyper.composite map=tanager output=snowice \
                      composites_custom=560,860,1640 strength=92

    # Console output:
    Generated composite raster: snowice_custom

</div>

## <span id="see-also">SEE ALSO</span>

[i.hyper.import](i.hyper.import.html), [i.hyper.preproc](i.hyper.preproc.html), [i.hyper.explore](i.hyper.explore.html), [i.hyper.export](i.hyper.export.html), [r3.to.rast](https://grass.osgeo.org/grass-stable/manuals/r3.to.rast.html), [r.composite](https://grass.osgeo.org/grass-stable/manuals/r.composite.html), [i.colors.enhance](https://grass.osgeo.org/grass-stable/manuals/i.colors.enhance.html), [g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [r3.info](https://grass.osgeo.org/grass-stable/manuals/r3.info.html)

## <span id="authors">AUTHORS</span>

Alen Mangafić and Tomaž Žagar, Geodetic Institute of Slovenia

## SOURCE CODE

Available at: [i.hyper.composite source code](https://github.com/OSGeo/grass-addons/tree/imagery/i.hyper/i.hyper.composite) ([history](https://github.com/OSGeo/grass-addons/commits/imagery/i.hyper/i.hyper.composite))

Latest change: Wednesday Sep 16 14:49:52 2026 in commit: 9b0a4cb558447a91cfe9f598fe6f0f1a20013b93

------------------------------------------------------------------------

[Main index](index.html) \| [Imagery index](imagery.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
