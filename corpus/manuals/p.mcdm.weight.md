<div id="container">

[![GRASS logo](grass_logo.png)](index.html)

------------------------------------------------------------------------

## NAME

***p.mcdm.weight*** - AHP weight elicitation from a pairwise comparison matrix.

## KEYWORDS

[Planetary](Planetary.html), [Decision Support](topic_Decision_Support.html), [AHP](keywords.html#AHP), [landing](keywords.html#landing)

## SYNOPSIS

<div id="name">

**p.mcdm.weight**  

</div>

**p.mcdm.weight --help**  

<div id="synopsis">

**p.mcdm.weight** \[-**v**\] **pairwise**=*name* **criteria**=*string* \[**output**=*name*\] \[--**overwrite**\] \[--**help**\] \[--**verbose**\] \[--**quiet**\] \[--**ui**\]

</div>

<div id="flags">

### Flags:

**-v**  
Verbose — print eigenvector and eigenvalue to console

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

**pairwise**=*name* **\[required\]**  
CSV file with pairwise comparison matrix (n×n, comma-separated)

Name of input file

**criteria**=*string* **\[required\]**  
Comma-separated criterion names (must match matrix order)

**output**=*name*  
Output JSON file with weights and consistency ratio

Name for output file

Default: *weights.json*

</div>

<div class="toc">

#### Table of contents

- <a href="#description" class="toc">DESCRIPTION</a>
  - <a href="#analytic-hierarchy-process-(saaty-1977)" class="toc">Analytic Hierarchy Process (Saaty 1977)</a>
- <a href="#parameters" class="toc">PARAMETERS</a>
- <a href="#flags" class="toc">FLAGS</a>
- <a href="#output" class="toc">OUTPUT</a>
- <a href="#examples" class="toc">EXAMPLES</a>
- <a href="#notes" class="toc">NOTES</a>
- <a href="#see-also" class="toc">SEE ALSO</a>
- <a href="#references" class="toc">REFERENCES</a>
- <a href="#author" class="toc">AUTHOR</a>

</div>

## <span id="description">DESCRIPTION</span>

**p.mcdm.weight** derives criterion weights from a user-supplied AHP pairwise comparison matrix (Saaty 1977), validates the consistency ratio, and writes results to a JSON file for use by *p.mcdm.score* and *p.rank*.

### <span id="analytic-hierarchy-process-(saaty-1977)">Analytic Hierarchy Process (Saaty 1977)</span>

1.  **Pairwise matrix** A: n×n where A\[i,j\] = importance of criterion *i* relative to *j* on the 1–9 Saaty scale.

2.  **Normalise**: divide each element by its column sum; weight vector *w* is the row mean of the normalised matrix.

3.  **Principal eigenvalue** λmax = mean of (Aw)ᵢ / wᵢ over all *i*.

4.  **Consistency Index** (Liu et al. 2023, Eq. 9):

    <div class="code">

        CI = (λmax − n) / (n − 1)

    </div>

5.  **Consistency Ratio** (Liu et al. 2023, Eq. 10):

    <div class="code">

        CR = CI / RI(n)

    </div>

    Random Index RI: 0, 0, 0.58, 0.90, 1.12, 1.24, 1.32, 1.41, 1.45, 1.49 for n = 1…10 (Saaty 1977).

6.  CR ≤ 0.10 is required; otherwise the matrix must be revised.

## <span id="parameters">PARAMETERS</span>

| Parameter  | Default        | Description                                             |
|------------|----------------|---------------------------------------------------------|
| `pairwise` | *required*     | CSV file with n×n pairwise comparison matrix            |
| `criteria` | *required*     | Comma-separated criterion names (matching matrix order) |
| `output`   | `weights.json` | Output JSON with weights and consistency metrics        |

## <span id="flags">FLAGS</span>

| Flag | Description                                          |
|------|------------------------------------------------------|
| `-v` | Verbose — print eigenvector, λmax, CI, CR to console |

## <span id="output">OUTPUT</span>

JSON file with keys: `criteria`, `weights`, `lambda_max`, `CI`, `CR`, `consistent`.

## <span id="examples">EXAMPLES</span>

<div class="code">

    cat > pcm.csv << 'EOF'
    1,   3,   5
    1/3, 1,   3
    1/5, 1/3, 1
    EOF

    p.mcdm.weight pairwise=pcm.csv \
                  criteria=slope,illumination,earth_vis \
                  output=weights.json -v

</div>

## <span id="notes">NOTES</span>

A consistency ratio (CR) \> 0.10 indicates the pairwise comparisons are internally inconsistent. The module prints a warning but still writes the weights; review and revise the matrix before using the weights in *p.mcdm.score*. The AHP pairwise matrix is supplied as a CSV file with one n×n row per line, no header.

## <span id="see-also">SEE ALSO</span>

*[p.mcdm.score](p.mcdm.score.html), [p.terrain.ellipse](p.terrain.ellipse.html)*

## <span id="references">REFERENCES</span>

- Saaty, T.L. (1977) A scaling method for priorities in hierarchical structures. *Journal of Mathematical Psychology* 15(3), 234–281. doi:10.1016/0022-2496(77)90033-5
- Liu, H. et al. (2023) A New Blind Selection Approach for Lunar Landing Zones Based on Engineering Constraints Using Sliding Window. *Remote Sensing* 15, 3184, **Eq. 9–10** (CI, CR) and **Table 2** (weight matrix). doi:10.3390/rs15123184

## <span id="author">AUTHOR</span>

Yann Chemin

## SOURCE CODE

Available at: [p.mcdm.weight source code](https://github.com/OSGeo/grass-addons/tree/Planetary/planetary/p.mcdm.weight) ([history](https://github.com/OSGeo/grass-addons/commits/Planetary/planetary/p.mcdm.weight))

Latest change: Sunday Jun 07 22:59:23 2026 in commit: 5742cda5d262f960bfa5dd6244853cd0d8ad2239

------------------------------------------------------------------------

[Main index](index.html) \| [Paint index](paint.html) \| [Topics index](topics.html) \| [Keywords index](keywords.html) \| [Graphical index](graphical_index.html) \| [Full index](full_index.html)

© 2003-2026 [GRASS Development Team](https://grass.osgeo.org), GRASS 8.6.0dev Reference Manual

</div>
