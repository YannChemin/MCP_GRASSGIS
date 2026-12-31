# r.mcda.topsis

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.mcda.topsis`
> **Language**: make, python. Entry point: `r.mcda.topsis.py`.
> **Status**: local source; not necessarily published online.

Generates a MCDA map based on TOPSIS algorthm.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| name | string | yes | yes |  | Name of criteria raster maps |
| character | string | yes |  |  | preference (gain,cost) |
| weights | double | yes | yes |  | weights (w1,w2,...,wn) |
| topsismap | string | yes |  |  | Ranked raster map |

## Source map

- `r.mcda.topsis.py`: `standardizedNormalizedMatrix@59`, `idealPoints@77`, `worstPoints@92`, `idealPointDistance@107`, `worstPointDistance@127`, `relativeCloseness@146`, `main@154`

## Documentation found in the project

<!-- source: r.mcda.topsis.html -->

## DESCRIPTION

*r.mcda.topsis* implements the ideal point algorithms based on TOPSIS model and returns a raster map shown the ranking geospatial alternatives. The user has to provide the weight values and preference (gain or cost) directly

## NOTES

For bug please contact Gianluca Massei (g_mass@libero.it)

## REFERENCE

1.  Hwang C. L. and Yoon K. Multiple Objective Decision Making Methods and Applications, A State-of-the-Art Survey.Springer - Verlag , 1981.

## SEE ALSO

*r.mcda.fuzzy, r.mcda.electre, r.mcda.roughset, r.to.drsa, r.in.drsa*

## AUTHORS

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

<!-- source: r.mcda.topsis.md -->

## DESCRIPTION

*r.mcda.topsis* implements the ideal point algorithms based on TOPSIS
model and returns a raster map shown the ranking geospatial
alternatives. The user has to provide the weight values and preference
(gain or cost) directly

## NOTES

For bug please contact Gianluca Massei (g\_mass@libero.it)

## REFERENCE

1. Hwang C. L. and Yoon K. Multiple Objective Decision Making Methods
    and Applications, A State-of-the-Art Survey.Springer - Verlag ,
    1981.

## SEE ALSO

*[r.mcda.input](r.mcda.input.md), [r.mcda.electre](r.mcda.electre.md), [r.mcda.roughset](r.mcda.roughset.md), [r.mcda.output](r.mcda.output.md)*

## AUTHORS

Antonio Boggia - Gianluca Massei  
Department of Economics and Appraisal - University of Perugia - Italy

