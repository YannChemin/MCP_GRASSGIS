# r.slopeunits.optimize

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.slopeunits/r.slopeunits.optimize`
> **Language**: make, python. Entry point: `r.slopeunits.optimize.py`.
> **Status**: local source; not necessarily published online.

Optimize inputs for slope units

**Keywords**: slopeunits

## Interface (from parser directives / C definitions)

Flags:

- `-s` SFD: single flow direction, MFD: multiple flow direction

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| demmap |  | yes |  |  | Input digital elevation model |
| plainsmap |  | no |  |  | Input raster map of alluvial plains |
| basin |  | yes |  |  | Input basin passed to r.slopeunits.metrics |
| slumap |  | yes |  | su_tmp | Slope Units layer (the main output of r.slopeunits.create) |
| slumapclean |  | no |  | su_tmp_cl | Slope Units layer, cleaned (the main output of r.slopeunits.clean) |
| thresh | double | yes |  |  | Initial threshold (m^2) |
| rf | integer | yes |  |  | Factor used to iterativelly reduce initial threshold |
| maxiteration | integer | yes |  |  | maximum number of iteration to do before stopped |
| cleansize | double | yes |  | 25000 | Slope Units size to be removed |
| min,max | double | yes | no | 0.05,0.25 | Start search with these initial minimum and maximum values of the circular variance (0.0-1.0) below which the slope unit is not further segmented |
| min,max | double | yes | no | 50000.0,200000.0 | Start search with these initial minimum and maximum values of the area (m^2) below which the slope unit is not further segmented |
| epsilonx | double | yes |  | 0.01 | Stop loop when difference of cvmin limits is lesser than this value |
| epsilony | double | yes |  | 50000 | Stop loop when difference of areamin limits is lesser than this value |
| outdir |  | yes |  | outdir | Output directory for intermediate results for all cvmin and areamin values and final results. Default folder "outdir" in current working directory. |
| convergence | integer |  |  | 5 | 1 = most diverging flow, 10 = most converging flow. Recommended: 5 |

## Source map

- `r.slopeunits.optimize.py`: `cleanup@161`, `run_batch@185`, `calcola_loop@299`, `calcola_current@379`, `calculate_new_limits_caso_1@462`, `calculate_new_limits_caso_2@523`, `calculate_new_limits_caso_3@561`, `calculate_new_limits_caso_4@599`, `main@617`

## Documentation found in the project

<!-- source: r.slopeunits.optimize.html -->

## DESCRIPTION

*r.slopeunits.optimize* determines optimal input values for slope units:

- "areamin" - Minimum area (m^2) below which the slope unit is not further segmented
- "cvmin" - Minimum value of the circular variance (0.0-1.0) below which the slope unit is not further segmented

It calls *r.slopeunits.create*, *r.slopeunits.clean*, and *r.slopeunits.metrics* iteratively. Output is a file `opt.txt` with optimal values in either specified folder or in folder `output/`" in the current working directory. Also files `calcd.dat` and `current.txt` are created with all determined and examined values and the four latest examined values (combination of `areamin`` and ``cvmin`` minimum and maximum) and ``center``, respectively. `

## EXAMPLE

<div class="code">

    r.slopeunits.optimize \
        basin=basin_chk \
        demmap=dem_italia_isolegrandi@su_test \
        plainsmap=flat \
        thresh=250000 \
        rf=2 \
        maxiteration=50 \
        cleansize=25000

</div>

## REFERENCES

- Alvioli, M., Marchesini, I., Reichenbach, P., Rossi, M., Ardizzone, F., Fiorucci, F., and Guzzetti, F. (2016): Automatic delineation of geomorphological slope units with r.slopeunits v1.0 and their optimization for landslide susceptibility modeling, Geosci. Model Dev., 9, 3975-3991. DOI:[10.5194/gmd-9-3975-2016](https://doi.org/10.5194/gmd-9-3975-2016)
- Alvioli, M., Guzzetti, F., & Marchesini, I. (2020): Parameter-free delineation of slope units and terrain subdivision of Italy. Geomorphology, 358, 107124. DOI:[10.1016/j.geomorph.2020.107124](https://doi.org/10.1016/j.geomorph.2020.107124)

## SEE ALSO

*[r.slopeunits.create](r.slopeunits.create.html), [r.slopeunits.clean](r.slopeunits.clean.html), [r.slopeunits.metrics](r.slopeunits.metrics.html)*

## AUTHORS

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Carmen Tawalika (translation to python, refactoring), [mundialis](https://www.mundialis.de/)

<!-- source: r.slopeunits.optimize.md -->

## DESCRIPTION

*r.slopeunits.optimize* determines optimal input values for slope units:

- "areamin" - Minimum area (m^2) below which the slope unit is not
  further segmented
- "cvmin" - Minimum value of the circular variance (0.0-1.0) below which
  the slope unit is not further segmented

It calls *r.slopeunits.create*, *r.slopeunits.clean*, and
*r.slopeunits.metrics* iteratively. Output is a file `opt.txt` with
optimal values in either specified folder or in folder `output/`" in the
current working directory. Also files `calcd.dat` and `current.txt` are
created with all determined and examined values and the four latest
examined values (combination of
`areamin`` and ``cvmin`` minimum and maximum) and ``center``, respectively.`

## EXAMPLE

```sh
r.slopeunits.optimize \
    basin=basin_chk \
    demmap=dem_italia_isolegrandi@su_test \
    plainsmap=flat \
    thresh=250000 \
    rf=2 \
    maxiteration=50 \
    cleansize=25000
```

## REFERENCES

- Alvioli, M., Marchesini, I., Reichenbach, P., Rossi, M., Ardizzone,
  F., Fiorucci, F., and Guzzetti, F. (2016): Automatic delineation of
  geomorphological slope units with r.slopeunits v1.0 and their
  optimization for landslide susceptibility modeling, Geosci. Model
  Dev., 9, 3975-3991.
  DOI:[10.5194/gmd-9-3975-2016](https://doi.org/10.5194/gmd-9-3975-2016)
- Alvioli, M., Guzzetti, F., & Marchesini, I. (2020): Parameter-free
  delineation of slope units and terrain subdivision of Italy.
  Geomorphology, 358, 107124.
  DOI:[10.1016/j.geomorph.2020.107124](https://doi.org/10.1016/j.geomorph.2020.107124)

## SEE ALSO

*[r.slopeunits.create](r.slopeunits.create.md),
[r.slopeunits.clean](r.slopeunits.clean.md),
[r.slopeunits.metrics](r.slopeunits.metrics.md)*

## AUTHORS

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Carmen Tawalika (translation to python, refactoring),
[mundialis](https://www.mundialis.de/)

