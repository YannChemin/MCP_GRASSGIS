# i.hyper.vegcamopaint

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.vegcamopaint.bak_20260925_prescreen`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Input hyperspectral 3D raster map (e.g. imported by 

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| output |  |  |  |  | Output basename for the abundance maps, RGB  |
| redge |  |  |  | 717 | Red-edge wavelength (nm) used for the coarse  |
| nir |  |  |  | 800 | Near-infrared wavelength (nm) used for the  |
| ndre_threshold |  |  |  | 0 | Minimum NDRE value to keep a pixel in the (coarse) vegetated ROI |
| sample |  |  |  | 20000 | Maximum number of ROI pixels used to search  |
| endmembers_out |  |  |  | 42 | Optional path to write the extracted  |
| camo_reference |  |  |  | 3 | Reference reflectance library (CSV:  |
| backend |  |  |  | auto | Unmixing backend: auto uses an OpenCL GPU when one is present  |

## Source map

- `cube.c`: `cube_open@20`, `cube_close@72`, `parse_band_lines@86`, `read_hyper_json@114`, `cube_read_wavelengths@169`, `cube_nearest_band@229`, `cube_read_block@239`, `cube_read_band@265`
- `detect.c`: `hist_kth@25`, `otsu_threshold@39`, `uf_find@120`, `uf_union@129`
- `endmembers.c`: `jacobi_eigen@26`, `cmp_hull_pt@85`, `convex_hull@104`, `extract_endmembers@122`, `spectral_angle@200`, `spectral_flatness@218`, `trim@240`, `parse_double@252`, `split_csv@266`, `cmp_wl_row@288`, `reflib_load@297`, `reflib_resample@389`, `reflib_free@424`, `reflib_spectrum@439`
- `main.c`: `now@26`, `define_file_option@94`, `check_overwrite@127`, `main@136`
- `output.c`: `finish_outputs@79`, `default_reference_path@131`
- `roi.c`: `splitmix64@23`, `rng_seed@32`, `rotl@38`, `rng_next@43`, `rng_below@59`, `partial_shuffle@72`
- `tests/i_hyper_vegcamopaint_test.py`: `vegcamo_session@24`, `_build_cube@35`, `test_creates_expected_outputs@61`, `test_endmembers_are_labeled_correctly@80`, `test_abundance_is_pure_within_each_block@113`, `test_candidate_points_are_created@137`, `test_manual_threshold_method@182`, `test_bootstrap_with_matching_custom_reference@204`, `test_unsupervised_flag_skips_bootstrap_columns@241`, `test_default_bootstrap_reference_is_found@260`, `test_camo_bootstrap_with_matching_custom_library@283`, `test_default_threshold_method_is_zscore_and_runs@320`, `test_min_size_drops_small_clumps@343`, `_run_capture@371`, `test_both_libraries_pick_optimal_pairing@385`, `test_abundance_rows_follow_the_cube@422`, `test_opencl_backend_matches_cpu@444`, `test_default_reference_found_in_addon_base@480`, `test_composite_colours_encode_abundance@511`
- `unmix.c`: `unmix_backend_name@64`, `unmix_block@69`, `unmix_end@92`
- `unmix_opencl.c`: `unmix_cl_destroy@122`, `unmix_cl_block@236`, `unmix_cl_finish@257`, `unmix_cl_block@306`, `unmix_cl_finish@312`, `unmix_cl_destroy@318`

## Documentation found in the project

<!-- source: i.hyper.vegcamopaint.html -->

## DESCRIPTION

*i.hyper.vegcamopaint* searches a hyperspectral 3D raster (`raster_3d`, e.g. produced by [i.hyper.import](i.hyper.import.html)) for three spectral endmembers — live **vegetation**, **vehicle paint** (standard green army enamel) and **plastic-based camouflage net** — and maps their per-pixel abundance to a 3-layer RGB raster composite plus an imagery group: **green** = vegetation, **red** = vehicle paint, **blue** = camouflage net. It also thresholds the paint and camo-net abundance maps into two separate candidate point vector layers, ready to export or hand off to a field team. It is meant to help find vehicles or equipment camouflaged *inside* vegetated areas (fields, tree lines, forest edges), not to classify vegetation itself.

Processing steps:

1.  **Coarse vegetated-ROI mask.** NDRE (Normalized Difference Red Edge) is computed from the bands nearest to the `redge` and `nir` wavelengths. Pixels with `NDRE > ndre_threshold` define the region of interest. This threshold is deliberately lenient (default `0`): its job is only to strip clearly non-vegetated background (open water, bare soil, pavement, buildings) from the rest of the scene. It is **not** a per-pixel "is this vegetation" filter — vehicle paint and camouflage-net material have little to no red-edge signal themselves, so a strict/high threshold would silently discard the very targets this module looks for. Raise `ndre_threshold` only if you need to exclude more background; keep it low (or even slightly negative) to make sure camouflaged targets embedded in a vegetated scene stay in the ROI.
2.  **Endmember extraction.** Within the ROI, up to `sample` pixel spectra are used to find the 3 most spectrally extreme pixels: the spectra are projected onto their first two principal components (3 endmembers span a 2D simplex), and the maximum-area triangle among the convex-hull vertices of that projection is kept (a simplified N-FINDR-style search).
3.  **Endmember labeling.** The endmember with the highest own-spectrum NDRE is labeled vegetation. Of the remaining two, paint/camo are assigned by spectral similarity to reference libraries (the default — see the next step; whichever pairing of the two candidates to the two roles has the smaller total spectral angle wins) or, if bootstrapping is disabled, by which is smoother (paint) vs. more textured (camo) — lowest/highest first-derivative variance of the min-max normalized spectrum.
4.  **Endmember bootstrapping (default).** Rather than trusting the raw data-extracted paint/camo candidates from step 2 — each only as pure as the least-vegetated matching pixel that happens to exist in the scene — their spectra are replaced with known reference spectra (resampled onto the cube's own bands and rescaled to the image's own reflectance/DN level): a single reference for paint, and whichever material best matches in a small library of tarp/tent/shade-cover materials for camo. This is what makes small, heavily vegetation-diluted signals detectable at all; see [ENDMEMBER BOOTSTRAPPING](#endmember-bootstrapping).
5.  **Unmixing.** Every ROI pixel is unmixed against the 3 endmembers with an approximate fully-constrained (non-negative, sum-to-one) linear least squares, giving 3 abundance fractions per pixel.
6.  **Output.** Abundances are scaled to 0–255 and written as 3 single-band rasters, bundled into an imagery group (`i.group`), and combined into a single browsable palette-mode RGB preview (`r.composite -p`).
7.  **Candidate points.** The paint and camo-net abundance rasters are each thresholded into candidate/background, clumped (8-connected, as `r.clump -d`) into contiguous candidate blobs, and reduced to one point per blob (the blob cell nearest its centroid) — written as two separate point vectors, `<output>_paint_points` and `<output>_camo_points`, ready to hand off to a field team or another GIS workflow. Blobs smaller than `min_size` pixels are dropped as speckle. Each point carries `mean_abundance`, `max_abundance`, `n_cells` and `candidate_type` attribute columns.

## ENDMEMBER BOOTSTRAPPING

**The problem this solves.** Fully unsupervised endmember extraction (the original design) can only ever find an endmember as pure as the least-vegetated matching pixel that happens to exist in the scene. If every real target pixel in the image is already, say, 70% vegetation and 30% target material, the vertex the convex-hull search extracts is *itself* a 70/30 mixture, not a pure target spectrum — and unmixing every other pixel against that already-diluted endmember systematically under-estimates their target fraction, right when sensitivity matters most (a target mostly hidden under canopy).

**The fix.** By default, once the module has data-extracted 3 candidate endmembers and identified which two are playing the paint/camo roles, it replaces *those two spectra* with known reference reflectance curves — resampled onto the cube's own band wavelengths and rescaled (a single positive least-squares scalar, preserving the image's own reflectance/DN level, not the lab's) to the image's own brightness scale. Unmixing then runs against genuinely pure paint/camo endmembers regardless of how diluted the real target pixels in the scene are. This is standard practice in hyperspectral target detection (spectral-library-anchored / matched-filter-style unmixing), not a module-specific trick.

**Paint: a single bundled reference.** `reference_spectra/vehicle_paint_olive_drab_usgs_gds428.csv` is a real lab-measured spectrum: USGS Spectral Library Version 7, sample **GDS428, "Nylon_Webbing OlvDrab"** — i.e. Olive Drab, the historic standard US military equipment color — measured 0.35–2.5 µm with an ASD FieldSpec contact probe. It is fabric (nylon webbing), not paint-on-metal, so the exact paint-binder chemistry (e.g. the organic absorption features a real enamel coating shows near 2.26/2.31 µm) is not represented — it was chosen because its visible/NIR/SWIR *color* is the closest real, freely-redistributable match in the available libraries to a matte olive-drab vehicle paint.

**Camo: a bundled library, best match picked automatically.** `reference_spectra/camo_shade_library_usgs_splib07.csv` bundles 10 real lab-measured spectra, all from the same USGS library, covering the kind of plastic sheet/tarpaulin/tent/shade-cover materials a camouflage net is spectrally similar to — not just olive-drab netting, but the whole family of "cover something with plastic/fabric to block a view or cast shade" materials, since a real camo net's exact color and weave is unknown in advance:

| Column name           | Material                                                                                     |
|-----------------------|----------------------------------------------------------------------------------------------|
| `tarp_green`          | GDS339, light-green rip-stop plastic tarp                                                    |
| `tarp_blue_woven`     | GDS340, blue woven rip-stop plastic tarp                                                     |
| `pvc_white`           | GDS338, white PVC (pipe sample; proxy for PVC-coated tarp/tent canvas)                       |
| `visqueen_clear`      | GDS370, clear plastic sheeting (weathered)                                                   |
| `tyvek_white`         | GDS369, white Tyvek (event-marquee/groundsheet-type material)                                |
| `vinyl_white`         | GDS372, white vinyl plastic sheet                                                            |
| `nylon_green_ripstop` | GDS432, green ripstop nylon fabric                                                           |
| `nylon_blue_ripstop`  | GDS433, blue ripstop nylon fabric                                                            |
| `nylon_black_coated`  | GDS436, black-coated nylon fabric (blackout/shade-type — e.g. a fishing/beach sun shelter)   |
| `hdpe_white_opaque`   | GDS384, white opaque HDPE sheet (proxy for knitted shade netting, garden-party gazebo roofs) |

At runtime, whichever column is spectrally closest (smallest spectral angle) to the data-extracted camo candidate is selected and used to bootstrap the camo endmember. Both libraries are public-domain USGS data (Kokaly et al., 2017, USGS Data Series 1035, <https://doi.org/10.3133/ds1035>).

If you need a different material for either channel (a specific paint color, a genuine paint-on-metal spectrum, a specific net/tarp/tent fabric you've measured or sourced elsewhere, a region-specific camouflage scheme), supply your own reference — see `paint_reference` / `camo_reference` below.

**Options:**

- Default (no flag, no `paint_reference`/`camo_reference`): bootstrap from the bundled olive-drab paint reference and the bundled tarp/tent/shade-cover camo library.
- `paint_reference=<path to CSV>` / `camo_reference=<path to CSV>`: bootstrap from your own reference(s) instead. CSV format: `wavelength_nm` as the first column, followed by one or more named material columns (`wavelength_nm,reflectance` for a single spectrum, or `wavelength_nm,material1,material2,...` for a library — the bundled files can be used as templates; comment lines starting with `#` are ignored). Reflectance should be fractional (0–1); wavelengths outside a reference's own coverage are held at the nearest edge value (no extrapolation). `paint_reference` also accepts a multi-column library (best match picked the same way as for camo), and `camo_reference` accepts a single-column file, if you'd rather pin down one exact material per channel.
- `-u` flag: disable bootstrapping entirely (both channels) and fall back to fully unsupervised extraction for all three endmembers (the pre-bootstrap behavior), using the spectral-flatness heuristic to pick paint vs. camo instead of matching against a reference.

**Transparency / QA.** When bootstrapping is active, `endmembers_out` gains `paint_data_candidate` / `camo_data_candidate` columns: the *original*, data-extracted spectra before they were overridden, so you can compare them against the reference material(s) that replaced them. The matched material name(s) and their spectral-angle values are also printed to the console. A large angle (say, \> 40–50°) is a hint that no reference in the (bundled or supplied) library is a good match for what's actually in the scene — the module still proceeds, but the resulting detections should be treated with more caution in that case.

## THRESHOLDING THE ABUNDANCE MAPS

Turning a continuous 0–255 abundance map into yes/no candidate points needs a cut-off. `paint_threshold_method` and `camo_threshold_method` (independent, since the two materials can have very different abundance distributions) select how it is chosen:

- **zscore** (default) — keep pixels more than `paint_zscore` / `camo_zscore` standard deviations above the ROI mean abundance (default: 4). This is the safe default because a camouflaged target is normally a *lone anomaly in a large background population* (one vehicle or net among a whole vegetated scene), and z-score gives a false-alarm rate that is a controllable property of `k` and the number of ROI pixels, independent of whether the scene happens to contain a real second population. See [DETECTION LIMITS](#detection-limits) below for why this matters in practice.
- **otsu** — the abundance histogram is split at the value that maximizes between-class variance of a "candidate" vs. "background" grouping (Otsu's method). No parameter to tune, but it **assumes a genuinely bimodal population** — i.e. the candidate material actually covers a non-trivial, distinct chunk of the ROI (many pixels, e.g. a large encampment or a big disturbed patch). Given only a lone rare sub-pixel target in a large uniform background, Otsu has no real second mode to lock onto and instead splits the *background noise itself* roughly in half, which showed up as a 30–100% false-alarm rate in testing (see [DETECTION LIMITS](#detection-limits)). Use it only when you expect the candidate class to span a meaningful fraction of the ROI, not for a "find the one hidden vehicle" search.
- **percentile** — keep only the top `paint_percentile` / `camo_percentile` percent of ROI abundance values (default: 99, i.e. the top 1%). Useful when you have a rough idea of how rare the target is in the scene (e.g. "at most 1% of the vegetated area could plausibly be a hidden vehicle") and want a threshold that adapts to scene contrast without depending on a bimodal histogram shape. Like Otsu, its false-alarm rate is not directly controlled — it always flags exactly the top X%, even if the scene has no real target.
- **manual** — a fixed `paint_threshold` / `camo_threshold` value (0–255) you supply directly, e.g. from inspecting the abundance raster's histogram (`r.info -h`, `d.histogram`) or from a known detection threshold established on prior imagery from the same sensor/site.

**Recommendation:** keep `zscore` (the default) for the normal "search for a hidden target" use case; raise `paint_zscore`/`camo_zscore` (e.g. to 5) on very large scenes to keep the expected number of false alarms low, or lower it (e.g. to 2–3) if you'd rather over-flag candidates for a human to review than risk missing a weak one. Switch to `otsu` only if you expect the candidate material to cover a large, distinct fraction of the ROI (not a lone sub-pixel target). Use `manual` once you have calibrated a site-specific cut-off you want to reuse and lock in across many scenes of the same sensor.

## DETECTION LIMITS

**How small a camouflaged target can this module actually flag inside one vegetated pixel?** This was checked with a Monte Carlo simulation against a simulated 60×60 m (3600 m²) EMIT-class pixel — the module's own `_unmix()` and threshold functions, not a separate re-derivation. Setup, so the numbers below are read correctly:

- Endmembers were supplied as ground truth rather than re-extracted by the module's own convex-hull search (step 2 above). This isolates "how small a fraction can unmixing + thresholding detect", separate from endmember-extraction error, which adds further uncertainty on top of this in real use.
- Vegetation/paint/camo-net spectra were illustrative synthetic curves built from generic, widely published spectral behavior (vegetation red edge and 1450/1950 nm water absorption; plastics' C–H overtone absorptions near ~1200/1730/2300 nm; matte enamel paint being flat and comparatively low-reflectance) — **not measured real material or vehicle signatures.**
- Per-band noise was a smooth, illustrative approximation of publicly-described EMIT-class performance (better SNR in VNIR, worse in SWIR and near water-vapor bands) — **not an official NASA EMIT noise model.**
- One target pixel was simulated inside a scene of 2000 pure-vegetation background pixels (representing a scene-wide ROI), 60 trials per tested fraction.

Two results fell out of this:

1.  **Otsu (previously the default) is the wrong tool for a lone rare target.** With no real second population to split, it partitioned background noise in half, giving 30–100% false-alarm rates at most tested fractions — that is not a working detector. This is why the default was changed to `zscore`.
2.  **With `zscore` at `k=4`** (≈0.4% false-alarm rate per trial, the new default), the smallest reliably detected (≥95% detection probability, ≤2% false-alarm rate) sub-pixel area was:
    | Target           | Min. reliable fraction | Area        | Linear size    |
    |------------------|------------------------|-------------|----------------|
    | Vehicle paint    | ~2.6%                  | **~92 m²**  | ~9.6 m square  |
    | Plastic camo net | ~6.0%                  | **~215 m²** | ~14.7 m square |

    Camo needs roughly double the area of paint before it clears the noise floor: a net *designed* to mimic vegetation's NIR reflectance is, by construction, spectrally harder to separate from the vegetation it's hiding in — that's expected physics, not a bug.

**What this means practically:** a typical exposed vehicle rooftop (~10–20 m²) is *below* the ~92 m² paint floor, and a net sized for a single vehicle (~24–100 m²) sits at or below the ~215 m² camo floor. Under this idealized, best-case analysis, a *single* vehicle or net, alone, in one 60 m EMIT pixel, with no other cues, would generally **not** be reliably flagged by this module — detection realistically needs several vehicles/nets clustered in one pixel, a larger disturbed/paint-dominant patch, or corroborating evidence from neighboring pixels (which this per-pixel algorithm does not itself exploit). Real-world performance will be worse than these numbers, since they don't account for endmember-extraction error, atmospheric-correction residuals, or non-linear mixing effects (shadowing, multiple scattering) that linear unmixing does not model. Treat this module's output as a first-pass statistical screening tool that narrows down candidates for human/field follow-up, not a detection/no-detection oracle.

**Why endmember bootstrapping matters here.** The endmembers in this simulation were supplied as ground truth (see the setup notes above) specifically to isolate the unmixing+thresholding question from endmember-extraction error. Endmember-extraction error is exactly what [ENDMEMBER BOOTSTRAPPING](#endmember-bootstrapping) addresses for both channels: without it, fully unsupervised extraction can only recover an endmember as pure as the least-diluted matching pixel in the scene, so real achievable performance sits *below* the floors above. Bootstrapping from known references is what lets real-world use approach, rather than fall short of, those idealized numbers — it does not push detection meaningfully below them, since the floors already assumed perfect endmembers. The camo-net bootstrap picks its reference automatically from a 10-material library rather than a single fixed spectrum (since real camo/shade-cover materials vary far more in color and weave than a single military paint color), so how close it gets to the idealized ~215 m² floor in practice depends on how well one of those 10 materials actually matches the real net in the scene — inspect `camo_data_candidate` and the printed spectral angle to judge that on a given image.

## NOTES

- Band wavelengths are read from the `hyper.json` metadata written by [i.hyper.import](i.hyper.import.html), falling back to per-band wavelength comments in `r3.info` (e.g. `Band 17: 848 nm`); if neither is present the module aborts.
- The 2D/3D computational region must exactly match the input cube (`g.region raster_3d=<input>`); the module checks rows/cols/depths and aborts with a clear message instead of silently resampling.
- The **paint vs. camouflage-net** assignment is, by default, based on spectral similarity to the paint and camo reference libraries (much more reliable than guessing); with `-u` it falls back to a spectral-flatness heuristic, not a physical classification. Always inspect `endmembers_out` (a CSV of the three spectra) if the result looks swapped.
- The bundled default references are real but generic materials (an olive-drab fabric for paint; a 10-material tarp/tent/shade-cover library for camo), not measurements of any specific vehicle or net — see [ENDMEMBER BOOTSTRAPPING](#endmember-bootstrapping) for what they are, their limitations, and how to supply your own.
- Pixels outside the ROI are null in all three abundance outputs, so keeping `ndre_threshold` low is important: it directly controls whether camouflaged targets ever reach the unmixing step.
- `sample` bounds the number of pixels used for the (expensive) convex-hull endmember search; it does not limit unmixing, which always runs on every ROI pixel.
- If no pixel passes a given threshold, the corresponding `*_points` vector is created empty (not skipped), so downstream scripts can rely on the output always existing.
- Unless **-u** is given, the bundled reference spectra (or the files passed as **paint_reference** / **camo_reference**) must be found; the module aborts rather than silently falling back to unsupervised endmembers.
- Candidate clumps are 8-connected; each candidate point is placed on the clump cell nearest the clump centroid, so it always falls inside the clump.

### Implementation and performance

The module is written in C. The cube is never held in memory: it is streamed twice through `Rast3d_get_block()` in blocks one tile deep (bands), which reads every tile exactly once.

1.  The first pass builds the NDRE ROI, drops pixels with a null in any band, and gathers the random spectra sample for the endmember search.
2.  Since abundances are a linear projection of each spectrum, the second pass accumulates that projection block by block, then clips, renormalizes and scales the result.

Memory use is about one block plus three abundance layers (roughly 0.3 GB for a 244-band, 4.9 Mpixel EMIT scene), instead of the whole cube.

The second pass runs on an OpenCL device when one is available (`backend=auto` uses a GPU if present; `backend=opencl` accepts any OpenCL device, including CPU implementations such as PoCL; `backend=cpu` forces OpenMP). Both paths produce the same abundances to within one 0–255 step.

The same sources also build a standalone binary on [libras3d](https://github.com/yannchemin/libras3d) (`make RAS3D=1`), which reads GeoTIFF or HDF5 cubes directly, with band wavelengths from a `<cube>.wl.json` sidecar. That build writes the abundance layers as GeoTIFF and the candidate points as CSV, and makes no RGB composite or imagery group.

## OPTIONS

- `input` — input hyperspectral 3D raster map (required).
- `output` — output basename; produces `<output>_veg`, `<output>_paint`, `<output>_camo`, the `<output>` RGB preview, the `<output>_group` imagery group, and the `<output>_paint_points` / `<output>_camo_points` candidate point vectors (required).
- `redge` — red-edge wavelength in nm for NDRE (default: 717).
- `nir` — near-infrared wavelength in nm for NDRE (default: 800).
- `ndre_threshold` — minimum NDRE to keep a pixel in the coarse vegetated ROI (default: 0). Keep this low so camouflaged targets are not excluded before unmixing.
- `sample` — maximum number of ROI pixels used to search for endmembers, 0 = use all (default: 20000).
- `seed` — random seed for pixel subsampling (default: 42).
- `endmembers_out` — optional CSV path with the 3 extracted spectra, one row per band (wavelength, vegetation, paint, camo, and `paint_data_candidate` / `camo_data_candidate` when bootstrapping is active).
- `paint_reference` — path to a reference reflectance CSV/library (`wavelength_nm,reflectance[,reflectance2,...]`) used to bootstrap the paint endmember; defaults to the bundled olive-drab reference. See [ENDMEMBER BOOTSTRAPPING](#endmember-bootstrapping).
- `camo_reference` — path to a reference reflectance library CSV (`wavelength_nm,material1,material2,...`) used to bootstrap the camo endmember from whichever material matches best; defaults to the bundled tarp/tent/shade-cover library. See [ENDMEMBER BOOTSTRAPPING](#endmember-bootstrapping).
- `-u` flag — disable paint- and camo-endmember bootstrapping; extract all three endmembers purely from the image (pre-bootstrap behavior).
- `paint_threshold_method` / `camo_threshold_method` — `zscore` (default), `otsu`, `percentile` or `manual`; see [THRESHOLDING THE ABUNDANCE MAPS](#thresholding-the-abundance-maps).
- `paint_threshold` / `camo_threshold` — fixed 0–255 abundance threshold, used when the corresponding method is `manual`.
- `paint_percentile` / `camo_percentile` — percentile kept as candidates, used when the corresponding method is `percentile` (default: 99).
- `paint_zscore` / `camo_zscore` — standard deviations above the ROI mean, used when the corresponding method is `zscore` (default: 4).
- `min_size` — minimum contiguous candidate-pixel count kept as a candidate point; smaller blobs are discarded as speckle (default: 3).
- `backend` — `auto` (default), `opencl` or `cpu`: where the unmixing pass runs; see [Implementation and performance](#implementation-and-performance).

## EXAMPLES

<div class="code">

    # Set the region to match the imported cube
    g.region raster_3d=prisma

    i.hyper.vegcamopaint input=prisma output=camo_scan \
                         endmembers_out=/tmp/camo_scan_endmembers.csv

    # Console output (excerpt):
    Using band 34 (717.2 nm) as red-edge and band 41 (799.8 nm) as NIR for NDRE
    182340 pixel(s) kept in the vegetated ROI (NDRE > 0)
    Searching for 3 endmembers among 20000 sampled pixel(s)...
    vegetation NDRE=0.612
    Bootstrapping paint endmember from reference </.../reference_spectra/vehicle_paint_olive_drab_usgs_gds428.csv>,
    material 'olive_drab_nylon_webbing_gds428' (spectral angle=22.4 deg)
    Bootstrapping camo endmember from reference </.../reference_spectra/camo_shade_library_usgs_splib07.csv>,
    material 'nylon_green_ripstop' (spectral angle=9.8 deg)
    Bootstrapped endmember(s) replaced with (rescaled) reference spectra: unmixing is no
    longer limited by how pure the best matching pixel in this image happens to be, so
    smaller mixed-in fractions are detectable.
    Created RGB composite <camo_scan> (red=paint, green=vegetation, blue=camo)
    Created imagery group <camo_scan_group> (band order: paint, vegetation, camo)
    paint threshold method=zscore -> 187.4 (ROI mean=21.4, std=38.9)
    paint: threshold=187.4, 2 candidate point(s) written to <camo_scan_paint_points>
    camo threshold method=zscore -> 159.9 (ROI mean=19.1, std=35.2)
    camo: threshold=159.9, 1 candidate point(s) written to <camo_scan_camo_points>

</div>

<div class="code">

    # Strip more background (e.g. a lot of bare soil/pavement in view),
    # custom red-edge/NIR bands, and a larger scene: raise k to keep the
    # expected false-alarm count low as the pixel count grows

    g.region raster_3d=enmap

    i.hyper.vegcamopaint input=enmap output=site1 \
                         redge=720 nir=810 ndre_threshold=0.05 sample=50000 \
                         paint_zscore=5 camo_zscore=5 min_size=5

    # Or, for a scene where the candidate material genuinely spans a
    # large, distinct chunk of the ROI (not a lone hidden target):
    i.hyper.vegcamopaint input=enmap output=site2 \
                         paint_threshold_method=otsu camo_threshold_method=otsu

</div>

<div class="code">

    # Bootstrap the paint endmember from your own reference spectrum,
    # and the camo endmember from your own small library (e.g. a
    # region-specific net/tarp/tent material you've measured or
    # sourced), instead of the bundled defaults; then disable
    # bootstrapping entirely for comparison

    g.region raster_3d=prisma

    i.hyper.vegcamopaint input=prisma output=camo_custom \
                         paint_reference=/data/my_vehicle_paint.csv \
                         camo_reference=/data/my_camo_net_library.csv \
                         endmembers_out=/tmp/camo_custom_endmembers.csv

    i.hyper.vegcamopaint input=prisma output=camo_unsupervised -u \
                         endmembers_out=/tmp/camo_unsupervised_endmembers.csv

</div>

## SEE ALSO

*[i.hyper.import](i.hyper.import.html), [i.hyper.preproc](i.hyper.preproc.html), [i.hyper.composite](i.hyper.composite.html), [r.composite](https://grass.osgeo.org/grass-stable/manuals/r.composite.html), [i.group](https://grass.osgeo.org/grass-stable/manuals/i.group.html), [r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html), [r.to.vect](https://grass.osgeo.org/grass-stable/manuals/r.to.vect.html), [v.rast.stats](https://grass.osgeo.org/grass-stable/manuals/v.rast.stats.html), [g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html), [r3.info](https://grass.osgeo.org/grass-stable/manuals/r3.info.html), [USGS Spectral Library Version 7](https://doi.org/10.3133/ds1035) (source of the bundled default paint and camo reference spectra)*

## AUTHORS

Yann Chemin

<!-- source: i.hyper.vegcamopaint.md -->

## DESCRIPTION

*i.hyper.vegcamopaint* searches a hyperspectral 3D raster
(`raster_3d`, e.g. produced by
[i.hyper.import](i.hyper.import.html)) for three spectral
endmembers — live **vegetation**, **vehicle paint** (standard green
army enamel) and **plastic-based camouflage net** — and maps their
per-pixel abundance to a 3-layer RGB raster composite plus an imagery
group: **green** = vegetation, **red** = vehicle paint, **blue** =
camouflage net. It also thresholds the paint and camo-net abundance
maps into two separate candidate point vector layers, ready to export
or hand off to a field team. It is meant to help find vehicles or
equipment camouflaged *inside* vegetated areas (fields, tree lines,
forest edges), not to classify vegetation itself.

Processing steps:

1. **Coarse vegetated-ROI mask.** NDRE (Normalized Difference Red
   Edge) is computed from the bands nearest to the `redge` and `nir`
   wavelengths. Pixels with `NDRE > ndre_threshold` define the region
   of interest. This threshold is deliberately lenient (default `0`):
   its job is only to strip clearly non-vegetated background (open
   water, bare soil, pavement, buildings) from the rest of the scene.
   It is **not** a per-pixel "is this vegetation" filter — vehicle
   paint and camouflage-net material have little to no red-edge signal
   themselves, so a strict/high threshold would silently discard the
   very targets this module looks for. Raise `ndre_threshold` only if
   you need to exclude more background; keep it low (or even slightly
   negative) to make sure camouflaged targets embedded in a vegetated
   scene stay in the ROI.
2. **Endmember extraction.** Within the ROI, up to `sample` pixel
   spectra are used to find the 3 most spectrally extreme pixels: the
   spectra are projected onto their first two principal components (3
   endmembers span a 2D simplex), and the maximum-area triangle among
   the convex-hull vertices of that projection is kept (a simplified
   N-FINDR-style search).
3. **Endmember labeling.** The endmember with the highest own-spectrum
   NDRE is labeled vegetation. Of the remaining two, paint/camo are
   assigned by spectral similarity to reference libraries (the
   default — see the next step; whichever pairing of the two
   candidates to the two roles has the smaller total spectral angle
   wins) or, if bootstrapping is disabled, by which is smoother
   (paint) vs. more textured (camo) — lowest/highest first-derivative
   variance of the min-max normalized spectrum.
4. **Endmember bootstrapping (default).** Rather than trusting the raw
   data-extracted paint/camo candidates from step 2 — each only as
   pure as the least-vegetated matching pixel that happens to exist in
   the scene — their spectra are replaced with known reference spectra
   (resampled onto the cube's own bands and rescaled to the image's
   own reflectance/DN level): a single reference for paint, and
   whichever material best matches in a small library of tarp/tent/
   shade-cover materials for camo. This is what makes small, heavily
   vegetation-diluted signals detectable at all; see
   [ENDMEMBER BOOTSTRAPPING](#endmember-bootstrapping).
5. **Unmixing.** Every ROI pixel is unmixed against the 3 endmembers
   with an approximate fully-constrained (non-negative, sum-to-one)
   linear least squares, giving 3 abundance fractions per pixel.
6. **Output.** Abundances are scaled to 0–255 and written as 3
   single-band rasters, bundled into an imagery group (`i.group`), and
   combined into a single browsable palette-mode RGB preview
   (`r.composite -p`).
7. **Candidate points.** The paint and camo-net abundance rasters are
   each thresholded into candidate/background, clumped
   (8-connected, as `r.clump -d`) into contiguous candidate blobs, and
   reduced to one point per blob (the blob cell nearest its centroid)
   — written as two separate point
   vectors, `<output>_paint_points` and `<output>_camo_points`, ready
   to hand off to a field team or another GIS workflow. Blobs smaller
   than `min_size` pixels are dropped as speckle. Each point carries
   `mean_abundance`, `max_abundance`, `n_cells` and `candidate_type`
   attribute columns.

## ENDMEMBER BOOTSTRAPPING

**The problem this solves.** Fully unsupervised endmember extraction
(the original design) can only ever find an endmember as pure as the
least-vegetated matching pixel that happens to exist in the scene. If
every real target pixel in the image is already, say, 70% vegetation
and 30% target material, the vertex the convex-hull search extracts is
*itself* a 70/30 mixture, not a pure target spectrum — and unmixing
every other pixel against that already-diluted endmember systematically
under-estimates their target fraction, right when sensitivity matters
most (a target mostly hidden under canopy).

**The fix.** By default, once the module has data-extracted 3
candidate endmembers and identified which two are playing the
paint/camo roles, it replaces *those two spectra* with known reference
reflectance curves — resampled onto the cube's own band wavelengths and
rescaled (a single positive least-squares scalar, preserving the
image's own reflectance/DN level, not the lab's) to the image's own
brightness scale. Unmixing then runs against genuinely pure paint/camo
endmembers regardless of how diluted the real target pixels in the
scene are. This is standard practice in hyperspectral target detection
(spectral-library-anchored / matched-filter-style unmixing), not a
module-specific trick.

**Paint: a single bundled reference.** `reference_spectra/vehicle_paint_olive_drab_usgs_gds428.csv`
is a real lab-measured spectrum: USGS Spectral Library Version 7,
sample **GDS428, "Nylon_Webbing OlvDrab"** — i.e. Olive Drab, the
historic standard US military equipment color — measured 0.35–2.5 µm
with an ASD FieldSpec contact probe. It is fabric (nylon webbing), not
paint-on-metal, so the exact paint-binder chemistry (e.g. the organic
absorption features a real enamel coating shows near 2.26/2.31 µm) is
not represented — it was chosen because its visible/NIR/SWIR *color*
is the closest real, freely-redistributable match in the available
libraries to a matte olive-drab vehicle paint.

**Camo: a bundled library, best match picked automatically.**
`reference_spectra/camo_shade_library_usgs_splib07.csv` bundles 10 real
lab-measured spectra, all from the same USGS library, covering the kind
of plastic sheet/tarpaulin/tent/shade-cover materials a camouflage net
is spectrally similar to — not just olive-drab netting, but the whole
family of "cover something with plastic/fabric to block a view or cast
shade" materials, since a real camo net's exact color and weave is
unknown in advance:

| Column name | Material |
|---|---|
| `tarp_green` | GDS339, light-green rip-stop plastic tarp |
| `tarp_blue_woven` | GDS340, blue woven rip-stop plastic tarp |
| `pvc_white` | GDS338, white PVC (pipe sample; proxy for PVC-coated tarp/tent canvas) |
| `visqueen_clear` | GDS370, clear plastic sheeting (weathered) |
| `tyvek_white` | GDS369, white Tyvek (event-marquee/groundsheet-type material) |
| `vinyl_white` | GDS372, white vinyl plastic sheet |
| `nylon_green_ripstop` | GDS432, green ripstop nylon fabric |
| `nylon_blue_ripstop` | GDS433, blue ripstop nylon fabric |
| `nylon_black_coated` | GDS436, black-coated nylon fabric (blackout/shade-type — e.g. a fishing/beach sun shelter) |
| `hdpe_white_opaque` | GDS384, white opaque HDPE sheet (proxy for knitted shade netting, garden-party gazebo roofs) |

At runtime, whichever column is spectrally closest (smallest spectral
angle) to the data-extracted camo candidate is selected and used to
bootstrap the camo endmember. Both libraries are public-domain USGS
data (Kokaly et al., 2017, USGS Data Series 1035,
<https://doi.org/10.3133/ds1035>).

If you need a different material for either channel (a specific paint
color, a genuine paint-on-metal spectrum, a specific net/tarp/tent
fabric you've measured or sourced elsewhere, a region-specific
camouflage scheme), supply your own reference — see `paint_reference`
/ `camo_reference` below.

**Options:**

- Default (no flag, no `paint_reference`/`camo_reference`): bootstrap
  from the bundled olive-drab paint reference and the bundled
  tarp/tent/shade-cover camo library.
- `paint_reference=<path to CSV>` / `camo_reference=<path to CSV>`:
  bootstrap from your own reference(s) instead. CSV format:
  `wavelength_nm` as the first column, followed by one or more named
  material columns (`wavelength_nm,reflectance` for a single spectrum,
  or `wavelength_nm,material1,material2,...` for a library — the
  bundled files can be used as templates; comment lines starting with
  `#` are ignored). Reflectance should be fractional (0–1); wavelengths
  outside a reference's own coverage are held at the nearest edge value
  (no extrapolation). `paint_reference` also accepts a multi-column
  library (best match picked the same way as for camo), and
  `camo_reference` accepts a single-column file, if you'd rather pin
  down one exact material per channel.
- `-u` flag: disable bootstrapping entirely (both channels) and fall
  back to fully unsupervised extraction for all three endmembers (the
  pre-bootstrap behavior), using the spectral-flatness heuristic to
  pick paint vs. camo instead of matching against a reference.

**Transparency / QA.** When bootstrapping is active, `endmembers_out`
gains `paint_data_candidate` / `camo_data_candidate` columns: the
*original*, data-extracted spectra before they were overridden, so you
can compare them against the reference material(s) that replaced them.
The matched material name(s) and their spectral-angle values are also
printed to the console. A large angle (say, > 40–50°) is a hint that no
reference in the (bundled or supplied) library is a good match for
what's actually in the scene — the module still proceeds, but the
resulting detections should be treated with more caution in that case.

## THRESHOLDING THE ABUNDANCE MAPS

Turning a continuous 0–255 abundance map into yes/no candidate points
needs a cut-off. `paint_threshold_method` and `camo_threshold_method`
(independent, since the two materials can have very different
abundance distributions) select how it is chosen:

- **zscore** (default) — keep pixels more than `paint_zscore` /
  `camo_zscore` standard deviations above the ROI mean abundance
  (default: 4). This is the safe default because a camouflaged target
  is normally a *lone anomaly in a large background population* (one
  vehicle or net among a whole vegetated scene), and z-score gives a
  false-alarm rate that is a controllable property of `k` and the
  number of ROI pixels, independent of whether the scene happens to
  contain a real second population. See
  [DETECTION LIMITS](#detection-limits) below for why this matters in
  practice.
- **otsu** — the abundance histogram is split at the value that
  maximizes between-class variance of a "candidate" vs. "background"
  grouping (Otsu's method). No parameter to tune, but it **assumes a
  genuinely bimodal population** — i.e. the candidate material
  actually covers a non-trivial, distinct chunk of the ROI (many
  pixels, e.g. a large encampment or a big disturbed patch). Given
  only a lone rare sub-pixel target in a large uniform background,
  Otsu has no real second mode to lock onto and instead splits the
  *background noise itself* roughly in half, which showed up as a
  30–100% false-alarm rate in testing (see
  [DETECTION LIMITS](#detection-limits)). Use it only when you expect
  the candidate class to span a meaningful fraction of the ROI, not
  for a "find the one hidden vehicle" search.
- **percentile** — keep only the top `paint_percentile` /
  `camo_percentile` percent of ROI abundance values (default: 99, i.e.
  the top 1%). Useful when you have a rough idea of how rare the
  target is in the scene (e.g. "at most 1% of the vegetated area could
  plausibly be a hidden vehicle") and want a threshold that adapts to
  scene contrast without depending on a bimodal histogram shape. Like
  Otsu, its false-alarm rate is not directly controlled — it always
  flags exactly the top X%, even if the scene has no real target.
- **manual** — a fixed `paint_threshold` / `camo_threshold` value
  (0–255) you supply directly, e.g. from inspecting the abundance
  raster's histogram (`r.info -h`, `d.histogram`) or from a known
  detection threshold established on prior imagery from the same
  sensor/site.

**Recommendation:** keep `zscore` (the default) for the normal
"search for a hidden target" use case; raise `paint_zscore`/
`camo_zscore` (e.g. to 5) on very large scenes to keep the expected
number of false alarms low, or lower it (e.g. to 2–3) if you'd rather
over-flag candidates for a human to review than risk missing a weak
one. Switch to `otsu` only if you expect the candidate material to
cover a large, distinct fraction of the ROI (not a lone sub-pixel
target). Use `manual` once you have calibrated a site-specific
cut-off you want to reuse and lock in across many scenes of the same
sensor.

## DETECTION LIMITS

**How small a camouflaged target can this module actually flag inside
one vegetated pixel?** This was checked with a Monte Carlo simulation
against a simulated 60×60 m (3600 m²) EMIT-class pixel — the module's
own `_unmix()` and threshold functions, not a separate re-derivation.
Setup, so the numbers below are read correctly:

- Endmembers were supplied as ground truth rather than re-extracted by
  the module's own convex-hull search (step 2 above). This isolates
  "how small a fraction can unmixing + thresholding detect", separate
  from endmember-extraction error, which adds further uncertainty on
  top of this in real use.
- Vegetation/paint/camo-net spectra were illustrative synthetic curves
  built from generic, widely published spectral behavior (vegetation
  red edge and 1450/1950 nm water absorption; plastics' C–H overtone
  absorptions near ~1200/1730/2300 nm; matte enamel paint being flat
  and comparatively low-reflectance) — **not measured real material or
  vehicle signatures.**
- Per-band noise was a smooth, illustrative approximation of
  publicly-described EMIT-class performance (better SNR in VNIR,
  worse in SWIR and near water-vapor bands) — **not an official NASA
  EMIT noise model.**
- One target pixel was simulated inside a scene of 2000 pure-vegetation
  background pixels (representing a scene-wide ROI), 60 trials per
  tested fraction.

Two results fell out of this:

1. **Otsu (previously the default) is the wrong tool for a lone rare
   target.** With no real second population to split, it partitioned
   background noise in half, giving 30–100% false-alarm rates at most
   tested fractions — that is not a working detector. This is why the
   default was changed to `zscore`.
2. **With `zscore` at `k=4`** (≈0.4% false-alarm rate per trial, the
   new default), the smallest reliably detected (≥95% detection
   probability, ≤2% false-alarm rate) sub-pixel area was:

   | Target | Min. reliable fraction | Area | Linear size |
   |---|---|---|---|
   | Vehicle paint | ~2.6% | **~92 m²** | ~9.6 m square |
   | Plastic camo net | ~6.0% | **~215 m²** | ~14.7 m square |

   Camo needs roughly double the area of paint before it clears the
   noise floor: a net *designed* to mimic vegetation's NIR reflectance
   is, by construction, spectrally harder to separate from the
   vegetation it's hiding in — that's expected physics, not a bug.

**What this means practically:** a typical exposed vehicle rooftop
(~10–20 m²) is *below* the ~92 m² paint floor, and a net sized for a
single vehicle (~24–100 m²) sits at or below the ~215 m² camo floor.
Under this idealized, best-case analysis, a *single* vehicle or net,
alone, in one 60 m EMIT pixel, with no other cues, would generally
**not** be reliably flagged by this module — detection realistically
needs several vehicles/nets clustered in one pixel, a larger
disturbed/paint-dominant patch, or corroborating evidence from
neighboring pixels (which this per-pixel algorithm does not itself
exploit). Real-world performance will be worse than these numbers,
since they don't account for endmember-extraction error, atmospheric-
correction residuals, or non-linear mixing effects (shadowing,
multiple scattering) that linear unmixing does not model. Treat this
module's output as a first-pass statistical screening tool that
narrows down candidates for human/field follow-up, not a
detection/no-detection oracle.

**Why endmember bootstrapping matters here.** The endmembers in this
simulation were supplied as ground truth (see the setup notes above)
specifically to isolate the unmixing+thresholding question from
endmember-extraction error. Endmember-extraction error is exactly what
[ENDMEMBER BOOTSTRAPPING](#endmember-bootstrapping) addresses for both
channels: without it, fully unsupervised extraction can only recover an
endmember as pure as the least-diluted matching pixel in the scene, so
real achievable performance sits *below* the floors above. Bootstrapping
from known references is what lets real-world use approach, rather than
fall short of, those idealized numbers — it does not push detection
meaningfully below them, since the floors already assumed perfect
endmembers. The camo-net bootstrap picks its reference automatically
from a 10-material library rather than a single fixed spectrum (since
real camo/shade-cover materials vary far more in color and weave than a
single military paint color), so how close it gets to the idealized
~215 m² floor in practice depends on how well one of those 10 materials
actually matches the real net in the scene — inspect
`camo_data_candidate` and the printed spectral angle to judge that on a
given image.

## NOTES

- Band wavelengths are read from the `hyper.json` metadata written by
  [i.hyper.import](i.hyper.import.html), falling back to per-band
  wavelength comments in `r3.info` (e.g. `Band 17: 848 nm`); if
  neither is present the module aborts.
- The 2D/3D computational region must exactly match the input cube
  (`g.region raster_3d=<input>`); the module checks rows/cols/depths
  and aborts with a clear message instead of silently resampling.
- The **paint vs. camouflage-net** assignment is, by default, based on
  spectral similarity to the paint and camo reference libraries (much
  more reliable than guessing); with `-u` it falls back to a
  spectral-flatness heuristic, not a physical classification. Always
  inspect `endmembers_out` (a CSV of the three spectra) if the result
  looks swapped.
- The bundled default references are real but generic materials (an
  olive-drab fabric for paint; a 10-material tarp/tent/shade-cover
  library for camo), not measurements of any specific vehicle or net —
  see [ENDMEMBER BOOTSTRAPPING](#endmember-bootstrapping) for what
  they are, their limitations, and how to supply your own.
- Pixels outside the ROI are null in all three abundance outputs, so
  keeping `ndre_threshold` low is important: it directly controls
  whether camouflaged targets ever reach the unmixing step.
- `sample` bounds the number of pixels used for the (expensive)
  convex-hull endmember search; it does not limit unmixing, which
  always runs on every ROI pixel.
- If no pixel passes a given threshold, the corresponding
  `*_points` vector is created empty (not skipped), so downstream
  scripts can rely on the output always existing.
- Unless `-u` is given, the bundled reference spectra (or the files
  passed as `paint_reference` / `camo_reference`) must be found; the
  module aborts rather than silently falling back to unsupervised
  endmembers.
- Candidate clumps are 8-connected; each candidate point is placed on
  the clump cell nearest the clump centroid, so it always falls inside
  the clump.

### Implementation and performance

The module is written in C. The cube is never held in memory: it is
streamed twice through `Rast3d_get_block()` in blocks one tile deep
(bands), which reads every tile exactly once.

1. The first pass builds the NDRE ROI, drops pixels with a null in any
   band, and gathers the random spectra sample for the endmember
   search.
2. Since abundances are a linear projection of each spectrum, the
   second pass accumulates that projection block by block, then clips,
   renormalizes and scales the result.

Memory use is about one block plus three abundance layers (roughly
0.3 GB for a 244-band, 4.9 Mpixel EMIT scene), instead of the whole
cube.

The second pass runs on an OpenCL device when one is available
(`backend=auto` uses a GPU if present; `backend=opencl` accepts any
OpenCL device, including CPU implementations such as PoCL;
`backend=cpu` forces OpenMP). Both paths produce the same abundances to
within one 0-255 step.

The same sources also build a standalone binary on
[libras3d](https://github.com/yannchemin/libras3d)
(`make RAS3D=1`), which reads GeoTIFF or HDF5 cubes directly, with band
wavelengths from a `<cube>.wl.json` sidecar. That build writes the
abundance layers as GeoTIFF and the candidate points as CSV, and makes
no RGB composite or imagery group.

## OPTIONS

- `input` — input hyperspectral 3D raster map (required).
- `output` — output basename; produces `<output>_veg`,
  `<output>_paint`, `<output>_camo`, the `<output>` RGB preview, the
  `<output>_group` imagery group, and the `<output>_paint_points` /
  `<output>_camo_points` candidate point vectors (required).
- `redge` — red-edge wavelength in nm for NDRE (default: 717).
- `nir` — near-infrared wavelength in nm for NDRE (default: 800).
- `ndre_threshold` — minimum NDRE to keep a pixel in the coarse
  vegetated ROI (default: 0). Keep this low so camouflaged targets are
  not excluded before unmixing.
- `sample` — maximum number of ROI pixels used to search for
  endmembers, 0 = use all (default: 20000).
- `seed` — random seed for pixel subsampling (default: 42).
- `endmembers_out` — optional CSV path with the 3 extracted spectra,
  one row per band (wavelength, vegetation, paint, camo, and
  `paint_data_candidate` / `camo_data_candidate` when bootstrapping is
  active).
- `paint_reference` — path to a reference reflectance CSV/library
  (`wavelength_nm,reflectance[,reflectance2,...]`) used to bootstrap
  the paint endmember; defaults to the bundled olive-drab reference.
  See [ENDMEMBER BOOTSTRAPPING](#endmember-bootstrapping).
- `camo_reference` — path to a reference reflectance library CSV
  (`wavelength_nm,material1,material2,...`) used to bootstrap the camo
  endmember from whichever material matches best; defaults to the
  bundled tarp/tent/shade-cover library. See
  [ENDMEMBER BOOTSTRAPPING](#endmember-bootstrapping).
- `-u` flag — disable paint- and camo-endmember bootstrapping; extract
  all three endmembers purely from the image (pre-bootstrap behavior).
- `paint_threshold_method` / `camo_threshold_method` —
  `zscore` (default), `otsu`, `percentile` or `manual`; see
  [THRESHOLDING THE ABUNDANCE MAPS](#thresholding-the-abundance-maps).
- `paint_threshold` / `camo_threshold` — fixed 0–255 abundance
  threshold, used when the corresponding method is `manual`.
- `paint_percentile` / `camo_percentile` — percentile kept as
  candidates, used when the corresponding method is `percentile`
  (default: 99).
- `paint_zscore` / `camo_zscore` — standard deviations above the ROI
  mean, used when the corresponding method is `zscore` (default: 4).
- `min_size` — minimum contiguous candidate-pixel count kept as a
  candidate point; smaller blobs are discarded as speckle
  (default: 3).
- `backend` — `auto` (default), `opencl` or `cpu`: where the
  unmixing pass runs; see
  [Implementation and performance](#implementation-and-performance).

## EXAMPLES

::: code

    # Set the region to match the imported cube
    g.region raster_3d=prisma

    i.hyper.vegcamopaint input=prisma output=camo_scan \
                         endmembers_out=/tmp/camo_scan_endmembers.csv

    # Console output (excerpt):
    Using band 34 (717.2 nm) as red-edge and band 41 (799.8 nm) as NIR for NDRE
    182340 pixel(s) kept in the vegetated ROI (NDRE > 0)
    Searching for 3 endmembers among 20000 sampled pixel(s)...
    vegetation NDRE=0.612
    Bootstrapping paint endmember from reference </.../reference_spectra/vehicle_paint_olive_drab_usgs_gds428.csv>,
    material 'olive_drab_nylon_webbing_gds428' (spectral angle=22.4 deg)
    Bootstrapping camo endmember from reference </.../reference_spectra/camo_shade_library_usgs_splib07.csv>,
    material 'nylon_green_ripstop' (spectral angle=9.8 deg)
    Bootstrapped endmember(s) replaced with (rescaled) reference spectra: unmixing is no
    longer limited by how pure the best matching pixel in this image happens to be, so
    smaller mixed-in fractions are detectable.
    Created RGB composite <camo_scan> (red=paint, green=vegetation, blue=camo)
    Created imagery group <camo_scan_group> (band order: paint, vegetation, camo)
    paint threshold method=zscore -> 187.4 (ROI mean=21.4, std=38.9)
    paint: threshold=187.4, 2 candidate point(s) written to <camo_scan_paint_points>
    camo threshold method=zscore -> 159.9 (ROI mean=19.1, std=35.2)
    camo: threshold=159.9, 1 candidate point(s) written to <camo_scan_camo_points>
:::

::: code

    # Strip more background (e.g. a lot of bare soil/pavement in view),
    # custom red-edge/NIR bands, and a larger scene: raise k to keep the
    # expected false-alarm count low as the pixel count grows

    g.region raster_3d=enmap

    i.hyper.vegcamopaint input=enmap output=site1 \
                         redge=720 nir=810 ndre_threshold=0.05 sample=50000 \
                         paint_zscore=5 camo_zscore=5 min_size=5

    # Or, for a scene where the candidate material genuinely spans a
    # large, distinct chunk of the ROI (not a lone hidden target):
    i.hyper.vegcamopaint input=enmap output=site2 \
                         paint_threshold_method=otsu camo_threshold_method=otsu
:::

::: code

    # Bootstrap the paint endmember from your own reference spectrum,
    # and the camo endmember from your own small library (e.g. a
    # region-specific net/tarp/tent material you've measured or
    # sourced), instead of the bundled defaults; then disable
    # bootstrapping entirely for comparison

    g.region raster_3d=prisma

    i.hyper.vegcamopaint input=prisma output=camo_custom \
                         paint_reference=/data/my_vehicle_paint.csv \
                         camo_reference=/data/my_camo_net_library.csv \
                         endmembers_out=/tmp/camo_custom_endmembers.csv

    i.hyper.vegcamopaint input=prisma output=camo_unsupervised -u \
                         endmembers_out=/tmp/camo_unsupervised_endmembers.csv
:::

## SEE ALSO

[i.hyper.import](i.hyper.import.html),
[i.hyper.preproc](i.hyper.preproc.html),
[i.hyper.composite](i.hyper.composite.html),
[r.composite](https://grass.osgeo.org/grass-stable/manuals/r.composite.html),
[i.group](https://grass.osgeo.org/grass-stable/manuals/i.group.html),
[r.clump](https://grass.osgeo.org/grass-stable/manuals/r.clump.html),
[r.to.vect](https://grass.osgeo.org/grass-stable/manuals/r.to.vect.html),
[v.rast.stats](https://grass.osgeo.org/grass-stable/manuals/v.rast.stats.html),
[g.region](https://grass.osgeo.org/grass-stable/manuals/g.region.html),
[r3.info](https://grass.osgeo.org/grass-stable/manuals/r3.info.html),
[USGS Spectral Library Version 7](https://doi.org/10.3133/ds1035)
(source of the bundled default paint and camo reference spectra)

## AUTHORS

Yann Chemin

