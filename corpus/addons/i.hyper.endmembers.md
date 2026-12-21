# i.hyper.endmembers

> **Provenance**: local repo (not necessarily online) - `/home/yann/dev/i.hyper.endmembers`
> **Language**: make, python. Entry point: `i.hyper.endmembers.py`.
> **Status**: local source; not necessarily published online.

Extract spectral endmembers from a hyperspectral 3D raster (PPI, N-FINDR, FIPPI, ATGP) and optionally map their abundances

## Interface (from parser directives / C definitions)

Flags:

- `-i` Identify each endmember against the shared i.hyper.lib_* spectral library (via i.hyper.speclookup) and label it with the best match's metadata, similarity score, and a confidence margin to the runner-up
- `-p` Plot the extracted endmember spectra (PNG; labeled with their identified library match if -i is also given -- solid line is the extracted endmember, dashed line its matched reference spectrum)
- `-w` Also display the endmember spectra plot in an interactive window (requires -p and a display)
- `-n` Disable ATGP-based initialization for NFINDR (no effect on other methods)
- `-b` Only use bands marked as valid (valid=1) in metadata
- `-l` Use longitude/latitude (WGS84) instead of native X/Y as the first two fields in output_file

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| input |  | yes |  |  | Input hyperspectral 3D raster map |
| output |  | no |  |  | Output vector map of endmember locations (attributes named by wavelength) |
| output_file |  | no |  |  | Output endmember spectra as CSV or JSON (first two columns/fields: X,Y, or lon,lat with -l) |
| output_format | string | no |  | csv | Format for output_file |
| abundance_prefix | string | no |  |  | Prefix for per-endmember abundance raster maps (enables spectral unmixing over the whole scene) |
| n_endmembers | integer | yes |  |  | Number of endmembers to extract |
| extraction_method | string | no |  | NFINDR | Endmember extraction algorithm |
| unmixing_method | string | no |  | FCLS | Spectral unmixing algorithm (used only with abundance_prefix) |
| maxit | integer | no |  |  | Maximum refinement iterations for NFINDR/FIPPI (default: 3x number of bands) |
| ppi_skewers | integer | no |  | 10000 | Number of random skewer directions for PPI/FIPPI (runtime scales linearly with this) |
| random_seed | integer | no |  |  | Random seed for PPI/FIPPI/random-initialization steps (for reproducibility) |
| sample_size | integer | no |  | 0 | The whole-region path materialises one 2D raster per band with r3.to.rast, which pays for the full scene once per band; a sample reads only the voxels it asks for, with r3.what. Measured on a 8471x7284x408 drone mosaic, 50000 sampled spectra at the native grid cost 367 s against 1 h 24 min to load the same cube at a tenth of that resolution, and the per-point cost is set by the cube tile geometry, so a sample spread over a large region costs far more per spectrum than one inside a small one (7.80 vs 0.57 ms per point). Endmember extraction looks for the few most extreme spectra, so a sample that misses a rare material cannot find it -- raise this, rather than lower it, when a material is expected but not found. Cannot be combined with abundance_prefix= |
| min_wavelength | double | no |  |  | Restrict processing to bands at or above this wavelength (nm) |
| max_wavelength | double | no |  |  | Restrict processing to bands at or below this wavelength (nm) |
| max_invalid_fraction | double | no |  | 0.0 | Exclude a band from endmember extraction entirely if more than this fraction of valid pixels have an out-of-range (outside 0.0-1.0) reflectance value in it -- catches systematic sensor/atmospheric-correction artifacts (e.g. a strong water-vapor absorption band) that per-band valid=1 metadata may not flag, before they can distort ATGP/N-FINDR/PPI/FIPPI's norm- and volume-based pixel selection. Default 0 excludes a band on even a single out-of-range pixel: these algorithms specifically hunt for rare/extreme pixels, so even a low-frequency artifact is disproportionately likely to land on exactly the pixels selected as endmembers. Set to 1.0 to disable |
| reflectance_scale | double | no |  | 0 | Surface-reflectance products are often stored scaled by 1000 or 10000. Endmember extraction itself is scale-free, but max_invalid_fraction's 0-1 range test and the identification query sent to i.hyper.speclookup are not. Detected from the cube's own value range when 0, and reported |
| homogeneity |  | no |  |  | Cross-checks that an endmember is a pure pixel and not merely an extreme one: a pixel sitting in a locally heterogeneous neighbourhood is usually a mixture or an edge. The value is sampled at each selected pixel and attached to the outputs as a homogeneity column/field, together with the raster's own region mean for scale. Any 2D raster is accepted and the value is reported exactly as stored -- a variance, stddev or mean-SAM map from i.variance.opencl measures variability, so there the LOW values are the homogeneous pixels |
| wavelength_unit | string | no |  | nm | Unit used for wavelength-based attribute/column names (values themselves are always reflectance) |
| spec_library | string | no |  |  | Shared spectral library root to identify endmembers against (default: i.hyper.speclookup's own default, $HOME/grassdata/hyperspeclib, as built by i.hyper.lib_ecosis/i.hyper.lib_usgs/i.hyper.lib_relab). Only used with -i |
| spec_server | string | no |  |  | Base URL of a spectral index server to identify against instead of scanning spec_library= (e.g. http://127.0.0.1:8977), passed to i.hyper.speclookup server=. An exact search over a resident normalised library, so identification costs milliseconds per endmember whatever the library's size. Only used with -i |
| spec_category | string | no | yes |  | Restrict identification to specific material categories (e.g. mineral,soil,vegetation; default: all). Requires spec_server=, as only the served index carries a normalised category per record. Only used with -i |
| spec_source_database | string | no | yes |  | Restrict identification to specific harvested sources (e.g. usgs_splib07,relab; default: all). Only used with -i |
| spec_dataset_id | string | no | yes |  | Restrict identification to specific dataset_id values (a USGS chapter, RELAB category, or EcoSIS package ID; default: all). Only used with -i |
| spec_similarity_method | string | no |  | sam | Spectral similarity metric used for identification (see i.hyper.speclookup). cosine, cr_sam and gd1 are computed by the index server only and need spec_server=. Only used with -i |
| spec_min_overlap_bands | integer | no |  | 5 | Minimum overlapping bands required to consider a library candidate during identification (absolute floor). With spec_server= it counts canonical grid points, and it is the threshold that holds whatever the cube's spectral gaps do to spec_min_overlap_fraction's denominator. Only used with -i |
| spec_min_overlap_fraction | double | no |  | 0.55 | Minimum overlapping bands required, as a fraction (0-1) of the cube's own band count -- both this and spec_min_overlap_bands must be satisfied. An absolute floor alone does not scale to a hyperspectral cube: e.g. 13 overlapping bands is a weak, edge-of-range match out of 255 EMIT bands. Default requires a majority (>50%) of the cube's bands to be covered before a match is trusted. With spec_server= the fraction applies to the grid points the cube covers after resampling, which shrinks where the cube has spectral gaps: a 408-band cube covering 203 of 216 grid points needs 112 points at 0.55, the same cube missing both water-vapour windows covers 167 and needs only 92, so set spec_min_overlap_bands= for a floor that does not move. Only used with -i |
| spec_top_n | integer | no |  | 3 | Number of ranked library candidates to request per endmember during identification (only the best match is attached, but >1 lets a confidence margin to the runner-up be reported). Only used with -i |
| plot_dir | string | no |  |  | Directory to save the endmember spectra plot PNG (default: the current GRASS location's own directory, e.g. $GISDBASE/$LOCATION_NAME/). Only used with -p |

## Source map

- `i.hyper.endmembers.py`: `_cleanup_tmp_rasters@321`, `_detect_reflectance_scale@344`, `extract_band@378`, `sample_cube@400`, `sample_raster_at@502`, `_raster_region_mean@530`, `_load_hyper_json_bands@547`, `get_band_info@588`, `atgp@685`, `ppi@719`, `_randomized_svd_components@760`, `_pca_reduce@782`, `nfindr@793`, `fippi@861`, `unmix_ucls@928`, `unmix_nnls@933`, `unmix_fcls@945`, `_wl_field_name@966`, `_dedupe_names@973`, `_reproject_to_lonlat@986`, `identify_endmembers@1009`, `_default_plot_dir@1134`, `_annotate_endpoint@1143`, `plot_endmembers@1151`, `main@1249`

## Documentation found in the project

<!-- source: i.hyper.endmembers.html -->

## DESCRIPTION

*i.hyper.endmembers* identifies the most spectrally "pure"/extreme pixels (endmembers) in a hyperspectral 3D raster cube — the classic first step of a linear spectral unmixing workflow — and reports their locations and spectra. Unlike *i.pysptools.unmix*, which works on a 2D imagery group, this module reads directly from a GRASS 3D raster (as produced by [i.hyper.import](i.hyper.import.html)), and follows the same band-metadata and region-handling conventions as the rest of the **i.hyper** module family.

Endmember extraction needs the whole scene loaded at once (unlike per-pixel classification, it searches for extremes across the full image), so processing is not chunked; keep the computational region to your actual area of interest, or sample it with **sample_size** (below).

### Extraction methods

- **ATGP** (Automatic Target Generation Process): starts from the pixel with maximum spectral norm, then repeatedly picks the pixel with the largest residual after projecting out the subspace spanned by the endmembers already found. Fast and deterministic.
- **NFINDR** (default): reduces the cube to *p*-1 dimensions via PCA (*p* = n_endmembers) and iteratively swaps candidate endmembers to maximize the volume of the simplex they form — the classic algorithm. Initialized from ATGP by default (**-n** to use a random start instead).
- **FIPPI**: a Fast Iterative Pixel Purity Index, in the spirit of Chang & Plaza (2006) — alternates between projecting the cube onto random and endmember-derived skewer directions and refining the candidate set until it stops changing.
- **PPI** (Pixel Purity Index): projects every pixel onto many random directions in band space and scores each pixel by how often it lands at a projection extremum. The only method that can extract more endmembers than there are bands.

PPI and FIPPI runtime scales with **ppi_skewers** and the number of valid pixels. Lower **ppi_skewers** for a quicker, less statistically robust estimate. (This is dominated by dense matrix multiplication, so it also benefits substantially from an optimized BLAS — e.g. OpenBLAS rather than the plain reference BLAS some distributions ship by default.)

### Outputs

- **output**: a point vector map, one point per endmember, with one attribute column per band named after its central wavelength (e.g. `wl_2265_19`), holding that endmember's reflectance at that band.
- **output_file**: the same spectra as CSV or JSON (**output_format**). The first two fields are the endmember's native projected X,Y by default, or longitude/latitude (WGS84) if **-l** is given — reprojected via `m.proj`, so this works from any source CRS, not just geographic locations.
- **abundance_prefix**: if given, also unmixes the *whole* scene against the extracted endmembers (**unmixing_method**) and writes one abundance raster per endmember (`<prefix>_1`, `<prefix>_2`, ...).

At least one of **output** / **output_file** is required.

### Unmixing methods

- **UCLS**: unconstrained least squares (fastest, no constraints).
- **NNLS**: non-negativity-constrained least squares.
- **FCLS** (default): fully constrained (non-negative *and* sums to one), via the standard trick of augmenting the system with a large-weight row enforcing the sum-to-one constraint and solving as NNLS (Heinz & Chang, 2001) — gives an exact-constraint result without needing a general QP solver such as cvxopt.

### Band metadata and compatibility

Band wavelength/FWHM/validity metadata is read the same way as *i.hyper.spectroscopy*: from *i.hyper.import*'s `grid3/<map>/hyper.json` sidecar if present, else `r3.info -h` history, else per-band `r.support` metadata. Use **-b** to restrict processing to bands marked valid (`valid=1`) in that metadata, and **min_wavelength**/ **max_wavelength** to restrict to a spectral sub-range (e.g. to exclude noisy detector edges or strong water-vapor absorption windows), consistent with *i.hyper.geology*'s convention.

### Automatic exclusion of out-of-range bands (max_invalid_fraction)

**-b**/**min_wavelength**/**max_wavelength** rely on the cube's own metadata (or the caller) already knowing which bands are unreliable. That is not always true: a real EMIT scene's per-band `valid=1` metadata did not flag two bands at ~1357nm and ~1417nm (classic strong water-vapor-absorption wavelengths) even though 61.7% and 28.1% of valid pixels there held a physically impossible out-of-range (outside 0.0-1.0) reflectance value — a sensor/atmospheric-correction artifact, not a measurement.

This matters more for extraction than it might seem: ATGP starts from the pixel with the single largest spectral vector norm, and N-FINDR/PPI/FIPPI all likewise select or refine endmembers by norm or simplex volume. An out-of-range value in even one band inflates that pixel's norm and can change which pixel looks most "extreme" — and because endmember algorithms specifically hunt for rare/extreme pixels, even a low-frequency artifact (one real case found here: just 0.14% of pixels in a third band) is disproportionately likely to land on exactly the pixels selected as endmembers, not average out harmlessly. Verified directly on this scene: excluding the two worst bands changed 2 of 6 ATGP-selected pixels, including the very first (max-norm) pick.

**max_invalid_fraction** (default 0.0) guards against this independent of **-b**/wavelength range/upstream metadata: after loading the cube, any band where more than this fraction of valid pixels has a value outside 0.0-1.0 is excluded entirely — from extraction, identification, and plotting — with a warning naming the wavelength and the fraction affected. The default of 0 (exclude on even a single contaminated pixel) is deliberately strict, for the reason above; raise it (e.g. to 0.01) if your sensor is known to have harmless, genuinely sparse per-pixel noise unrelated to a systematic band-level artifact. Set to 1.0 to disable entirely.

### Storage scale (reflectance_scale)

Every 0.0-1.0 test in this module — **max_invalid_fraction** above, and the identification query sent to *i.hyper.speclookup*, which drops any value outside that range — assumes the cube holds reflectance as a fraction. Surface-reflectance products commonly ship scaled by 1000 or 10000 instead. Extraction itself does not care, since a common factor cancels out of every norm and simplex volume, but those two tests do: against a cube stored x10000 *every band* looks entirely out of range and the module stops with "All bands were excluded by max_invalid_fraction".

**reflectance_scale** (default 0) is the divisor that converts stored values to reflectance. At 0 it is detected from the cube's own value range and reported, using the same detector and the same thresholds as *i.hyper.spectroscopy*'s option of the same name, so one cube resolves to the same scale in both modules. Give it explicitly to override a wrong detection.

### Sampling instead of the whole region (sample_size)

By default the module loads every pixel of the computational region. It does that with *r3.to.rast*, one 2D raster per band, which reads the whole scene once per band. Measured on the expeSiteAlpha Pourrieres drone mosaic (8471x7284x408): a single band slice takes 10-15 s, and loading the cube through all 408 of them took 1 h 24 min — at a 0.3 m region, already decimated tenfold, because at the native 0.03 m grid the loaded cube would be 61.7 M pixels x 408 bands, about 100 GB as float32.

**sample_size**=*n* instead reads *n* randomly chosen whole spectra with *r3.what*, which fetches only the voxels asked for, with no per-band pass over the scene and memory of only *n* x bands x 4 bytes. On the same cube, 50000 sampled spectra at native 0.03 m took 367 s, against the 1 h 24 min that loading the same cube took at a tenth of that resolution, and the whole run — sampling, N-FINDR for 20 endmembers and 20 identification queries — took 6 min 12 s. The sampled cells are drawn without replacement from the region's own cell grid and depend on **random_seed**, so a run is reproducible; coordinates and spectra of the selected endmembers are identical to what the whole-region path reports for the same pixel.

The cost is set by the cube's tile geometry, not by the band count. That mosaic is tiled 31x26x10 FCELL, so one 408-band spectrum spans 41 tiles and pulls about 1.3 MB to deliver 408 values. Scattered points share almost no tiles — 50000 points over 61.7 M pixels is one per 1234, where a tile column covers 806 — so the per-point cost is flat in the sample size and the reads add up to several times the size of the cube. Measured on this cube:

<div class="code">

    5000 points scattered over the scene   39.0 s   7.80 ms/point
    5000 points inside one 300x300 block    2.8 s   0.57 ms/point

</div>

Locality is therefore worth a factor of 14, and a sample restricted to a smaller region costs far less per spectrum than a sample spread over a large one. Enlarging the raster3d tile cache (`RASTER3D_DEFAULT_CACHE_SIZE`/`RASTER3D_MAX_CACHE_SIZE`) does not help the scattered case, where the misses are compulsory rather than capacity misses: it measured slightly *slower* (45.5 s against 39.0 s), while on the clustered case it gave 1.5 s against 2.8 s.

What a sample costs is coverage, not accuracy. Endmember extraction hunts for the few most extreme spectra in the scene, so a material covering a thousandth of the region has about a 1 in 1000 chance per sampled pixel of being seen at all: if a known material is missing from the result, raise **sample_size** rather than lowering it. Sampling is refused together with **abundance_prefix**, since unmixing writes an abundance for every pixel of the region and so needs the whole cube.

A sample whose size reaches the region's pixel count degenerates to querying every pixel one by one, which is slower than the whole-region path; the module warns and carries on.

### Cross-checking purity against local variability (homogeneity)

Extraction finds the most *extreme* spectra in the scene, which is not the same as the most *pure*. A pixel straddling two materials, or sitting on a shadow edge, is extreme in exactly the way N-FINDR and ATGP reward, and the spectrum it yields is a mixture no library will match well.

**homogeneity**=*raster* samples a 2D raster of local spectral variability at each selected pixel and attaches the value to every output as a `homogeneity` column (vector) or field (CSV/JSON), reporting it alongside the raster's own region mean:

<div class="code">

    Local variability from <mosaic_sam5> (region mean 0.305):
    Endmember 1: homogeneity=0.012 (0.04x region mean)
    Endmember 2: homogeneity=0.596 (1.95x region mean)

</div>

An endmember well below the region mean sits in a uniform neighbourhood and its spectrum is a plausible pure material; one well above it should be treated as a mixture or an edge, whatever its library match says.

Any 2D raster is accepted and the value is attached exactly as stored: this module does not know which way round the given measure runs. A variance, standard deviation or mean-SAM map from *i.variance.opencl* measures variability, so there the *low* values mark the homogeneous pixels, as in the example above. A null at an endmember location is reported as null and written as an empty field, never as zero. The raster is checked to exist before the cube is read, so a typo costs nothing.

### Identification against the shared spectral library (-i)

**-i** identifies every extracted endmember against the shared local spectral library built by *i.hyper.lib_ecosis*/*i.hyper.lib_usgs*/ *i.hyper.lib_relab*, by calling *i.hyper.speclookup* directly — one real GRASS module invocation covering all endmembers at once (each endmember becomes one query row in a temporary CSV, and *i.hyper.speclookup* already ranks one result set per row), not a reimplementation of its matching logic. This is the natural second step after extraction: N-FINDR/ATGP/PPI/FIPPI tell you *where* the spectrally distinct materials in a scene are; **-i** gives each one a candidate real-world identity.

Before being written to that query CSV, each endmember's own values are checked against the physical reflectance range: any value outside 0.0-1.0 (e.g. a water-vapor-absorption-band retrieval artifact — the same kind of spike the plot's fixed y-axis clips from view) is left blank in that row rather than passed through as-is or written as a literal `nan`. A blank CSV cell is skipped cleanly by *i.hyper.speclookup*'s own reader (`float('')` raises, same as any other unparseable value), simply dropping that one band from that endmember's query — whereas writing the literal text `nan` would not be caught (Python's `float()` parses the strings `"nan"`/`"inf"` successfully instead of raising, the same pitfall already fixed in the harvesters' own ingestion), and passing the raw out-of-range value through uncorrected would silently distort the SAM/correlation/Euclidean computation for every candidate compared against that endmember. This is not a cosmetic fix: on a real EMIT scene, a handful of such artifact values changed which library record several endmembers matched best, in one case improving the best match from `sam=55.7` (a poor fit) to `sam=9.4` (a much better one) once the corrupting values were excluded from the comparison.

- **spec_server=**: identify against a spectral index server (e.g. `http://127.0.0.1:8977`) instead of scanning a local **spec_library=** tree, passed straight through to *i.hyper.speclookup* **server=**. The server holds the whole library resident as one normalised matrix and answers an exact search, so identification costs milliseconds per endmember whatever the library's size — which is what makes a quarter-million-record library usable here at all. **spec_server=** and **spec_library=** are alternatives: giving both warns and uses the server, rather than leaving it ambiguous which one answered. Note that the served index carries each record's identity but not its own spectrum, so **-p** plots the extracted endmembers without the matched reference overplotted.
- **spec_source_database=**, **spec_dataset_id=**: narrow the search (e.g. to `usgs_splib07`'s mineral chapters for a geology scene, or `relab`'s `Rock`/`Mineral` categories) — the same filters *i.hyper.speclookup* itself takes, and for the same reason: matching against the full ~266,000-record library takes minutes, matching against one relevant source/category takes seconds. With **spec_server=** the filters cost nothing either way, so they serve to express what the scene can plausibly contain rather than to save time.
- **spec_category=**: restrict identification to specific material categories (`mineral`, `soil`, `rock`, `vegetation`, `water`, `snow_ice`, `man_made`, `organic_compound`, `mixture`, `other`). Needs **spec_server=**, since only the served index carries one normalised category per record.
- **spec_similarity_method=** (default `sam`, matching *i.hyper.speclookup*'s own default): Spectral Angle Mapper is usually the right choice here specifically because it is insensitive to a uniform brightness/albedo offset between a real scene endmember (subject to atmospheric and BRDF effects) and a clean lab/field reference spectrum.
- **spec_top_n=** (default 3): only the single best match is attached to the output, but requesting more than one candidate lets a **confidence margin** to the runner-up be computed — a small margin means the top match was only narrowly better than the next-best candidate (e.g. two visually similar minerals), a large margin means it was a clear winner.
- **spec_min_overlap_bands=** (default 5, absolute) and **spec_min_overlap_fraction=** (default 0.55, relative to the cube's own band count): both must be satisfied for a candidate to be considered at all. This matters more than it might look: some USGS NIC4/Nicolet mineral records are only measured from ~2400nm onward, so against a typical ~250-band VNIR/SWIR cube they only overlap in a narrow sliver of a dozen or so bands at the very edge of the range — technically above the old bands-only default of 5, but far too little evidence to trust a mineral identification from. The 0.55 default requires a clear majority (more than half) of the cube's bands to actually overlap before a match is trusted, rather than reporting a low-confidence match as if it were a strong one.

Each identified endmember is labeled with the best match's **source database**, **dataset**, **record ID**, **title**, **organization**, the **similarity score** (accuracy) and **number of overlapping bands** used to compute it, and the **confidence margin** to the runner-up (precision) — attached to the vector map's attribute table (`match_source`, `match_dataset`, `match_record`, `match_title`, `match_organization`, `match_score`, `match_overlap_bands`, `match_margin`) and, more fully, to **output_file** (the same fields plus `match_method` and the matched record's complete `match_extra_metadata` JSON — mineral/plant name, formula, collection locality, and everything else the source harvester captured). An endmember with no library candidate above **spec_min_overlap_bands** gets a blank/null match rather than a fabricated one.

### Plotting (-p / -w)

**-p** renders every extracted endmember's spectrum as a matplotlib PNG (solid line, one color per endmember). The y-axis is always fixed to 0.0-1.0, the physical range of a reflectance value — any excursion outside it in the underlying data (e.g. a water-vapor-absorption-band retrieval artifact) is a known data-quality issue and is simply clipped from view rather than being allowed to rescale the whole plot. The x-axis is clipped to the endmember's own wavelength range, even when a matched library record natively covers a much wider range — e.g. a Nicolet FTIR reference extending to 200,000+ nm would otherwise squeeze the whole comparison into an unreadable sliver. If **-i** was also given, each endmember's identified library match is overplotted in the same color as a dashed line, and the legend names the match's title, record ID, source, and similarity score alongside each endmember.

The PNG is written to **plot_dir** (default: the current GRASS location's own directory, `$GISDBASE/$LOCATION_NAME/` — so it lands alongside whatever project the input raster belongs to without needing to specify one explicitly) as `<output>_endmembers.png`, or `<input>_endmembers.png` if no vector **output** was requested. Add **-w** to also open it in an interactive window (needs a display; the file is still written either way). **-p** alone (without **output**/**output_file**) is a valid, plot-only invocation.

## NOTES

Column/field names are derived from each band's central wavelength, in **wavelength_unit** (nm by default), sanitized into valid SQL identifiers (e.g. `2265.19` nm becomes `wl_2265_19`).

Endmember coordinates are cell centers of whichever pixel was selected, computed directly from the active computational region — they are exact regardless of the region's resolution or extent relative to the raster's native footprint.

## EXAMPLES

The examples below use an EMIT scene imported with *i.hyper.import* into its own location, `emit_slovakia` (raster_3d map `emit_20240730`, 244 bands, `hyper.json` sidecar metadata). Its native footprint covers nearly all of Slovakia (1727 x 2746 pixels, north=49.10 south=48.17 east=20.53 west=19.04) — endmember extraction needs the whole active region loaded into memory at once (see above), so the *first* step in any real session is always to restrict the region to the actual area of interest, not run against the full native extent:

<div class="code">

    g.region n=48.70 s=48.60 e=19.80 w=19.70 res=0:00:01.952037
    g.region -g

</div>

<div class="code">

    projection=3
    zone=0
    n=48.7
    s=48.6
    w=19.7
    e=19.8
    nsres=0.000543478260869573
    ewres=0.000543478260869573
    rows=184
    cols=184
    cells=33856

</div>

### Example 1: N-FINDR (default), vector map + CSV with longitude/latitude

<div class="code">

    i.hyper.endmembers input=emit_20240730 output=slovakia_endmembers \
        output_file=slovakia_endmembers.csv -l n_endmembers=6 \
        extraction_method=NFINDR

</div>

<div class="code">

    Extracting 244 bands (184x184 pixels)…
    Extracting 6 endmembers using NFINDR…
    Writing endmember vector map → slovakia_endmembers…
    Writing endmember spectra (csv) → slovakia_endmembers.csv…
    Done: 6 endmember(s) extracted with NFINDR.

</div>

The vector map has one point per endmember and one attribute column per band, named by its central wavelength:

<div class="code">

    v.info -c map=slovakia_endmembers

</div>

<div class="code">

    INTEGER|cat
    DOUBLE PRECISION|x
    DOUBLE PRECISION|y
    DOUBLE PRECISION|wl_381_0056
    DOUBLE PRECISION|wl_388_4092
    DOUBLE PRECISION|wl_395_8158
    ...

</div>

And the CSV (**-l** puts longitude/latitude first, reprojected via `m.proj` from this location's native CRS — here already geographic, so the values are unchanged, but the same flag reprojects correctly from a projected/UTM location too):

<div class="code">

    lon,lat,wl_381_0056,wl_388_4092,wl_395_8158,wl_403_2254,...
    19.70027174,48.62038043,0.00179211446,0.00183079974,0.00186951912,0.00190832582,...

</div>

### Example 2: PPI + FCLS abundance mapping over the whole region

<div class="code">

    i.hyper.endmembers input=emit_20240730 output=slovakia_ppi \
        n_endmembers=5 extraction_method=PPI \
        abundance_prefix=slovakia_abund unmixing_method=FCLS random_seed=42

</div>

<div class="code">

    Extracting 244 bands (184x184 pixels)…
    Extracting 5 endmembers using PPI…
    Writing endmember vector map → slovakia_ppi…
    Unmixing abundances using FCLS…
    Done: 5 endmember(s) extracted with PPI.

</div>

This writes `slovakia_abund_1` .. `slovakia_abund_5`, one abundance raster per endmember, each valued 0-1 and summing to 1 across the five rasters at every pixel (FCLS's non-negativity + sum-to-one constraints):

<div class="code">

    r.univar map=slovakia_abund_1 -g

</div>

<div class="code">

    n=33856
    min=0
    max=1
    mean=0.0485496587901701

</div>

### Example 3: restrict to valid bands in a wavelength range, export JSON

<div class="code">

    i.hyper.endmembers input=emit_20240730 output=slovakia_endmembers_b \
        output_file=slovakia_endmembers.json output_format=json \
        n_endmembers=8 extraction_method=ATGP \
        -b min_wavelength=450 max_wavelength=2400

</div>

<div class="code">

    Extracting 221 bands (184x184 pixels)…
    Extracting 8 endmembers using ATGP…
    Writing endmember vector map → slovakia_endmembers_b…
    Writing endmember spectra (json) → slovakia_endmembers.json…
    Done: 8 endmember(s) extracted with ATGP.

</div>

221 of the cube's 244 bands fall in the requested 450-2400nm range; no **-l** here, so the JSON's first two fields are the native projected X,Y (this location happens to be geographic, so numerically these look like lon/lat too, but for a projected/UTM location they would not be):

<div class="code">

    [
      {
        "x": 19.78233695652174,
        "y": 48.674728260869564,
        "wl_455_1703": 0.0431,
        "wl_462_5989": 0.0448,
        ...
      },
      ...
    ]

</div>

### Example 4: identify each endmember against the shared spectral library

<div class="code">

    i.hyper.endmembers input=emit_20240730 output=slovakia_endmembers_id \
        output_file=slovakia_endmembers_id.csv -l -i n_endmembers=6 \
        extraction_method=NFINDR spec_source_database=usgs_splib07 \
        spec_dataset_id=ChapterV_Vegetation,ChapterM_Minerals,ChapterS_SoilsAndMixtures

</div>

<div class="code">

    Extracting 244 bands (184x184 pixels)…
    Extracting 6 endmembers using NFINDR…
    Identifying endmembers against the shared spectral library (i.hyper.speclookup)…
    Identified 6 of 6 endmember(s) (method=sam).
    Endmember 1: Vegetation (splib07a_LeafySpurge_Spurge-A2-Jun98_ASDFRa_AREF, usgs_splib07) -- sam=5.18419, margin=0.02959 (240 overlapping bands)
    Endmember 2: Vegetation (splib07a_Marsh_SCAM50%..._CRMS121v32_ASDFRa_AREF, usgs_splib07) -- sam=3.71498, margin=0.2749 (234 overlapping bands)
    Endmember 3: Vegetation (splib07a_LeafySpurge_Spurge-A1-Oct97_ASDFRa_AREF, usgs_splib07) -- sam=3.4407, margin=0.03746 (240 overlapping bands)
    Endmember 4: Vegetation (splib07a_Marsh_SCAM50%..._CRMS121v32_ASDFRa_AREF, usgs_splib07) -- sam=1.37321, margin=0.1085 (234 overlapping bands)
    Endmember 5: Vegetation (splib07a_Oak_QUDU_CA01-QUDU-1_bush_1_ASDFRa_AREF, usgs_splib07) -- sam=1.7603, margin=0.1107 (236 overlapping bands)
    Endmember 6: Vegetation (splib07a_Grass-Smoothbrome_YNP-SB-1_AVIRISb_RTGC, usgs_splib07) -- sam=3.79253, margin=0.2401 (237 overlapping bands)
    Writing endmember vector map → slovakia_endmembers_id…
    Writing endmember spectra (csv) → slovakia_endmembers_id.csv…
    Done: 6 endmember(s) extracted with NFINDR.

</div>

Genuinely sensible for this Slovakia forest scene: every endmember matches best against USGS's Vegetation chapter, not Minerals or Soils, despite all three being searched. The vector map's attribute table carries the identity and confidence fields directly:

<div class="code">

    v.db.select map=slovakia_endmembers_id columns=cat,match_title,match_record,match_score,match_overlap_bands,match_margin

</div>

<div class="code">

    cat|match_title|match_record|match_score|match_overlap_bands|match_margin
    1|Vegetation|splib07a_LeafySpurge_Spurge-A2-Jun98_ASDFRa_AREF|5.184195|240|0.029587
    2|Vegetation|splib07a_Marsh_SCAM50%..._CRMS121v32_ASDFRa_AREF|3.714981|234|0.274929
    ...

</div>

and the CSV additionally carries the full `match_extra_metadata` for the top match, e.g. for endmember 1:

<div class="code">

    {"documentation_format": "PLANT", "sample_id": "Spurge-A2-Jun98",
     "plant_type": "Invasive herbaceous perennial weed", "plant": "Leafy spurge",
     "latin_name": "Euphorbia esula L.", "collection_locality": "Golden, Colorado", ...}

</div>

### Example 5: identify and plot, on a real EMIT scene (emit_dubai)

Using the `emit_dubai` project's own `AlMarwanProjectSite` saved region and its `emit_20260623` cube (255 bands):

<div class="code">

    g.region region=AlMarwanProjectSite
    i.hyper.endmembers input=emit_20260623 output=dubai_endmembers \
        -i -p -b n_endmembers=6 extraction_method=NFINDR \
        spec_source_database=usgs_splib07

</div>

<div class="code">

    Extracting 255 bands (350x706 pixels)…
    WARNING: Excluding band at 1357.2nm from endmember extraction: 61.7% of
             valid pixels have an out-of-range (outside 0.0-1.0) reflectance
             value (max_invalid_fraction=0).
    WARNING: Excluding band at 1416.8nm from endmember extraction: 28.1% of
             valid pixels have an out-of-range (outside 0.0-1.0) reflectance
             value (max_invalid_fraction=0).
    WARNING: Excluding band at 1439.1nm from endmember extraction: 0.1% of
             valid pixels have an out-of-range (outside 0.0-1.0) reflectance
             value (max_invalid_fraction=0).
    Extracting 6 endmembers using NFINDR…
    Identifying endmembers against the shared spectral library (i.hyper.speclookup)…
    Identified 6 of 6 endmember(s) (method=sam).
    Endmember 1: Vegetation (splib07a_Rangeland_L02-045_S01%_G04%_ASDFRa_AREF, usgs_splib07) -- sam=4.0643, margin=0.06403 (247 overlapping bands)
    Endmember 2: Organic Compounds (splib07a_Xanthine_SA-X0626_90K_NIC4aa_RREF, usgs_splib07) -- sam=11.6209, margin=0.5861 (152 overlapping bands)
    Endmember 3: Liquids (splib07a_Water+Montmor_SWy-2+5.01g-l_ASDFRa_AREF, usgs_splib07) -- sam=12.8549, margin=3.96 (252 overlapping bands)
    Endmember 4: Vegetation (splib07a_Marsh_sediment_DWV3-0511_dry_ASDFRa_AREF, usgs_splib07) -- sam=5.36816, margin=0.4425 (242 overlapping bands)
    Endmember 5: Organic Compounds (splib07a_Peptidogylcan_SA-69554_ASDFRa_AREF, usgs_splib07) -- sam=5.96867, margin=0.3165 (252 overlapping bands)
    Endmember 6: Minerals (splib07a_Vesuvianite_HS446.1B_Idocras_ASDFRa_AREF, usgs_splib07) -- sam=2.86591, margin=0.01122 (252 overlapping bands)
    Wrote endmember spectra plot → /home/yann/grassdata/emit_dubai/dubai_endmembers_spectra.png
    Wrote reference spectra plot → /home/yann/grassdata/emit_dubai/dubai_endmembers_reference_spectra.png
    Writing endmember vector map → dubai_endmembers…
    Done: 6 endmember(s) extracted with NFINDR.

</div>

No **output_file**/**plot_dir** given here, so both PNGs land in the project's own directory automatically (`$GISDBASE/$LOCATION_NAME/` = `~/grassdata/emit_dubai/`), named entirely by the module from the vector output name. `dubai_endmembers_spectra.png` shows the six extracted endmembers together, numbered; `dubai_endmembers_reference_spectra.png` shows their six identified USGS matches together, same numbers/colors, each labeled with its full identity and score.

This run also demonstrates why **max_invalid_fraction**'s strict default (0) matters at the *extraction* stage, not just identification: with the two worst contaminated bands (and one marginal one, at just 0.14% of pixels) excluded before ATGP/N-FINDR ever run, different pixels get selected as endmembers than in an earlier run where those bands were left in — confirmed directly by comparing the raw ATGP pixel indices with and without the bands excluded (2 of 6 changed, including the very first max-norm pick). The endmember spectra plot is also visibly cleaner: no more multiple-hundred-percent reflectance spike near 1350-1450nm, since the pixels now selected were never chosen partly *because of* that artifact in the first place.

### Example 6: sample a large drone cube instead of loading it

The expeSiteAlpha Pourrieres mosaic is 8471x7284x408 at 0.03 m; the whole-region path measured 1 h 24 min of band extraction even at a decimated 0.3 m region, and would need about 100 GB of memory at the native one. Sampling 50000 whole spectra reads the same cube at full resolution in 367 s:

<div class="code">

    g.region raster_3d=mosaic_final
    i.hyper.endmembers input=mosaic_final output=expeSiteAlpha_endmembers \
        output_file=expeSiteAlpha_endmembers.csv n_endmembers=20 \
        extraction_method=NFINDR sample_size=50000 random_seed=42 \
        max_invalid_fraction=0.005 reflectance_scale=10000 \
        spec_server=http://127.0.0.1:8977 spec_top_n=5 -i -b

</div>

<div class="code">

    Sampling 50000 random pixels of 7284x8471 (408 bands)…
    Sampled 27752 valid of 50000 queried pixels (408 bands).
    Reflectance scale detected: 10000 (stored value / 10000 = reflectance)
    WARNING: Dropping 238 of 27752 valid pixels that are null in at least one
             band: the extraction algorithms cannot take a null. Bands with the
             most nulls: 1252.3nm (0.33%), 1247.2nm (0.33%), 1257.4nm (0.33%)
    Extracting 20 endmembers using NFINDR…
    Identified 20 of 20 endmember(s) (method=sam).

</div>

About 41% of that mosaic's bounding box is nodata, which is why 50000 queried pixels yield 27752 spectra. The run took 6 min 12 s in total, of which 367 s was the sampling itself.

Spatial variability from *i.variance.opencl* cross-checks the result, fed straight into **homogeneity** so that each endmember carries it:

<div class="code">

    i.variance.opencl input_3d=mosaic_final method=sam_mean size=5 \
        output=mosaic_sam5
    i.hyper.endmembers input=mosaic_final output=expeSiteAlpha_endmembers \
        n_endmembers=20 sample_size=50000 random_seed=42 \
        reflectance_scale=10000 homogeneity=mosaic_sam5

</div>

An endmember whose `homogeneity` is far above the region mean sits in a heterogeneous neighbourhood and is a mixed pixel or an edge, not a pure material.

## SEE ALSO

*[i.hyper.speclookup](i.hyper.speclookup.html), [i.hyper.lib_ecosis](i.hyper.lib_ecosis.html), [i.hyper.lib_usgs](i.hyper.lib_usgs.html), [i.hyper.lib_relab](i.hyper.lib_relab.html), [i.hyper.spectroscopy](i.hyper.spectroscopy.html), [i.hyper.import](i.hyper.import.html), [i.hyper.geology](i.hyper.geology.html), [i.pysptools.unmix](i.pysptools.unmix.html), [i.variance.opencl](i.variance.opencl.html), [r.what](r.what.html), [r3.to.rast](r3.to.rast.html), [r3.what](r3.what.html), [m.proj](m.proj.html)*

## AUTHOR

Spectral Feature Extraction and Interpretation Engine

<!-- source: i.hyper.endmembers.md -->

# i.hyper.endmembers

## NAME

*i.hyper.endmembers* - Extract spectral endmembers from a hyperspectral 3D
raster (PPI, N-FINDR, FIPPI, ATGP), optionally map their abundances, and
optionally identify each one against the shared *i.hyper.lib_\** spectral
library.

## SYNOPSIS

**i.hyper.endmembers**
**input**=*name* [**output**=*name*] [**output_file**=*name*]
[**output_format**=*string*] [**abundance_prefix**=*string*]
**n_endmembers**=*value* [**extraction_method**=*string*]
[**unmixing_method**=*string*] [**maxit**=*value*]
[**ppi_skewers**=*value*] [**random_seed**=*value*]
[**sample_size**=*value*]
[**min_wavelength**=*value*] [**max_wavelength**=*value*]
[**max_invalid_fraction**=*value*] [**reflectance_scale**=*value*]
[**homogeneity**=*name*] [**wavelength_unit**=*string*]
[**spec_library**=*string*] [**spec_server**=*string*]
[**spec_source_database**=*string*[,*string*,...]]
[**spec_category**=*string*[,*string*,...]]
[**spec_dataset_id**=*string*[,*string*,...]] [**spec_similarity_method**=*string*]
[**spec_min_overlap_bands**=*value*] [**spec_min_overlap_fraction**=*value*]
[**spec_top_n**=*value*] [**plot_dir**=*string*]
[**-n**] [**-b**] [**-l**] [**-i**] [**-p**] [**-w**]

## DESCRIPTION

*i.hyper.endmembers* identifies the most spectrally "pure"/extreme pixels
(endmembers) in a hyperspectral 3D raster cube -- the classic first step of
a linear spectral unmixing workflow -- and reports their locations and
spectra. Unlike *i.pysptools.unmix*, which works on a 2D imagery group,
this module reads directly from a GRASS 3D raster (as produced by
*i.hyper.import*), and follows the same band-metadata and region-handling
conventions as the rest of the `i.hyper.*` family.

Endmember extraction needs the whole scene loaded at once (unlike
per-pixel classification, it searches for extremes across the full image),
so processing is not chunked; keep the computational region to your actual
area of interest, or sample it with **sample_size** (below).

### Extraction methods

- **ATGP** (Automatic Target Generation Process): starts from the
  pixel with maximum spectral norm, then repeatedly picks the pixel with
  the largest residual after projecting out the subspace spanned by the
  endmembers already found. Fast and deterministic.
- **NFINDR** (default): reduces the cube to *p*-1 dimensions via PCA
  (*p* = n_endmembers) and iteratively swaps candidate endmembers to
  maximize the volume of the simplex they form -- the classic algorithm.
  Initialized from ATGP by default (`-n` to use a random start instead).
- **FIPPI**: a Fast Iterative Pixel Purity Index, in the spirit of Chang &
  Plaza (2006) -- alternates between projecting the cube onto random and
  endmember-derived skewer directions and refining the candidate set until
  it stops changing.
- **PPI** (Pixel Purity Index): projects every pixel onto many random
  directions in band space and scores each pixel by how often it lands at
  a projection extremum. The only method that can extract more endmembers
  than there are bands.

PPI and FIPPI runtime scales with **ppi_skewers** and the number of valid
pixels. Lower **ppi_skewers** for a quicker, less statistically robust
estimate. (This is dominated by dense matrix multiplication, so it also
benefits substantially from an optimized BLAS -- e.g. OpenBLAS rather than
the plain reference BLAS some distributions ship by default.)

### Outputs

- **output**: a point vector map, one point per endmember, with one
  attribute column per band named after its central wavelength (e.g.
  `wl_2265_19`), holding that endmember's reflectance at that band.
- **output_file**: the same spectra as CSV or JSON (**output_format**).
  The first two fields are the endmember's native projected X,Y by
  default, or longitude/latitude (WGS84) if **-l** is given -- reprojected
  via `m.proj`, so this works from any source CRS, not just geographic
  locations.
- **abundance_prefix**: if given, also unmixes the *whole* scene against
  the extracted endmembers (**unmixing_method**) and writes one abundance
  raster per endmember (`<prefix>_1`, `<prefix>_2`, ...).

At least one of **output** / **output_file** is required.

### Unmixing methods

- **UCLS**: unconstrained least squares (fastest, no constraints).
- **NNLS**: non-negativity-constrained least squares.
- **FCLS** (default): fully constrained (non-negative *and* sums to one),
  via the standard trick of augmenting the system with a large-weight row
  enforcing the sum-to-one constraint and solving as NNLS (Heinz & Chang,
  2001) -- gives an exact-constraint result without needing a general QP
  solver such as cvxopt.

### Band metadata and compatibility

Band wavelength/FWHM/validity metadata is read the same way as
*i.hyper.spectroscopy*: from `i.hyper.import`'s `grid3/<map>/hyper.json`
sidecar if present, else `r3.info -h` history, else per-band `r.support`
metadata. Use **-b** to restrict processing to bands marked valid (`valid=1`)
in that metadata, and **min_wavelength**/**max_wavelength** to restrict to a
spectral sub-range (e.g. to exclude noisy detector edges or strong water-
vapor absorption windows), consistent with *i.hyper.geology*'s convention.

### Automatic exclusion of out-of-range bands (max_invalid_fraction)

`-b`/**min_wavelength**/**max_wavelength** rely on the cube's own
metadata (or the caller) already knowing which bands are unreliable.
That is not always true: a real EMIT scene's per-band `valid=1` metadata
did not flag two bands at ~1357nm and ~1417nm (classic strong
water-vapor-absorption wavelengths) even though 61.7% and 28.1% of valid
pixels there held a physically impossible out-of-range (outside 0.0-1.0)
reflectance value -- a sensor/atmospheric-correction artifact, not a
measurement.

This matters more for extraction than it might seem: ATGP starts from
the pixel with the single largest spectral vector norm, and N-FINDR/PPI/
FIPPI all likewise select or refine endmembers by norm or simplex volume.
An out-of-range value in even one band inflates that pixel's norm and
can change which pixel looks most "extreme" -- and because endmember
algorithms specifically hunt for rare/extreme pixels, even a
low-frequency artifact (one real case found here: just 0.14% of pixels
in a third band) is disproportionately likely to land on exactly the
pixels selected as endmembers, not average out harmlessly. Verified
directly on this scene: excluding the two worst bands changed 2 of 6
ATGP-selected pixels, including the very first (max-norm) pick.

**max_invalid_fraction** (default 0.0) guards against this independent
of `-b`/wavelength range/upstream metadata: after loading the cube, any
band where more than this fraction of valid pixels has a value outside
0.0-1.0 is excluded entirely -- from extraction, identification, and
plotting -- with a warning naming the wavelength and the fraction
affected. The default of 0 (exclude on even a single contaminated pixel)
is deliberately strict, for the reason above; raise it (e.g. to 0.01) if
your sensor is known to have harmless, genuinely sparse per-pixel noise
unrelated to a systematic band-level artifact. Set to 1.0 to disable
entirely.

### Storage scale (reflectance_scale)

Every 0.0-1.0 test in this module -- **max_invalid_fraction** above, and the
identification query sent to *i.hyper.speclookup*, which drops any value
outside that range -- assumes the cube holds reflectance as a fraction.
Surface-reflectance products commonly ship scaled by 1000 or 10000 instead.
Extraction itself does not care, since a common factor cancels out of every
norm and simplex volume, but those two tests do: against a cube stored x10000
*every band* looks entirely out of range and the module stops with "All bands
were excluded by max_invalid_fraction".

**reflectance_scale** (default 0) is the divisor that converts stored values
to reflectance. At 0 it is detected from the cube's own value range and
reported, using the same detector and the same thresholds as
*i.hyper.spectroscopy*'s option of the same name, so one cube resolves to the
same scale in both modules. Give it explicitly to override a wrong detection.

### Sampling instead of the whole region (sample_size)

By default the module loads every pixel of the computational region. It does
that with *r3.to.rast*, one 2D raster per band, which reads the whole scene
once per band. Measured on the expeSiteAlpha Pourrieres drone mosaic (8471x7284x408):
a single band slice takes 10-15 s, and loading the cube through all 408 of
them took 1 h 24 min -- at a 0.3 m region, already decimated tenfold,
because at the native 0.03 m grid the loaded cube would be 61.7 M pixels x
408 bands, about 100 GB as float32.

**sample_size**=*n* instead reads *n* randomly chosen whole spectra with
*r3.what*, which fetches only the voxels asked for, with no per-band pass
over the scene and memory of only *n* x bands x 4 bytes. On the same cube,
50000 sampled spectra at native 0.03 m took 367 s, against the 1 h 24 min
that loading the same cube took at a tenth of that resolution, and the whole
run -- sampling, N-FINDR for 20 endmembers and 20 identification queries --
took 6 min 12 s. The sampled cells are drawn without replacement from the
region's own cell grid and depend on **random_seed**, so a run is
reproducible; coordinates and spectra of the
selected endmembers are identical to what the whole-region path reports for
the same pixel.

The cost is set by the cube's tile geometry, not by the band count. That
mosaic is tiled 31x26x10 FCELL, so one 408-band spectrum spans 41 tiles and
pulls about 1.3 MB to deliver 408 values. Scattered points share almost no
tiles -- 50000 points over 61.7 M pixels is one per 1234, where a tile column
covers 806 -- so the per-point cost is flat in the sample size and the reads
add up to several times the size of the cube. Measured on this cube:

```text
5000 points scattered over the scene   39.0 s   7.80 ms/point
5000 points inside one 300x300 block    2.8 s   0.57 ms/point
```

Locality is therefore worth a factor of 14, and a sample restricted to a
smaller region costs far less per spectrum than a sample spread over a large
one. Enlarging the raster3d tile cache
(`RASTER3D_DEFAULT_CACHE_SIZE`/`RASTER3D_MAX_CACHE_SIZE`) does not help the
scattered case, where the misses are compulsory rather than capacity
misses: it measured slightly *slower* (45.5 s against 39.0 s), while on the
clustered case it gave 1.5 s against 2.8 s.

What a sample costs is coverage, not accuracy. Endmember extraction hunts
for the few most extreme spectra in the scene, so a material covering a
thousandth of the region has about a 1 in 1000 chance per sampled pixel of
being seen at all: if a known material is missing from the result, raise
**sample_size** rather than lowering it. Sampling is refused together with
**abundance_prefix**, since unmixing writes an abundance for every pixel of
the region and so needs the whole cube.

A sample whose size reaches the region's pixel count degenerates to querying
every pixel one by one, which is slower than the whole-region path; the
module warns and carries on.

### Cross-checking purity against local variability (homogeneity)

Extraction finds the most *extreme* spectra in the scene, which is not the
same as the most *pure*. A pixel straddling two materials, or sitting on a
shadow edge, is extreme in exactly the way N-FINDR and ATGP reward, and the
spectrum it yields is a mixture no library will match well.

**homogeneity**=*raster* samples a 2D raster of local spectral variability
at each selected pixel and attaches the value to every output as a
`homogeneity` column (vector) or field (CSV/JSON), reporting it alongside
the raster's own region mean:

```text
Local variability from <mosaic_sam5> (region mean 0.305):
Endmember 1: homogeneity=0.012 (0.04x region mean)
Endmember 2: homogeneity=0.596 (1.95x region mean)
```

An endmember well below the region mean sits in a uniform neighbourhood and
its spectrum is a plausible pure material; one well above it should be
treated as a mixture or an edge, whatever its library match says.

Any 2D raster is accepted and the value is attached exactly as stored: this
module does not know which way round the given measure runs. A variance,
standard deviation or mean-SAM map from *i.variance.opencl* measures
variability, so there the *low* values mark the homogeneous pixels, as in
the example above. A null at an endmember location is reported as null and
written as an empty field, never as zero. The raster is checked to exist
before the cube is read, so a typo costs nothing.

### Identification against the shared spectral library (-i)

**-i** identifies every extracted endmember against the shared local
spectral library built by *i.hyper.lib_ecosis*/*i.hyper.lib_usgs*/
*i.hyper.lib_relab*, by calling *i.hyper.speclookup* directly -- one real
GRASS module invocation covering all endmembers at once (each endmember
becomes one query row in a temporary CSV, and *i.hyper.speclookup* already
ranks one result set per row), not a reimplementation of its matching
logic. This is the natural second step after extraction: N-FINDR/ATGP/PPI/
FIPPI tell you *where* the spectrally distinct materials in a scene are;
**-i** gives each one a candidate real-world identity.

Before being written to that query CSV, each endmember's own values are
checked against the physical reflectance range: any value outside
0.0-1.0 (e.g. a water-vapor-absorption-band retrieval artifact -- the
same kind of spike the plot's fixed y-axis clips from view) is left blank
in that row rather than passed through as-is or written as a literal
`nan`. A blank CSV cell is skipped cleanly by *i.hyper.speclookup*'s own
reader (`float('')` raises, same as any other unparseable value), simply
dropping that one band from that endmember's query -- whereas writing
the literal text `nan` would not be caught (Python's `float()` parses the
strings `"nan"`/`"inf"` successfully instead of raising, the same pitfall
already fixed in the harvesters' own ingestion), and passing the raw
out-of-range value through uncorrected would silently distort the SAM/
correlation/Euclidean computation for every candidate compared against
that endmember. This is not a cosmetic fix: on a real EMIT scene, a
handful of such artifact values changed which library record several
endmembers matched best, in one case improving the best match from
`sam=55.7` (a poor fit) to `sam=9.4` (a much better one) once the
corrupting values were excluded from the comparison.

- **spec_server=**: identify against a spectral index server (e.g.
  `http://127.0.0.1:8977`) instead of scanning a local **spec_library=**
  tree, passed straight through to *i.hyper.speclookup* **server=**. The
  server holds the whole library resident as one normalised matrix and
  answers an exact search, so identification costs milliseconds per
  endmember whatever the library's size -- which is what makes a
  quarter-million-record library usable here at all. **spec_server=** and
  **spec_library=** are alternatives: giving both warns and uses the
  server, rather than leaving it ambiguous which one answered. Note that
  the served index carries each record's identity but not its own
  spectrum, so **-p** plots the extracted endmembers without the matched
  reference overplotted.
- **spec_source_database=**, **spec_dataset_id=**: narrow the search (e.g.
  to `usgs_splib07`'s mineral chapters for a geology scene, or `relab`'s
  `Rock`/`Mineral` categories) -- the same filters *i.hyper.speclookup*
  itself takes, and for the same reason: matching against the full
  ~266,000-record library takes minutes, matching against one relevant
  source/category takes seconds. With **spec_server=** the filters cost
  nothing either way, so they serve to express what the scene can
  plausibly contain rather than to save time.
- **spec_category=**: restrict identification to specific material
  categories (`mineral`, `soil`, `rock`, `vegetation`, `water`,
  `snow_ice`, `man_made`, `organic_compound`, `mixture`, `other`). Needs
  **spec_server=**, since only the served index carries one normalised
  category per record.
- **spec_similarity_method=** (default `sam`, matching
  *i.hyper.speclookup*'s own default): Spectral Angle Mapper is usually
  the right choice here specifically because it is insensitive to a
  uniform brightness/albedo offset between a real scene endmember (subject
  to atmospheric and BRDF effects) and a clean lab/field reference
  spectrum.
- **spec_top_n=** (default 3): only the single best match is attached to
  the output, but requesting more than one candidate lets a **confidence
  margin** to the runner-up be computed -- a small margin means the top
  match was only narrowly better than the next-best candidate (e.g. two
  visually similar minerals), a large margin means it was a clear winner.
- **spec_min_overlap_bands=** (default 5, absolute) and
  **spec_min_overlap_fraction=** (default 0.55, relative to the cube's
  own band count): both must be satisfied for a candidate to be
  considered at all. This matters more than it might look: some USGS
  NIC4/Nicolet mineral records are only measured from ~2400nm onward, so
  against a typical ~250-band VNIR/SWIR cube they only overlap in a
  narrow sliver of a dozen or so bands at the very edge of the range --
  technically above the old bands-only default of 5, but far too little
  evidence to trust a mineral identification from. The 0.55 default
  requires a clear majority (more than half) of the cube's bands to
  actually overlap before a match is trusted, rather than reporting a
  low-confidence match as if it were a strong one.

Each identified endmember is labeled with the best match's **source
database**, **dataset**, **record ID**, **title**, **organization**, the
**similarity score** (accuracy) and **number of overlapping bands** used
to compute it, and the **confidence margin** to the runner-up (precision)
-- attached to the vector map's attribute table (`match_source`,
`match_dataset`, `match_record`, `match_title`, `match_organization`,
`match_score`, `match_overlap_bands`, `match_margin`) and, more fully, to
**output_file** (the same fields plus `match_method` and the matched
record's complete `match_extra_metadata` JSON -- mineral/plant name,
formula, collection locality, and everything else the source harvester
captured). An endmember with no library candidate above
**spec_min_overlap_bands** gets a blank/null match rather than a
fabricated one.

### Plotting (-p / -w)

**-p** renders **two** separate PNGs, deliberately not one crowded overlay:

1. **Extracted endmember spectra**: every endmember's own spectrum
   together, each a distinct color, numbered both in the legend and
   directly at the end of its curve (so individual endmembers can be told
   apart at a glance without hunting through the legend on a busy plot).
2. **Identified reference spectra**: (only written if **-i** was also
   given and at least one match was found) every identified library
   match's own spectrum together, using the *same* color/number as its
   endmember in graph 1 -- each legend entry gives the match's full
   identity (title, record ID, source database), its similarity score,
   and the number of overlapping bands the score was computed from. A
   numeric score alone is not enough to trust an identification; seeing
   the actual reference spectrum's shape (and how many bands really
   overlapped) is what graph 2 is for.

Both axes are fixed the same way in both plots: the y-axis to 0.0-1.0
(the physical range of a reflectance value -- any excursion in the
underlying data, e.g. a water-vapor-absorption-band retrieval artifact,
is a known data-quality issue and is simply clipped from view rather than
rescaling the whole plot), and the x-axis to the endmember's own
wavelength range, even when a matched library record natively covers a
much wider one -- e.g. a Nicolet FTIR reference extending to 200,000+ nm
would otherwise squeeze the whole comparison into an unreadable sliver.

Both PNGs are written to **plot_dir** (default: the current GRASS
location's own directory, `$GISDBASE/$LOCATION_NAME/` -- so they land
alongside whatever project the input raster belongs to without needing to
specify one explicitly), named entirely by the module itself -- there is
no option to set the filenames individually, only the directory:
`<output>_spectra.png` and `<output>_reference_spectra.png` (or
`<input>_endmembers_spectra.png`/`<input>_endmembers_reference_spectra.png`
if no vector **output** was requested). Add **-w** to also open both in
an interactive window (needs a display; the files are still written
either way). **-p** alone (without **output**/**output_file**) is a
valid, plot-only invocation.

## NOTES

Column/field names are derived from each band's central wavelength, in
**wavelength_unit** (nm by default), sanitized into valid SQL identifiers
(e.g. `2265.19` nm becomes `wl_2265_19`).

Endmember coordinates are cell centers of whichever pixel was selected,
computed directly from the active computational region -- they are exact
regardless of the region's resolution or extent relative to the raster's
native footprint.

## EXAMPLES

The examples below use an EMIT scene imported with *i.hyper.import* into
its own location, `emit_slovakia` (raster_3d map `emit_20240730`, 244
bands, `hyper.json` sidecar metadata). Its native footprint covers nearly
all of Slovakia (1727 x 2746 pixels, north=49.10 south=48.17 east=20.53
west=19.04) -- endmember extraction needs the whole active region loaded
into memory at once (see above), so the *first* step in any real session
is always to restrict the region to the actual area of interest, not run
against the full native extent:

```sh
g.region n=48.70 s=48.60 e=19.80 w=19.70 res=0:00:01.952037
g.region -g
```

```text
projection=3
zone=0
n=48.7
s=48.6
w=19.7
e=19.8
nsres=0.000543478260869573
ewres=0.000543478260869573
rows=184
cols=184
cells=33856
```

### Example 1: N-FINDR (default), vector map + CSV with longitude/latitude

```sh
i.hyper.endmembers input=emit_20240730 output=slovakia_endmembers \
    output_file=slovakia_endmembers.csv -l n_endmembers=6 \
    extraction_method=NFINDR
```

```text
Extracting 244 bands (184x184 pixels)…
Extracting 6 endmembers using NFINDR…
Writing endmember vector map → slovakia_endmembers…
Writing endmember spectra (csv) → slovakia_endmembers.csv…
Done: 6 endmember(s) extracted with NFINDR.
```

The vector map has one point per endmember and one attribute column per
band, named by its central wavelength:

```sh
v.info -c map=slovakia_endmembers
```

```text
INTEGER|cat
DOUBLE PRECISION|x
DOUBLE PRECISION|y
DOUBLE PRECISION|wl_381_0056
DOUBLE PRECISION|wl_388_4092
DOUBLE PRECISION|wl_395_8158
...
```

And the CSV (`-l` puts longitude/latitude first, reprojected via `m.proj`
from this location's native CRS -- here already geographic, so the values
are unchanged, but the same flag reprojects correctly from a projected/UTM
location too):

```text
lon,lat,wl_381_0056,wl_388_4092,wl_395_8158,wl_403_2254,...
19.70027174,48.62038043,0.00179211446,0.00183079974,0.00186951912,0.00190832582,...
```

### Example 2: PPI + FCLS abundance mapping over the whole region

```sh
i.hyper.endmembers input=emit_20240730 output=slovakia_ppi \
    n_endmembers=5 extraction_method=PPI \
    abundance_prefix=slovakia_abund unmixing_method=FCLS random_seed=42
```

```text
Extracting 244 bands (184x184 pixels)…
Extracting 5 endmembers using PPI…
Writing endmember vector map → slovakia_ppi…
Unmixing abundances using FCLS…
Done: 5 endmember(s) extracted with PPI.
```

This writes `slovakia_abund_1` .. `slovakia_abund_5`, one abundance raster
per endmember, each valued 0-1 and summing to 1 across the five rasters at
every pixel (FCLS's non-negativity + sum-to-one constraints):

```sh
r.univar map=slovakia_abund_1 -g
```

```text
n=33856
min=0
max=1
mean=0.0485496587901701
```

### Example 3: restrict to valid bands in a wavelength range, export JSON

```sh
i.hyper.endmembers input=emit_20240730 output=slovakia_endmembers_b \
    output_file=slovakia_endmembers.json output_format=json \
    n_endmembers=8 extraction_method=ATGP \
    -b min_wavelength=450 max_wavelength=2400
```

```text
Extracting 221 bands (184x184 pixels)…
Extracting 8 endmembers using ATGP…
Writing endmember vector map → slovakia_endmembers_b…
Writing endmember spectra (json) → slovakia_endmembers.json…
Done: 8 endmember(s) extracted with ATGP.
```

221 of the cube's 244 bands fall in the requested 450-2400nm range; no
`-l` here, so the JSON's first two fields are the native projected X,Y
(this location happens to be geographic, so numerically these look like
lon/lat too, but for a projected/UTM location they would not be):

```json
[
  {
    "x": 19.78233695652174,
    "y": 48.674728260869564,
    "wl_455_1703": 0.0431,
    "wl_462_5989": 0.0448,
    ...
  },
  ...
]
```

### Example 4: identify each endmember against the shared spectral library

```sh
i.hyper.endmembers input=emit_20240730 output=slovakia_endmembers_id \
    output_file=slovakia_endmembers_id.csv -l -i n_endmembers=6 \
    extraction_method=NFINDR spec_source_database=usgs_splib07 \
    spec_dataset_id=ChapterV_Vegetation,ChapterM_Minerals,ChapterS_SoilsAndMixtures
```

```text
Extracting 244 bands (184x184 pixels)…
Extracting 6 endmembers using NFINDR…
Identifying endmembers against the shared spectral library (i.hyper.speclookup)…
Identified 6 of 6 endmember(s) (method=sam).
Endmember 1: Vegetation (splib07a_LeafySpurge_Spurge-A2-Jun98_ASDFRa_AREF, usgs_splib07) -- sam=5.18419, margin=0.02959 (240 overlapping bands)
Endmember 2: Vegetation (splib07a_Marsh_SCAM50%..._CRMS121v32_ASDFRa_AREF, usgs_splib07) -- sam=3.71498, margin=0.2749 (234 overlapping bands)
Endmember 3: Vegetation (splib07a_LeafySpurge_Spurge-A1-Oct97_ASDFRa_AREF, usgs_splib07) -- sam=3.4407, margin=0.03746 (240 overlapping bands)
Endmember 4: Vegetation (splib07a_Marsh_SCAM50%..._CRMS121v32_ASDFRa_AREF, usgs_splib07) -- sam=1.37321, margin=0.1085 (234 overlapping bands)
Endmember 5: Vegetation (splib07a_Oak_QUDU_CA01-QUDU-1_bush_1_ASDFRa_AREF, usgs_splib07) -- sam=1.7603, margin=0.1107 (236 overlapping bands)
Endmember 6: Vegetation (splib07a_Grass-Smoothbrome_YNP-SB-1_AVIRISb_RTGC, usgs_splib07) -- sam=3.79253, margin=0.2401 (237 overlapping bands)
Writing endmember vector map → slovakia_endmembers_id…
Writing endmember spectra (csv) → slovakia_endmembers_id.csv…
Done: 6 endmember(s) extracted with NFINDR.
```

Genuinely sensible for this Slovakia forest scene: every endmember matches
best against USGS's Vegetation chapter, not Minerals or Soils, despite all
three being searched. The vector map's attribute table carries the
identity and confidence fields directly:

```sh
v.db.select map=slovakia_endmembers_id columns=cat,match_title,match_record,match_score,match_overlap_bands,match_margin
```

```text
cat|match_title|match_record|match_score|match_overlap_bands|match_margin
1|Vegetation|splib07a_LeafySpurge_Spurge-A2-Jun98_ASDFRa_AREF|5.184195|240|0.029587
2|Vegetation|splib07a_Marsh_SCAM50%..._CRMS121v32_ASDFRa_AREF|3.714981|234|0.274929
...
```

and the CSV additionally carries the full `match_extra_metadata` for the
top match, e.g. for endmember 1:

```text
{"documentation_format": "PLANT", "sample_id": "Spurge-A2-Jun98",
 "plant_type": "Invasive herbaceous perennial weed", "plant": "Leafy spurge",
 "latin_name": "Euphorbia esula L.", "collection_locality": "Golden, Colorado", ...}
```

### Example 5: identify and plot, on a real EMIT scene (emit_dubai)

Using the `emit_dubai` project's own `AlMarwanProjectSite` saved region
and its `emit_20260623` cube (255 bands):

```sh
g.region region=AlMarwanProjectSite
i.hyper.endmembers input=emit_20260623 output=dubai_endmembers \
    -i -p -b n_endmembers=6 extraction_method=NFINDR \
    spec_source_database=usgs_splib07
```

```text
Extracting 255 bands (350x706 pixels)…
WARNING: Excluding band at 1357.2nm from endmember extraction: 61.7% of
         valid pixels have an out-of-range (outside 0.0-1.0) reflectance
         value (max_invalid_fraction=0).
WARNING: Excluding band at 1416.8nm from endmember extraction: 28.1% of
         valid pixels have an out-of-range (outside 0.0-1.0) reflectance
         value (max_invalid_fraction=0).
WARNING: Excluding band at 1439.1nm from endmember extraction: 0.1% of
         valid pixels have an out-of-range (outside 0.0-1.0) reflectance
         value (max_invalid_fraction=0).
Extracting 6 endmembers using NFINDR…
Identifying endmembers against the shared spectral library (i.hyper.speclookup)…
Identified 6 of 6 endmember(s) (method=sam).
Endmember 1: Vegetation (splib07a_Rangeland_L02-045_S01%_G04%_ASDFRa_AREF, usgs_splib07) -- sam=4.0643, margin=0.06403 (247 overlapping bands)
Endmember 2: Organic Compounds (splib07a_Xanthine_SA-X0626_90K_NIC4aa_RREF, usgs_splib07) -- sam=11.6209, margin=0.5861 (152 overlapping bands)
Endmember 3: Liquids (splib07a_Water+Montmor_SWy-2+5.01g-l_ASDFRa_AREF, usgs_splib07) -- sam=12.8549, margin=3.96 (252 overlapping bands)
Endmember 4: Vegetation (splib07a_Marsh_sediment_DWV3-0511_dry_ASDFRa_AREF, usgs_splib07) -- sam=5.36816, margin=0.4425 (242 overlapping bands)
Endmember 5: Organic Compounds (splib07a_Peptidogylcan_SA-69554_ASDFRa_AREF, usgs_splib07) -- sam=5.96867, margin=0.3165 (252 overlapping bands)
Endmember 6: Minerals (splib07a_Vesuvianite_HS446.1B_Idocras_ASDFRa_AREF, usgs_splib07) -- sam=2.86591, margin=0.01122 (252 overlapping bands)
Wrote endmember spectra plot → /home/yann/grassdata/emit_dubai/dubai_endmembers_spectra.png
Wrote reference spectra plot → /home/yann/grassdata/emit_dubai/dubai_endmembers_reference_spectra.png
Writing endmember vector map → dubai_endmembers…
Done: 6 endmember(s) extracted with NFINDR.
```

No **output_file**/**plot_dir** given here, so both PNGs land in the
project's own directory automatically
(`$GISDBASE/$LOCATION_NAME/` = `~/grassdata/emit_dubai/`), named entirely
by the module from the vector output name. `dubai_endmembers_spectra.png`
shows the six extracted endmembers together, numbered;
`dubai_endmembers_reference_spectra.png` shows their six identified USGS
matches together, same numbers/colors, each labeled with its full
identity and score.

This run also demonstrates why **max_invalid_fraction**'s strict default
(0) matters at the *extraction* stage, not just identification: with the
two worst contaminated bands (and one marginal one, at just 0.14% of
pixels) excluded before ATGP/N-FINDR ever run, different pixels get
selected as endmembers than in an earlier run where those bands were left
in -- confirmed directly by comparing the raw ATGP pixel indices with and
without the bands excluded (2 of 6 changed, including the very first
max-norm pick). The endmember spectra plot is also visibly cleaner: no
more multiple-hundred-percent reflectance spike near 1350-1450nm, since
the pixels now selected were never chosen partly *because of* that
artifact in the first place.

### Example 6: sample a large drone cube instead of loading it

The expeSiteAlpha Pourrieres mosaic is 8471x7284x408 at 0.03 m; the whole-region path
measured 1 h 24 min of band extraction even at a decimated 0.3 m region, and
would need about 100 GB of memory at the native one. Sampling 50000 whole
spectra reads the same cube at full resolution in 367 s:

```sh
g.region raster_3d=mosaic_final
i.hyper.endmembers input=mosaic_final output=expeSiteAlpha_endmembers \
    output_file=expeSiteAlpha_endmembers.csv n_endmembers=20 \
    extraction_method=NFINDR sample_size=50000 random_seed=42 \
    max_invalid_fraction=0.005 reflectance_scale=10000 \
    spec_server=http://127.0.0.1:8977 spec_top_n=5 -i -b
```

```text
Sampling 50000 random pixels of 7284x8471 (408 bands)...
Sampled 27752 valid of 50000 queried pixels (408 bands).
Reflectance scale detected: 10000 (stored value / 10000 = reflectance)
WARNING: Dropping 238 of 27752 valid pixels that are null in at least one
         band: the extraction algorithms cannot take a null. Bands with the
         most nulls: 1252.3nm (0.33%), 1247.2nm (0.33%), 1257.4nm (0.33%)
Extracting 20 endmembers using NFINDR...
Identified 20 of 20 endmember(s) (method=sam).
```

About 41% of that mosaic's bounding box is nodata, which is why 50000
queried pixels yield 27752 spectra. The run took 6 min 12 s in total, of
which 367 s was the sampling itself.

Spatial variability from *i.variance.opencl* cross-checks the result, fed
straight into **homogeneity** so that each endmember carries it:

```sh
i.variance.opencl input_3d=mosaic_final method=sam_mean size=5 \
    output=mosaic_sam5
i.hyper.endmembers input=mosaic_final output=expeSiteAlpha_endmembers \
    n_endmembers=20 sample_size=50000 random_seed=42 \
    reflectance_scale=10000 homogeneity=mosaic_sam5
```

An endmember whose `homogeneity` is far above the region mean sits in a
heterogeneous neighbourhood and is a mixed pixel or an edge, not a pure
material.

## SEE ALSO

*[i.hyper.speclookup](i.hyper.speclookup.md),
[i.hyper.lib_ecosis](i.hyper.lib_ecosis.md), [i.hyper.lib_usgs](i.hyper.lib_usgs.md),
[i.hyper.lib_relab](i.hyper.lib_relab.md),
[i.hyper.spectroscopy](i.hyper.spectroscopy.md), [i.hyper.import](i.hyper.import.md),
[i.hyper.geology](i.hyper.geology.md), [i.pysptools.unmix](i.pysptools.unmix.md),
[i.variance.opencl](i.variance.opencl.md),
[r.what](r.what.md), [r3.to.rast](r3.to.rast.md), [r3.what](r3.what.md),
[m.proj](m.proj.md)*

## AUTHOR

Spectral Feature Extraction and Interpretation Engine

