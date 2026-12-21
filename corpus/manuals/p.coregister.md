<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.coregister*** - Co-register two rasters by translational shift estimation.  
Estimates and corrects a sub-pixel translational offset between two rasters using FFT-based phase correlation (Foroosh et al. 2002). Optionally refines the estimate with normalised cross-correlation. Both rasters must share the same location and resolution; use g.region before running to ensure alignment. Output: a registered (shifted) version of the slave raster and an optional CSV shift report (dx, dy in pixels and map units).

## KEYWORDS

[Planetary](Planetary.html), [co-registration](topic_co-registration.html), [image matching](keywords.html#image%20matching), [phase correlation](keywords.html#phase%20correlation), [sub-pixel](keywords.html#sub-pixel), [raster](keywords.html#raster)

## SYNOPSIS

<div id="name">

**p.coregister**  

</div>

**p.coregister --help**  

<div id="synopsis">

**p.coregister** \[-**nw**\] **master**=*name* **slave**=*name* **output**=*name* \[**report**=*string*\] \[**search**=*integer*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-n**  
Refine phase-correlation peak with normalised cross-correlation (slower but more robust for noisy/low-contrast images)

**-w**  
Do NOT apply Hann window before FFT. By default the Hann window is applied to reduce spectral leakage. Disable for images that already have smooth boundary conditions.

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

**master**=*name* **\[required\]**  
Master (reference) raster

**slave**=*name* **\[required\]**  
Slave raster to be registered onto master

**output**=*name* **\[required\]**  
Output registered raster (shifted slave)

**report**=*string*  
Output CSV shift report (dx_pix, dy_pix, dx_m, dy_m, method). Default: print to stdout.

**search**=*integer*  
NCC refinement search radius \[pixels\] around the phase-correlation peak (used only when -n is given)

Default: *5*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#algorithm" class="toc">Algorithm</a>
  - <a href="#limitations" class="toc">Limitations</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#output" class="toc">OUTPUT</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.coregister* co-registers two raster maps by estimating and correcting a translational pixel shift using **FFT-based phase correlation** (Foroosh et al. 2002, IEEE Trans. Image Process. 11:188-200).

Both rasters must share the same GRASS location, mapset and resolution. Use `g.region` to align them before running.

### <span id="algorithm">Algorithm</span>

1.  Both rasters are loaded into memory and NULL cells replaced by band mean.
2.  A 2-D Hann window is applied (unless `-w` is given) to reduce spectral leakage from non-periodic boundary conditions — recommended for real remote-sensing imagery.
3.  Both windowed rasters are mean-subtracted and forward-FFT'd (FFTW3).
4.  The normalised cross-power spectrum is formed: `C = S·conj(M) / |S·conj(M)|`
5.  The inverse FFT of C is the **phase-correlation surface**; its peak at `(dy, dx)` is the translational shift of slave relative to master.
6.  A 2-D parabolic fit around the peak gives sub-pixel precision.
7.  Optionally (`-n`), a normalised cross-correlation (NCC) search over a `search=` pixel window refines the estimate — useful for low-contrast or noisy images.
8.  The registered slave is written using bilinear interpolation.
9.  A CSV shift report is written (or printed to stdout).

### <span id="limitations">Limitations</span>

- **Translation only**: no rotation, scale or affine correction.
- Both rasters must cover the same extent and resolution (`g.region` first).
- Phase correlation is most accurate when both images have broadband spectral content (textured terrain, radar backscatter). For smooth or globally periodic images, disable the Hann window (`-w`) and use NCC refinement (`-n`).
- The maximum detectable shift is `rows/2` × `cols/2` pixels.

## <span id="parameters">PARAMETERS</span>

| Parameter | Default  | Description                                                     |
|-----------|----------|-----------------------------------------------------------------|
| `master=` | required | Reference raster                                                |
| `slave=`  | required | Raster to be registered                                         |
| `output=` | required | Registered (shifted) slave output                               |
| `report=` | stdout   | CSV shift report file                                           |
| `search=` | 5        | NCC refinement search radius \[pixels\] (with `-n`)             |
| `-n`      | off      | Refine with NCC (slower, more robust)                           |
| `-w`      | off      | Disable Hann window (use for DFT-aligned or noise-free signals) |

## <span id="output">OUTPUT</span>

The shift report CSV contains one data row:

<div class="code">

    dx_pix, dy_pix, dx_m, dy_m, method

</div>

- `dx_pix`, `dy_pix`: shift in pixels (positive = slave is shifted east/south)
- `dx_m`, `dy_m`: shift in map units (ewres × dx_pix, nsres × dy_pix)
- `method`: `phase_correlation` or `ncc_refined`

## <span id="examples">EXAMPLES</span>

Co-register two CTX strips over the same region:

<div class="code">

    g.region raster=ctx_2012
    p.coregister master=ctx_2012 slave=ctx_2015 output=ctx_2015_reg \
        report=ctx_shift.csv

</div>

Co-register CRISM with HiRISE (NCC refinement for noisy hyperspectral):

<div class="code">

    p.coregister master=hirise_red slave=crism_summary \
        output=crism_reg report=crism_shift.csv \
        search=10 flags=n

</div>

## <span id="notes">NOTES</span>

- Phase correlation requires FFTW3 (`libfftw3`).
- For sub-pixel NCC refinement, integer-pixel accuracy from phase correlation is used as the search centre; `search=` controls the ±radius of the NCC sweep (larger = more robust, slower).
- The registered slave always has NODATA margins at the shifted edges.

## <span id="references">REFERENCES</span>

Foroosh H., Zerubia J.B. & Berthod M. (2002). Extension of phase correlation to subpixel registration. *IEEE Trans. Image Process.* 11(3):188–200.

## <span id="see-also">SEE ALSO</span>

*p.change*, *i.rectify*, *i.corr*

## SOURCE CODE

Available at: [p.coregister source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.coregister) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.coregister))

Latest change: Monday Jun 29 18:31:02 2026 in commit: 42b8cfac504034a6195796ced00fbd25e952edf8

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
