<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.atcorr*** - Per-pixel, body-aware atmospheric correction: retrieves an atmospheric state from diagnostic bands in the cube itself, then dispatches to a none/thin/thick correction strategy.

## KEYWORDS

[imagery](imagery.html), [atmospheric correction](topic_atmospheric_correction.html), [planetary](keywords.html#planetary), [radiative transfer](keywords.html#radiative%20transfer)

## SYNOPSIS

<div id="name">

**p.atcorr**  

</div>

**p.atcorr --help**  

<div id="synopsis">

**p.atcorr** \[-**m**\] **input**=*name* **body**=*string* **output**=*name* \[**wavelengths**=*string*\] \[**incidence**=*name*\] \[**emission**=*name*\] \[**phase**=*name*\] \[**model**=*string*\] \[**tau_bins**=*integer*\] \[**window_tolerance**=*float*\] \[**smooth**=*float*\] \[**db**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-m**  
Also write the retrieved atmospheric-parameter map (

\_param)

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
Input image group (calibrated reflectance / I/F)

Band order must match the wavelengths= CSV row order, unless bands carry wavelength_um sidecar metadata (p.in.isis).

**body**=*string* **\[required\]**  
Target planetary body

Selects the regime (none/thin/thick) and diagnostic-band registry from matter_bands.json's body_meta.\<body\>.atmosphere block.

Options: *mars, venus, mercury, moon*

**output**=*name* **\[required\]**  
Prefix for output corrected raster maps

One map per input band: \<prefix\>.\<bandname\>. Venus bands with no registered atmospheric window are written as NULL (no physics applies there).

**wavelengths**=*string*  
Two-column CSV: wavelength_um,fwhm_um — one row per band in the group

**incidence**=*name*  
Incidence-angle raster \[degrees\] (required for the thin/Mars regime)

Name of input raster map

**emission**=*name*  
Emission-angle raster \[degrees\] (required for the thin/Mars regime)

Name of input raster map

**phase**=*name*  
Phase-angle raster \[degrees\] (required for the thin/Mars regime)

Name of input raster map

**model**=*string*  
Hapke/Chandrasekhar model passed to p.atcorr.hapke (thin regime only)

Options: *isotropic1, isotropic2, anisotropic1, anisotropic2*

Default: *isotropic2*

**tau_bins**=*integer*  
Number of discrete tau values spanning \[tau_clear, tau_dusty\] (thin regime)

p.atcorr.hapke is evaluated once per bin per band; each pixel's per-pixel retrieved tau is then linearly interpolated between its two bracketing bins. More bins cost proportionally more p.atcorr.hapke calls.

Default: *5*

**window_tolerance**=*float*  
Max \|wavelength - window center\| \[um\] for a band to be treated as a Venus atmospheric window (thick regime)

Default: *0.03*

**smooth**=*float*  
Gaussian smoothing sigma \[pixels\] applied to the retrieved atmospheric-parameter map before correction

**db**=*string*  
Custom band database JSON file (overrides the built-in matter_bands.json)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#why-per-pixel,-not-one-global-scalar-(the-thin-regime)" class="toc">Why per-pixel, not one global scalar (the <code>thin</code> regime)</a>
  - <a href="#why-venus-is-not-thin-atmosphere-with-a-bigger-number-(the-thick-regime)" class="toc">Why Venus is not "thin atmosphere with a bigger number" (the <code>thick</code> regime)</a>
- <a href="#notes" class="toc">NOTES</a>
  - <a href="#cost-of-the-thin-regime" class="toc">Cost of the <code>thin</code> regime</a>
  - <a href="#diagnostic-band-registry" class="toc">Diagnostic-band registry</a>
  - <a href="#validated-against-real-data" class="toc">Validated against real data</a>
  - <a href="#not-implemented-(out-of-scope-for-this-version)" class="toc">Not implemented (out of scope for this version)</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.atcorr* is a generic, body-aware atmospheric correction dispatcher for rocky solar-system bodies. Unlike *p.atcorr.hapke*, which corrects a whole scene against one operator-supplied scalar optical depth (τ), *p.atcorr* **retrieves a per-pixel atmospheric state from specific diagnostic bands already present in the input cube**, then applies a body-appropriate correction strategy with that per-pixel state — because real atmospheric opacity (dust, haze, cloud) is not spatially uniform, and a real hyperspectral/multispectral cube usually carries the information needed to retrieve it directly, the same way Earth-observation tools retrieve AOD or water vapour from a handful of narrow bands rather than assuming one scene-wide value.

Each supported body carries a `regime` in `matter_bands.json`'s `body_meta.<body>.atmosphere` block, which selects one of three strategies:

| Regime  | Bodies        | Strategy                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|---------|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `none`  | Mercury, Moon | Passthrough — no scattering/absorbing column exists (surface-bound exosphere only).                                                                                                                                                                                                                                                                                                                                                                                                  |
| `thin`  | Mars          | Per-pixel τ retrieved from a registered diagnostic gas absorption band (continuum-removed band depth → calibrated τ-proxy), then applied via a small τ-bin interpolation table built from the existing *p.atcorr.hapke* engine.                                                                                                                                                                                                                                                      |
| `thick` | Venus         | No global radiative-transfer correction applies (cloud-top τ ≈ 25–40 in the visible makes direct surface imaging physically impossible outside specific instrument-engineered windows). Each registered window band is normalised per-pixel against a paired always-opaque reference band, removing local cloud-top opacity variation. Bands with no registered window are written NULL — refusing is the correct behaviour, not a fixed scalar "correction" with no physical basis. |

### <span id="why-per-pixel,-not-one-global-scalar-(the-thin-regime)">Why per-pixel, not one global scalar (the `thin` regime)</span>

*p.atcorr.hapke* takes one τ for the entire scene. *p.atcorr* instead:

1.  Computes the continuum-removed band depth of the body's registered diagnostic gas feature (e.g. Mars's CO₂ 2.01 µm band) using the *exact same* Clark & Roush (1984) linear-continuum formula `p.matter.bands` already uses for mineral detection — reused via direct import, not reimplemented.
2.  Converts that band depth to a τ-proxy via the database's `k_ref` calibration coefficient, clipped to the body's `[tau_clear, tau_dusty]` range; pixels with an out-of-range band depth fall back to `tau_clear`.
3.  Evaluates *p.atcorr.hapke* once per band at `tau_bins=` discrete τ values spanning `[tau_clear, tau_dusty]`, then linearly interpolates each pixel's correction between its two bracketing bins — a small, single-axis version of the trilinear-LUT pattern used by per-pixel AOD/H₂O retrieval tools (e.g. `i.hyper.atcorr`'s `aod_map=`), built from the already-validated Hapke/Chandrasekhar engine instead of a new radiative-transfer model.

This means more *p.atcorr.hapke* calls than the single-tau path (`tau_bins × n_bands`); see NOTES for the cost.

### <span id="why-venus-is-not-"thin-atmosphere-with-a-bigger-number"-(the-thick-regime)">Why Venus is not "thin atmosphere with a bigger number" (the `thick` regime)</span>

The single-scattering Hapke/Chandrasekhar formula in `p_atmosmodel` assumes an optically thin-to-moderate atmosphere; it is not valid at Venus's cloud-top optical depths. Real Venus missions instead **design the sensor around known narrow atmospheric windows** — Akatsuki IR2 and Venus Express VIRTIS-M both carry channels at 1.01–1.18, 1.31, 1.51 and 2.3 µm specifically because the deep atmosphere is more transparent there. *Even inside those windows*, published near-IR surface studies (e.g. Mueller et al. 2008) still normalise per-pixel against a simultaneous, always-opaque reference band to remove local cloud-top altitude/opacity variation — the same "diagnostic-band-pair → per-pixel atmospheric state → correction" pattern as the `thin` regime, just with the diagnostic pair pre-selected by the instrument designers rather than retrieved from a generic band set. *p.atcorr* implements exactly that per-pixel ratio normalisation for each registered window; it does not attempt a full multiple-scattering inversion of the cloud deck.

## <span id="notes">NOTES</span>

### <span id="cost-of-the-thin-regime">Cost of the `thin` regime</span>

Each band is corrected by `tau_bins` (default 5) separate *p.atcorr.hapke* invocations, so a 438-band CRISM-style cube with the default bin count issues 2190 module calls. Lower `tau_bins=` for faster, coarser correction; raise it for finer τ resolution at proportional cost.

### <span id="diagnostic-band-registry">Diagnostic-band registry</span>

The Mars τ-proxy retrieval and the Venus window/reference pairs both live in `matter_bands.json`: Mars's `bodies.mars.gases[name=co2_atm].retrieval` block, and Venus's `body_meta.venus.atmosphere.atmosphere_windows` list. Both are additive extensions of the existing per-species/per-body schema already used by `p.matter.bands` — no new top-level database file.

The Mars `k_ref` calibration coefficient is an order-of-magnitude placeholder (documented in its own `notes` field) pending calibration against a known-clear reference scene; treat `tau_proxy` as relative/qualitative until calibrated, and inspect it directly with the **-m** flag before trusting the corrected output quantitatively.

### <span id="validated-against-real-data">Validated against real data</span>

The Mars `thin`-regime path was run end-to-end on the real CRISM FRT00003BFB cube used throughout this repo's Mars Mineralogy chapter (438 bands, 5 τ bins, 2190 `p.atcorr.hapke` calls). Two real defects only surfaced this way, on real retrieved values, not on synthetic test data:

- **Retrieved τ silently floored to `tau_clear`.** An earlier version clipped every retrieved value to a lower bound of `tau_clear`, which is correct for the out-of-range *fallback* case but wrong for in-range retrievals: with this scene's real CO₂ band depths (0–0.29) and the placeholder `k_ref=0.42`, every single retrieved value was below `tau_clear=0.3` and the entire per-pixel signal collapsed to one flat scalar — exactly the failure mode `p.atcorr` exists to avoid. Fixed by floor-clamping only to 0 (physical non-negativity), reserving `tau_clear` strictly for the invalid/out-of-range fallback.
- **Retrieved τ below `tau_clear` nulled the output.** Once the above fix let real sub-`tau_clear` values through, they fell outside the `[tau_clear, tau_dusty]` span the τ-bin table is built over, and every such pixel came out NULL in the corrected bands (282/960 pixels on this scene, versus 60 genuinely-null input pixels). Fixed by clamping a *correction-only* copy of the retrieved τ into the bin table's domain for bracket selection, while the **-m** diagnostic map still reports the true, unclamped per-pixel retrieval.

Both are covered by regression tests in `testsuite/test_patcorr.py`.

### <span id="not-implemented-(out-of-scope-for-this-version)">Not implemented (out of scope for this version)</span>

Wavelength-dependent τ(λ) via an Ångström exponent, joint AOD+H₂O optimal estimation, adjacency-effect correction, and BRDF/polarisation correction are all real techniques used by mature Earth-observation atmospheric correction tools (e.g. `i.hyper.atcorr`, which this module's retrieval *pattern* — not code — is informed by) but are not implemented here. This is a single-axis τ-proxy retrieval with a small interpolation table, scoped to the bodies and diagnostic bands this repo's database currently documents.

## <span id="examples">EXAMPLES</span>

Mars, thin regime — requires `p.phocube` geometry. `p.phocube` now has a real per-pixel SPICE ephemeris mode (`-s`, reading kernels/target/ observer/time attached via `p.spiceinit`), but it only applies to **already-georeferenced** rasters (HiRISE/CTX RDR, MTRDR, `p.in.archive` COG products, etc.) — raw, un-projected pushbroom/framing sensor-grid cubes such as CRISM TRDR (imported pixel/line via `p.in.pds3 -g`) have no real per-pixel camera model anywhere in this suite and `-s` will refuse them with `G_fatal_error` rather than guess. For that case, flat-field mode (no `-s`) remains the only option, and it still derives each pixel's lat/lon directly from the GRASS region's east/north with no projection awareness, so **the active region must already be set to the scene's real geographic footprint** (not the sensor's native pixel/line grid) — otherwise sample/line indices get silently treated as degrees of longitude/latitude. See `p.phocube.md` for the full `-s` mode description and its requirements:

<div class="code">

    # Region must be the real ground footprint (e.g. from the product's own
    # corner coordinates), not the sensor's native pixel/line grid:
    g.region n=22.406 s=22.272 e=-17.946 w=-18.433 rows=15 cols=64
    p.phocube input=crism_mawrth_ir.1 target=mars \
        sun_x=0.55 sun_y=-0.10 sun_z=0.82 \
        obs_x=3254.8 obs_y=-1057.5 obs_z=1406.4 \
        -iep output=mawrth_geom_geo
    # Copy the resulting backplanes onto the cube's actual (pixel/line) region
    # before calling p.atcorr -- a row/col-shaped numpy round-trip via
    # r.out.bin/r.in.bin, not a reprojection, since both regions share the
    # same row/col count. See 00_download_and_import.sh in the Mars Mineralogy
    # chapter for the full worked version of this step.
    g.region raster=crism_mawrth_ir.1
    p.atcorr input=crism_mawrth_ir body=mars wavelengths=wavelengths_L.csv \
        incidence=mawrth_geom_incidence emission=mawrth_geom_emission \
        phase=mawrth_geom_phase \
        tau_bins=5 -m output=mawrth_corrected

</div>

Venus, thick regime — window/reference-ratio normalisation only, no geometry rasters needed:

<div class="code">

    p.atcorr input=venus_virtis body=venus window_tolerance=0.03 \
        -m output=venus_corrected

</div>

Mercury or Moon — passthrough:

<div class="code">

    p.atcorr input=messenger_mdis body=mercury output=mdis_passthrough

</div>

## <span id="references">REFERENCES</span>

- Clark, R.N. & Roush, T.L. (1984). Reflectance spectroscopy: Quantitative analysis techniques for remote sensing applications. *JGR* 89(B7).

- Mueller, N. et al. (2008). Venus surface thermal emission at 1 µm in VIRTIS imaging observations: Evidence for variation of crust and mantle differentiation conditions. *Planetary and Space Science* 56(6). <https://doi.org/10.1016/j.pss.2008.04.010>

- Smith, M.D. (2004). Interannual variability in TES atmospheric observations of Mars during 1999–2003. *Icarus* 167(1). <https://doi.org/10.1029/2003JE002084>

## <span id="see-also">SEE ALSO</span>

*[p.atcorr.hapke](p.atcorr.hapke.html), [p.matter.bands](p.matter.bands.html), [p.phocube](p.phocube.html)*

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.atcorr source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.atcorr) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.atcorr))

Latest change: Tuesday Jun 30 15:45:56 2026 in commit: e39a5485de2d93b43bd8ccf68bb0aaf1953004e3

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
