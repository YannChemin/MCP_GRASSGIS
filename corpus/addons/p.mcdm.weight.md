# p.mcdm.weight

> **Provenance**: r_Landing_Planet: nested folder (local repo (not necessarily online)) - `/home/yann/dev/r_Landing_Planet/p.mcdm.weight`
> **Language**: make, python. Entry point: `p.mcdm.weight.py`.
> **Status**: local source; not necessarily published online.

AHP weight elicitation from a pairwise comparison matrix.

## Interface (from parser directives / C definitions)

Flags:

- `-v` Verbose — print eigenvector and eigenvalue to console

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| pairwise |  | yes |  |  | CSV file with pairwise comparison matrix (n×n, comma-separated) |
| criteria | string | yes |  |  | Comma-separated criterion names (must match matrix order) |
| output |  | no |  | weights.json | Output JSON file with weights and consistency ratio |

## Source map

- `p.mcdm.weight.py`: `read_pairwise@61`, `normalize_matrix@72`, `consistency_ratio@80`, `main@92`

## Documentation found in the project

<!-- source: p.mcdm.weight.html -->

## DESCRIPTION

*p.mcdm.weight* derives criterion weights from a user-supplied AHP pairwise comparison matrix, validates the consistency ratio CR, and writes the result to a JSON file for use by *p.mcdm.score* and *p.rank*.

### Analytic Hierarchy Process (Saaty 1977)

The AHP weight elicitation follows Saaty (1977) as applied to landing-zone selection by Liu et al. (2023) and Turchinskaya & Slyuta (2024):

1.  **Pairwise matrix** A: n×n matrix where A\[i,j\] = importance of criterion *i* relative to criterion *j*, on the 1–9 Saaty scale.
2.  **Normalisation**: divide each element by its column sum to get the normalised matrix; the weight vector w is the row mean.
3.  **Principal eigenvalue** λ<sub>max</sub>: computed as the mean of (Aw)<sub>i</sub> / w<sub>i</sub> over all *i*.
4.  **Consistency Index** (Liu et al. 2023, Eq. 9):
    <div class="code">

        CI = (λmax − n) / (n − 1)
              

    </div>
5.  **Consistency Ratio** (Liu et al. 2023, Eq. 10):
    <div class="code">

        CR = CI / RI(n)
              

    </div>

    where RI(n) is Saaty's Random Index (RI = 0, 0, 0.58, 0.90, 1.12, 1.24, 1.32, 1.41, 1.45, 1.49 for n = 1…10).
6.  CR ≤ 0.10 is required; otherwise the matrix must be revised.

## PARAMETERS

| Parameter | Default      | Description                                             |
|-----------|--------------|---------------------------------------------------------|
| pairwise  | *required*   | CSV file with n×n pairwise comparison matrix            |
| criteria  | *required*   | Comma-separated criterion names (matching matrix order) |
| output    | weights.json | Output JSON with weights and consistency ratio          |

## FLAGS

| Flag | Description                                           |
|------|-------------------------------------------------------|
| -v   | Verbose — print eigenvector and eigenvalue to console |

## OUTPUT

JSON file with keys: `criteria`, `weights`, `lambda_max`, `CI`, `CR`, `consistent`.

## EXAMPLES

### 3-criterion AHP (slope, illumination, earth_vis)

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

## SEE ALSO

*[p.mcdm.score](p.mcdm.score.html), [p.terrain.ellipse](p.terrain.ellipse.html)*

## REFERENCES

- Saaty, T.L. (1977) A scaling method for priorities in hierarchical structures. *Journal of Mathematical Psychology* 15(3), 234–281. doi:[10.1016/0022-2496(77)90033-5](https://doi.org/10.1016/0022-2496(77)90033-5)
- Liu, H. et al. (2023) A New Blind Selection Approach for Lunar Landing Zones Based on Engineering Constraints Using Sliding Window. *Remote Sensing* 15, 3184, Eq. 9–10 and Table 2. doi:[10.3390/rs15123184](https://doi.org/10.3390/rs15123184)

## AUTHOR

Yann Chemin

<!-- source: p.mcdm.weight.md -->

# p.mcdm.weight — AHP weight elicitation from a pairwise comparison matrix

## DESCRIPTION

**p.mcdm.weight** derives criterion weights from a user-supplied AHP pairwise
comparison matrix (Saaty 1977), validates the consistency ratio, and writes
results to a JSON file for use by *p.mcdm.score* and *p.rank*.

### Analytic Hierarchy Process (Saaty 1977)

1. **Pairwise matrix** A: n×n where A[i,j] = importance of criterion *i*
   relative to *j* on the 1–9 Saaty scale.
2. **Normalise**: divide each element by its column sum; weight vector *w* is
   the row mean of the normalised matrix.
3. **Principal eigenvalue** λmax = mean of (Aw)ᵢ / wᵢ over all *i*.
4. **Consistency Index** (Liu et al. 2023, Eq. 9):

   ```
   CI = (λmax − n) / (n − 1)
   ```

5. **Consistency Ratio** (Liu et al. 2023, Eq. 10):

   ```
   CR = CI / RI(n)
   ```

   Random Index RI: 0, 0, 0.58, 0.90, 1.12, 1.24, 1.32, 1.41, 1.45, 1.49
   for n = 1…10 (Saaty 1977).

6. CR ≤ 0.10 is required; otherwise the matrix must be revised.

## PARAMETERS

| Parameter | Default | Description |
|-----------|---------|-------------|
| `pairwise` | *required* | CSV file with n×n pairwise comparison matrix |
| `criteria` | *required* | Comma-separated criterion names (matching matrix order) |
| `output` | `weights.json` | Output JSON with weights and consistency metrics |

## FLAGS

| Flag | Description |
|------|-------------|
| `-v` | Verbose — print eigenvector, λmax, CI, CR to console |

## OUTPUT

JSON file with keys: `criteria`, `weights`, `lambda_max`, `CI`, `CR`,
`consistent`.

## EXAMPLES

```bash
cat > pcm.csv << 'EOF'
1,   3,   5
1/3, 1,   3
1/5, 1/3, 1
EOF

p.mcdm.weight pairwise=pcm.csv \
              criteria=slope,illumination,earth_vis \
              output=weights.json -v
```

## SEE ALSO

*p.mcdm.score*, *p.terrain.ellipse*

## REFERENCES

- Saaty, T.L. (1977) A scaling method for priorities in hierarchical
  structures. *Journal of Mathematical Psychology* 15(3), 234–281.
  doi:10.1016/0022-2496(77)90033-5
- Liu, H. et al. (2023) A New Blind Selection Approach for Lunar Landing
  Zones Based on Engineering Constraints Using Sliding Window. *Remote
  Sensing* 15, 3184, **Eq. 9–10** (CI, CR) and **Table 2** (weight matrix).
  doi:10.3390/rs15123184

## AUTHOR

Yann Chemin

