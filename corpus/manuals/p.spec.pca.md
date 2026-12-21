<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.spec.pca*** - Principal Component Analysis of a multi-band planetary raster.  
Computes PCA via cyclic Jacobi eigendecomposition of the pixel covariance matrix (or correlation matrix with -s). Reads bands named input.1, input.2, ... and writes PC score rasters output.1, output.2, ... in descending variance order. Eigenvalues, cumulative variance explained, and eigenvectors are written to a CSV file.

## KEYWORDS

[Planetary](Planetary.html), [Spectral & Mineral Mapping](topic_Spectral_&_Mineral_Mapping.html), [PCA](keywords.html#PCA), [principal component analysis](keywords.html#principal%20component%20analysis), [hyperspectral](keywords.html#hyperspectral)

## SYNOPSIS

<div id="name">

**p.spec.pca**  

</div>

**p.spec.pca --help**  

<div id="synopsis">

**p.spec.pca** \[-**s**\] **input**=*string* **output**=*string* \[**ncomps**=*integer*\] \[**stats**=*string*\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-s**  
Standardise bands (correlation-matrix PCA): divide each band by its standard deviation before PCA. Recommended when bands span very different value ranges.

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

**input**=*string* **\[required\]**  
Base name of input band rasters (input.1, input.2, ...)

**output**=*string* **\[required\]**  
Base name for output PC score rasters (output.1, output.2, ...)

**ncomps**=*integer*  
Number of PC components to write (0 = all bands)

Default: *0*

**stats**=*string*  
Output CSV file for eigenvalues, variance explained, and eigenvectors

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#what-pca-does-in-planetary-spectroscopy" class="toc">What PCA does in planetary spectroscopy</a>
  - <a href="#covariance-vs-correlation-pca-(-s-flag)" class="toc">Covariance vs correlation PCA (<code>-s</code> flag)</a>
  - <a href="#eigenvalue-csv-(stats=)" class="toc">Eigenvalue CSV (<code>stats=</code>)</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.spec.pca* computes **Principal Component Analysis** (PCA) of a multi-band planetary raster. It reads bands named `input.1`, `input.2`, …, builds the per-pixel covariance (or correlation) matrix, performs an exact eigendecomposition via the cyclic Jacobi algorithm, and writes the requested number of PC score rasters in descending explained-variance order.

### <span id="what-pca-does-in-planetary-spectroscopy">What PCA does in planetary spectroscopy</span>

PCA rotates the band space so that PC-1 captures the most variance (often dominated by albedo / illumination), PC-2 captures the next independent source of variance (often a broad spectral slope), and higher PCs progressively isolate weaker, instrument-noise-free signal components (absorption features, compositional boundaries). Displaying PC-2/PC-3/PC-4 as a false-colour composite is the standard first step for highlighting mineralogic boundaries in CRISM, OMEGA, and M3 data.

### <span id="covariance-vs-correlation-pca-(-s-flag)">Covariance vs correlation PCA (`-s` flag)</span>

Without `-s` (default) the covariance matrix of the raw band values is used. This is appropriate when all bands are in the same physical unit and comparable range (e.g. CRISM I/F reflectance). With `-s` each band is first divided by its standard deviation (equivalent to using the correlation matrix). Use `-s` when bands span very different value ranges, such as when mixing VNIR and SWIR channels with different absolute radiance scales.

### <span id="eigenvalue-csv-(stats=)">Eigenvalue CSV (`stats=`)</span>

The output CSV contains one row per PC with columns:

- `PC`: PC number (1 = first, highest-variance)
- `eigenvalue`: variance of the data projected onto this PC
- `variance_pct`: percentage of total variance explained
- `cumulative_pct`: cumulative variance explained
- `evec_band1` … `evec_bandN`: eigenvector components (loadings)

The loadings show which input bands contribute most to each PC. A large positive or negative loading at a specific wavelength indicates that absorption feature drives that PC.

## <span id="notes">NOTES</span>

- All input pixels where **any** band is NULL are excluded from the covariance computation and set to NULL in all output PC rasters.
- The Jacobi algorithm converges to machine precision for any symmetric matrix; convergence is typically reached in ≤ 40 sweeps.
- For large cubes (\> 400 bands, e.g. CRISM 544 bands × 300 k pixels), the covariance accumulation pass takes on the order of 10–30 seconds. The eigendecomposition itself is fast (\< 5 s for 544 × 544).
- Setting `ncomps=` to a small number (e.g. 10) is recommended for visualisation; all bands are still used in the covariance computation.

## <span id="examples">EXAMPLES</span>

Basic PCA of a CRISM VNIR group (544 bands, default covariance):

<div class="code">

    p.spec.pca input=crism_frt0003bfb output=crism_pc \
        ncomps=10 stats=crism_pca_stats.csv

</div>

Display PC-2/PC-3/PC-4 as false colour (standard mineralogy composite):

<div class="code">

    d.rgb red=crism_pc.2 green=crism_pc.3 blue=crism_pc.4

</div>

Correlation-matrix PCA (standardised bands) for OMEGA with mixed channels:

<div class="code">

    p.spec.pca input=omega_orb100 output=omega_pc -s ncomps=6

</div>

## <span id="references">REFERENCES</span>

- Boardman, J.W. & Kruse, F.A. (1994). Automated spectral analysis: a geologic example using AVIRIS data, north Grapevine Mountains, Nevada. *Proc. ERIM Conf.*, 407–418.

- Pelkey, S.M. et al. (2007). CRISM multispectral summary products. *J. Geophys. Res.* 112:E08S14. doi:10.1029/2006JE002831.

- Golub, G.H. & Van Loan, C.F. (2013). *Matrix Computations*, 4th ed. Johns Hopkins Press. (Jacobi algorithm: §8.4.)

## <span id="see-also">SEE ALSO</span>

*p.spectral.planet*, *p.mineral.indices*, *p.spec.class*

## SOURCE CODE

Available at: [p.spec.pca source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.spec.pca) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.spec.pca))

Latest change: Monday Jun 29 07:53:32 2026 in commit: e8d8ca6e573e1a34bd2d71f7a33e35e8a7d01ce4

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
