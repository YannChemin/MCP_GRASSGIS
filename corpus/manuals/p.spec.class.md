<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.spec.class*** - Spectral classification of multi-band planetary rasters.  
Two modes: 'kmeans' performs unsupervised k-means++ clustering and writes a geologic unit integer raster; 'sam' performs supervised Spectral Angle Mapper classification against a reference spectrum CSV and writes a binary match raster (1 = match, 0 = no match, NULL = invalid pixel). Reads bands named input.1, input.2, ...

## KEYWORDS

[Planetary](Planetary.html), [Spectral & Mineral Mapping](topic_Spectral_&_Mineral_Mapping.html), [classification](keywords.html#classification), [k-means](keywords.html#k-means), [SAM](keywords.html#SAM), [geologic mapping](keywords.html#geologic%20mapping)

## SYNOPSIS

<div id="name">

**p.spec.class**  

</div>

**p.spec.class --help**  

<div id="synopsis">

**p.spec.class** **input**=*string* **output**=*name* **mode**=*string* \[**k**=*integer*\] \[**iterations**=*integer*\] \[**seed**=*integer*\] \[**spectrum**=*string*\] \[**threshold**=*float*\] \[**stats**=*string*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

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

**input**=*string* **\[required\]**  
Base name of input band rasters (input.1, input.2, ...)

**output**=*name* **\[required\]**  
Name for output raster map

**mode**=*string* **\[required\]**  
Classification mode: kmeans (unsupervised) or sam (supervised)

Options: *kmeans, sam*

**k**=*integer*  
\[kmeans\] Number of spectral classes

Default: *5*

**iterations**=*integer*  
\[kmeans\] Maximum k-means iterations

Default: *100*

**seed**=*integer*  
\[kmeans\] Random seed (0 = use system time)

Default: *0*

**spectrum**=*string*  
\[sam\] Reference spectrum CSV (one reflectance value per line)

**threshold**=*float*  
\[sam\] SAM angle threshold in radians (default 0.1 ≈ 5.7°)

Default: *0.1*

**stats**=*string*  
Output CSV: class centroids (kmeans) or SAM angle stats (sam)

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#kmeans-—-unsupervised-spectral-clustering" class="toc">kmeans — unsupervised spectral clustering</a>
  - <a href="#sam-—-supervised-spectral-angle-mapper-classification" class="toc">sam — supervised Spectral Angle Mapper classification</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>

</div>

## <span id="description">DESCRIPTION</span>

*p.spec.class* classifies multi-band planetary rasters spectrally in two modes:

### <span id="kmeans-—-unsupervised-spectral-clustering">kmeans — unsupervised spectral clustering</span>

Groups pixels into `k` spectrally homogeneous classes using the k-means++ algorithm (Arthur & Vassilvitskii 2007). k-means++ uses distance-weighted probabilistic seeding to avoid the degenerate cluster initialisation that naive random seeding often produces.

Output is an integer raster where each pixel value is its class label (1 … k). Pixels where any band is NULL are set to NULL in the output. Optionally writes the centroid spectrum for each class to a CSV file (`stats=`), enabling post-hoc spectral identification of the classes.

**Typical workflow for geologic unit mapping:**

<div class="code">

    1. Import a calibrated CRISM/OMEGA/M3 cube via p.in.archive
    2. Optionally run p.spec.pca to denoise (use first N PCs as input)
    3. Run p.spec.class mode=kmeans k=8 to produce a unit raster
    4. Inspect class centroids in stats CSV; label each class geologically
    5. Use v.what.rast or r.category to attach geologic names to classes

</div>

### <span id="sam-—-supervised-spectral-angle-mapper-classification">sam — supervised Spectral Angle Mapper classification</span>

Compares each pixel's spectrum to a single reference spectrum supplied as a CSV file (one reflectance value per line, one band per line). Pixels whose SAM angle ≤ `threshold` radians are assigned value 1 (match); all others are 0. NULL pixels remain NULL.

The default threshold of 0.1 rad (≈ 5.7°) is a commonly used starting point for mineralogic matching; tighten to 0.05 rad for higher purity, relax to 0.15–0.2 rad for higher completeness.

## <span id="parameters">PARAMETERS</span>

| Parameter     | Default  | Description                                         |
|---------------|----------|-----------------------------------------------------|
| `input=`      | required | Base name of input bands (`input.1`, `.2`, …)       |
| `output=`     | required | Output raster (integer class labels)                |
| `mode=`       | required | `kmeans` or `sam`                                   |
| `k=`          | 5        | \[kmeans\] Number of spectral classes (2–255)       |
| `iterations=` | 100      | \[kmeans\] Maximum k-means iterations               |
| `seed=`       | 0        | \[kmeans\] Random seed (0 = system time)            |
| `spectrum=`   |          | \[sam\] Reference spectrum CSV file                 |
| `threshold=`  | 0.1      | \[sam\] SAM angle threshold (radians)               |
| `stats=`      |          | Output CSV: centroids (kmeans) or match stats (sam) |

## <span id="notes">NOTES</span>

- **Memory**: k-means loads all valid pixels into memory. For a CRISM scene (480 × 640 = 307,200 pixels × 544 bands × 8 bytes ≈ 1.3 GB). Use `p.spec.pca` first to reduce to 10–20 PCs before k-means if memory or convergence is an issue.
- **k selection**: The "elbow method" on within-cluster variance is the standard approach. Run with k=4,6,8,10,12 and compare the centroid CSV files; the k where adding one more class stops significantly changing the centroids is a reasonable choice.
- **Determinism**: Set `seed=` to a fixed value for reproducible results.

## <span id="examples">EXAMPLES</span>

8-class unsupervised classification of CRISM PCs 1–10:

<div class="code">

    p.spec.class input=crism_pc output=crism_units mode=kmeans k=8 \
        stats=crism_centroids.csv seed=42

</div>

SAM match against a laboratory olivine spectrum at 5.7° threshold:

<div class="code">

    p.spec.class input=crism_frt output=crism_olivine_match \
        mode=sam spectrum=olivine_lab.csv threshold=0.1

</div>

## <span id="references">REFERENCES</span>

- Arthur, D. & Vassilvitskii, S. (2007). k-means++: The advantages of careful seeding. *Proc. SODA*, 1027–1035.

- Kruse, F.A. et al. (1993). The Spectral Image Processing System (SIPS). *Remote Sensing of Environment* 44:145–163.

- Pelkey, S.M. et al. (2007). CRISM multispectral summary products. *J. Geophys. Res.* 112:E08S14.

## <span id="see-also">SEE ALSO</span>

*p.spec.pca*, *p.spectral.planet*, *p.mineral.indices*

## SOURCE CODE

Available at: [p.spec.class source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.spec.class) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.spec.class))

Latest change: Monday Jun 29 08:54:59 2026 in commit: 9260f4323c071396011bc03441bdce9429d1ec29

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
