<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.spec.library*** - Planetary spectral library search — rank mineral matches by SAM angle.  
Compares a query spectrum (from a CSV file or extracted as the mean of a GRASS raster group over the current region) against a spectral library directory. Each library entry is a 2-column CSV (wavelength_um, reflectance). Reports top-N matches ranked by Spectral Angle Mapper (SAM) distance. The built-in fallback library contains 28 key planetary minerals extracted from USGS splib07a (olivine, pyroxene, plagioclase, phyllosilicates, carbonates, sulfates, iron oxides, opal).

## KEYWORDS

[Planetary](Planetary.html), [Spectral & Mineral Mapping](topic_Spectral_&_Mineral_Mapping.html), [spectral library](keywords.html#spectral%20library), [SAM](keywords.html#SAM), [mineral identification](keywords.html#mineral%20identification)

## SYNOPSIS

<div id="name">

**p.spec.library**  

</div>

**p.spec.library --help**  

<div id="synopsis">

**p.spec.library** \[-**v**\] \[**spectrum**=*string*\] \[**group**=*name*\] \[**wavelengths**=*string*\] \[**library**=*string*\] \[**top**=*integer*\] \[**output**=*string*\] \[**max_angle**=*float*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-v**  
Verbose: print each library file considered (including skipped)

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

**spectrum**=*string*  
Input spectrum CSV file (two columns: wavelength_um, reflectance)

Mutually exclusive with group=. One row per band. Lines starting with \# are ignored.

**group**=*name*  
GRASS imagery group to extract mean spectrum from

The mean value per band over the current region is used. Requires wavelengths= to map bands to wavelengths.

**wavelengths**=*string*  
CSV file with per-band wavelengths in µm (one value per line, for group= mode)

**library**=*string*  
Path to library directory of 2-column CSVs (wavelength_um, reflectance)

If not given, uses the built-in planetary library (28 mineral spectra from USGS splib07a). A RELAB or USGS splib07a directory can also be given directly; see notes.

**top**=*integer*  
Number of top matches to report (ranked by SAM angle, ascending)

Default: *10*

**output**=*string*  
Output CSV file for the ranked match table (if not given, prints to stdout)

**max_angle**=*float*  
Maximum SAM angle in radians to include in results (default π/2 = no filter)

Default: *1.5708*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#built-in-library-contents" class="toc">Built-in library contents</a>
  - <a href="#sam-angle" class="toc">SAM angle</a>
  - <a href="#using-an-external-relab-or-usgs-splib07a-library" class="toc">Using an external RELAB or USGS splib07a library</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.spec.library* compares a query spectrum against a directory of 2-column wavelength/reflectance CSVs and reports the top-N closest matches ranked by **Spectral Angle Mapper (SAM)** distance.

The query spectrum can be:

- a CSV file (`spectrum=`) — two columns: `wavelength_um,reflectance`; lines starting with `#` are treated as comments and ignored.
- the mean spectrum of a GRASS imagery group over the current region (`group=` + optional `wavelengths=`); the mean of each band raster is extracted via `r.univar`.

The library is any directory of 2-column CSV files (`library=`). The **built-in planetary library** (28 spectra from USGS splib07a; no external download required) is used by default.

### <span id="built-in-library-contents">Built-in library contents</span>

| Class                     | Spectra                                                                                         |
|---------------------------|-------------------------------------------------------------------------------------------------|
| Olivine                   | Fo89, Fo51, Fo29, Fo11 (compositional series)                                                   |
| Low-Ca pyroxene           | Enstatite, Bronzite                                                                             |
| High-Ca pyroxene          | Augite, Diopside                                                                                |
| Plagioclase               | Anorthite, Albite                                                                               |
| Smectite / phyllosilicate | Nontronite, Montmorillonite, Saponite, Kaolinite, Serpentine, Chlorite, Illite, Muscovite, Talc |
| Secondary silicate        | Prehnite, Epidote                                                                               |
| Carbonate                 | Calcite                                                                                         |
| Sulfate                   | Gypsum, Jarosite (Na), Jarosite (K)                                                             |
| Iron oxide                | Hematite, Goethite                                                                              |
| Silica                    | Opal                                                                                            |

All BECK-instrument spectra cover 0.2–3.0 µm (≈ 460–478 valid channels); ASD-instrument spectra (serpentine, chlorite, goethite) cover 0.35–2.5 µm (2151 channels). Spectra are resampled to the query's wavelength grid via linear interpolation before SAM computation.

### <span id="sam-angle">SAM angle</span>

SAM is the arccosine of the normalised dot product of two spectral vectors:

<div class="code">

    SAM = acos(Σ aᵢbᵢ / (|a|·|b|))

</div>

It is invariant to multiplicative (albedo) scaling and gives distances in radians (0 = identical shape). Typical thresholds for mineralogic matching:

- 0.05 rad (≈ 2.9°) — high purity
- 0.10 rad (≈ 5.7°) — standard starting point
- 0.20 rad (≈ 11.5°) — high completeness / mixed surfaces

### <span id="using-an-external-relab-or-usgs-splib07a-library">Using an external RELAB or USGS splib07a library</span>

Point `library=` at any directory containing 2-column CSV files. You can convert USGS splib07a ASCII files with the included `make_speclib.py` script (edit the `SPLIB07` path variable at the top). RELAB files (3-column: wavelength, reflectance, stddev) need minor pre-processing — strip the first two header lines and drop the third column.

## <span id="parameters">PARAMETERS</span>

| Parameter      | Default  | Description                                                    |
|----------------|----------|----------------------------------------------------------------|
| `spectrum=`    |          | Query spectrum CSV (wavelength_um, reflectance)                |
| `group=`       |          | GRASS imagery group to extract mean spectrum from              |
| `wavelengths=` |          | Per-band wavelength CSV for `group=` mode (one value per line) |
| `library=`     | built-in | Directory of 2-column spectrum CSVs                            |
| `top=`         | 10       | Number of top matches to report                                |
| `output=`      |          | CSV file for the ranked match table (default: stdout)          |
| `max_angle=`   | π/2      | Maximum SAM angle in radians; larger matches are excluded      |
| `-v`           |          | Verbose: print all library entries considered                  |

## <span id="notes">NOTES</span>

- Library entries are sorted alphabetically before matching; the rank order among equal-angle entries is alphabetical.
- Wavelengths outside the library spectrum's range are treated as NaN and excluded from the dot product. This means a query with wavelengths extending beyond 2.5 µm will automatically use fewer bands when comparing against ASD-instrument library entries.
- For group= mode without `wavelengths=`, band indices (1, 2, 3…) are used as "wavelengths"; this makes SAM angles meaningless for cross-library comparison but still valid for intra-group unsupervised ordering. Always supply `wavelengths=` for meaningful results.

## <span id="examples">EXAMPLES</span>

Match a mean CRISM spectrum (extracted from the current region of an imported CRISM imagery group) against the built-in library:

<div class="code">

    p.spec.library group=crism_frt wavelengths=crism_wavelengths.csv top=5

</div>

Match a single-pixel spectrum CSV against the built-in library, save results:

<div class="code">

    p.spec.library spectrum=my_pixel.csv top=10 output=matches.csv

</div>

Match against a full USGS splib07a directory (requires local copy):

<div class="code">

    p.spec.library spectrum=my_pixel.csv \
        library=/path/to/splib07a_minerals_beck/ top=20

</div>

## <span id="see-also">SEE ALSO</span>

*p.spec.pca*, *p.spec.class*, *p.spectral.planet*, *p.mineral.indices*

## <span id="references">REFERENCES</span>

- Clark, R.N. et al. (2007). USGS Digital Spectral Library splib06a. USGS Data Series 231.
- Kokaly, R.F. et al. (2017). USGS Spectral Library Version 7. USGS Data Series 1035.
- Kruse, F.A. et al. (1993). The Spectral Image Processing System (SIPS). *Remote Sensing of Environment* 44:145–163.

## SOURCE CODE

Available at: [p.spec.library source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.spec.library) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.spec.library))

Latest change: Monday Jun 29 07:58:10 2026 in commit: f9624c1e20dc741c90888194b7ae881207092460

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
