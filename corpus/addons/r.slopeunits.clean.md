# r.slopeunits.clean

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.slopeunits/r.slopeunits.clean`
> **Language**: make, python. Entry point: `r.slopeunits.clean.py`.
> **Status**: local source; not necessarily published online.

Clean results of r.slopeunits.create

**Keywords**: slopeunits

## Interface (from parser directives / C definitions)

Flags:

- `-m` Perform quick cleaning of small-sized areas and stripes
- `-n` Perform detailed cleaning of small-sized areas (slow)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| demmap |  | yes |  |  | Input digital elevation model |
| plainsmap |  | no |  |  | Input raster map of alluvial plains |
| slumap |  | yes |  |  | Input Slope Units layer (the main input) |
| slumapclean |  | no |  |  | Output Slope Units layer, cleaned (the main output) |
| cleansize | double | yes |  | 25000 | Slope Units size to be removed |

## Source map

- `r.slopeunits.clean.py`: `cleanup@89`, `clean_method_3@105`, `clean_small_areas@557`, `main@812`

## Documentation found in the project

<!-- source: r.slopeunits.clean.html -->

## DESCRIPTION

*r.slopeunits.clean* cleans slope units layer, e.g. results of *r.slopeunits.create*.

## EXAMPLE

<div class="code">

    r.slopeunits.clean \
        demmap=dem_italia_isolegrandi@su_test \
        plainsmap=flat \
        slumap=su_tmp \
        slumapclean=su_tmp_cl \
        cleansize=25000 \
        -m

</div>

## REFERENCES

- Alvioli, M., Marchesini, I., Reichenbach, P., Rossi, M., Ardizzone, F., Fiorucci, F., and Guzzetti, F. (2016): Automatic delineation of geomorphological slope units with r.slopeunits v1.0 and their optimization for landslide susceptibility modeling, Geosci. Model Dev., 9, 3975-3991. DOI:[10.5194/gmd-9-3975-2016](https://doi.org/10.5194/gmd-9-3975-2016)
- Alvioli, M., Guzzetti, F., & Marchesini, I. (2020): Parameter-free delineation of slope units and terrain subdivision of Italy. Geomorphology, 358, 107124. DOI:[10.1016/j.geomorph.2020.107124](https://doi.org/10.1016/j.geomorph.2020.107124)

## SEE ALSO

*[r.slopeunits.create](r.slopeunits.create.html), [r.slopeunits.metrics](r.slopeunits.metrics.html), [r.slopeunits.optimize](r.slopeunits.optimize.html)*

## AUTHORS

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Markus Metz (refactoring, translation of "clean_method_3" to python), Carmen Tawalika (creation of extra addon), [mundialis](https://www.mundialis.de/)

<!-- source: r.slopeunits.clean.md -->

## DESCRIPTION

*r.slopeunits.clean* cleans slope units layer, e.g. results of
*r.slopeunits.create*.

## EXAMPLE

```sh
r.slopeunits.clean \
    demmap=dem_italia_isolegrandi@su_test \
    plainsmap=flat \
    slumap=su_tmp \
    slumapclean=su_tmp_cl \
    cleansize=25000 \
    -m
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
[r.slopeunits.metrics](r.slopeunits.metrics.md),
[r.slopeunits.optimize](r.slopeunits.optimize.md)*

## AUTHORS

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Markus Metz (refactoring, translation of "clean_method_3" to python),
Carmen Tawalika (creation of extra addon),
[mundialis](https://www.mundialis.de/)

