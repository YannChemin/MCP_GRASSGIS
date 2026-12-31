# r.slopeunits.create

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.slopeunits/r.slopeunits.create`
> **Language**: make, python. Entry point: `r.slopeunits.create.py`.
> **Status**: local source; not necessarily published online.

Create a raster layer of slope units

**Keywords**: slopeunits

## Interface (from parser directives / C definitions)

Flags:

- `-g` Generalize Slope Units vector layer
- `-s` SFD: single flow direction, MFD: multiple flow direction

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| demmap |  | yes |  |  | Input digital elevation model |
| plainsmap |  | no |  |  | Input raster map of alluvial plains |
| slumap |  | yes |  |  | Output Slope Units layer (the main output) |
| slumapvect |  | no |  |  | Output Slope Units layer as vector layer |
| circvarmap |  | no |  |  | Output Circular Variance layer |
| areamap |  | no |  |  | Output Area layer; values in square meters |
| thresh | double | yes |  |  | Initial threshold (m^2). |
| areamin | double | yes |  |  | Minimum area (m^2) below which the slope unit is not further segmented |
| areamax | double | no |  |  | Maximum area (m^2) above which the slope unit is segmented irrespective of aspect |
| cvmin | double | yes |  |  | Minimum value of the circular variance (0.0-1.0) below which the slope unit is not further segmented |
| rf | integer | yes |  |  | Factor used to iterativelly reduce initial threshold: newthresh=thresh-thresh/reductionfactor |
| maxiteration | integer | yes |  |  | maximum number of iteration to do before the procedure is in any case stopped |
| generalize_treshold | double |  |  | 20 | Threshold for maximal tolerance value for v.generalize |
| convergence | integer |  |  | 5 | 1 = most diverging flow, 10 = most converging flow. Recommended: 5 |

## Source map

- `r.slopeunits.create.py`: `cleanup@148`, `slope_units@164`, `export_as_vect@713`, `main@727`

## Documentation found in the project

<!-- source: r.slopeunits.create.html -->

## DESCRIPTION

*r.slopeunits.create* creates a raster layer of slope units. Optionally, a vector map can be created.

## EXAMPLE

<div class="code">

    r.slopeunits.create \
        demmap=dem_italia_isolegrandi@su_test \
        plainsmap=flat \
        slumap=su_tmp \
        thresh=250000 \
        areamin=200000 \
        cvmin=0.25 \
        rf=2 \
        maxiteration=50

</div>

## REFERENCES

- Alvioli, M., Marchesini, I., Reichenbach, P., Rossi, M., Ardizzone, F., Fiorucci, F., and Guzzetti, F. (2016): Automatic delineation of geomorphological slope units with r.slopeunits v1.0 and their optimization for landslide susceptibility modeling, Geosci. Model Dev., 9, 3975-3991. DOI:[10.5194/gmd-9-3975-2016](https://doi.org/10.5194/gmd-9-3975-2016)
- Alvioli, M., Guzzetti, F., & Marchesini, I. (2020): Parameter-free delineation of slope units and terrain subdivision of Italy. Geomorphology, 358, 107124. DOI:[10.1016/j.geomorph.2020.107124](https://doi.org/10.1016/j.geomorph.2020.107124)

## SEE ALSO

*[r.slopeunits.clean](r.slopeunits.clean.html), [r.slopeunits.metrics](r.slopeunits.metrics.html), [r.slopeunits.optimize](r.slopeunits.optimize.html)*

## AUTHORS

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Markus Metz (refactoring), [mundialis](https://www.mundialis.de/)

<!-- source: r.slopeunits.create.md -->

## DESCRIPTION

*r.slopeunits.create* creates a raster layer of slope units. Optionally,
a vector map can be created.

## EXAMPLE

```sh
r.slopeunits.create \
    demmap=dem_italia_isolegrandi@su_test \
    plainsmap=flat \
    slumap=su_tmp \
    thresh=250000 \
    areamin=200000 \
    cvmin=0.25 \
    rf=2 \
    maxiteration=50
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

*[r.slopeunits.clean](r.slopeunits.clean.md),
[r.slopeunits.metrics](r.slopeunits.metrics.md),
[r.slopeunits.optimize](r.slopeunits.optimize.md)*

## AUTHORS

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Markus Metz (refactoring), [mundialis](https://www.mundialis.de/)

