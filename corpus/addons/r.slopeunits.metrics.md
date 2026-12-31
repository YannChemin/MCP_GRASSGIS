# r.slopeunits.metrics

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/raster/r.slopeunits/r.slopeunits.metrics`
> **Language**: make, python. Entry point: `r.slopeunits.metrics.py`.
> **Status**: local source; not necessarily published online.

Create metrics for slope units

**Keywords**: slopeunits

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| basin |  | yes |  |  | Input basin |
| demmap |  | yes |  |  | Input digital elevation model |
| slumapclean |  | yes |  |  | Output Slope Units layer, cleaned (the main output) |
| cleansize | double | yes |  | 25000 | Slope Units size to be removed |
| areamin | double | yes |  |  | Minimum area (m^2) below which the slope unit is not further segmented |
| cvmin | double | yes |  |  | Minimum value of the circular variance (0.0-1.0) below which the slope unit is not further segmented |
| resolution | double | yes |  |  | Resolution |
| outfile |  | no |  |  | Output file with metrics |

## Source map

- `r.slopeunits.metrics.py`: `cleanup@88`, `calculate_metrics@104`, `main@442`

## Documentation found in the project

<!-- source: r.slopeunits.metrics.html -->

## DESCRIPTION

*r.slopeunits.metrics* creates metrics for slope units. Returns output "areamin, cvmin, v_fin and i_fin" to stdout, optionally writes to a file.

## EXAMPLE

<div class="code">

    r.slopeunits.metrics \
        basin=basin_chk \
        demmap=dem_italia_isolegrandi@su_test \
        slumapclean=su_tmp_cl \
        cleansize=25000 \
        areamin=50000.0 \
        cvmin=0.05 \
        resolution=625 \
        outfile=objf_1.dat

</div>

## REFERENCES

- Alvioli, M., Marchesini, I., Reichenbach, P., Rossi, M., Ardizzone, F., Fiorucci, F., and Guzzetti, F. (2016): Automatic delineation of geomorphological slope units with r.slopeunits v1.0 and their optimization for landslide susceptibility modeling, Geosci. Model Dev., 9, 3975-3991. DOI:[10.5194/gmd-9-3975-2016](https://doi.org/10.5194/gmd-9-3975-2016)
- Alvioli, M., Guzzetti, F., & Marchesini, I. (2020): Parameter-free delineation of slope units and terrain subdivision of Italy. Geomorphology, 358, 107124. DOI:[10.1016/j.geomorph.2020.107124](https://doi.org/10.1016/j.geomorph.2020.107124)

## SEE ALSO

*[r.slopeunits.create](r.slopeunits.create.html), [r.slopeunits.clean](r.slopeunits.clean.html), [r.slopeunits.optimize](r.slopeunits.optimize.html)*

## AUTHORS

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Carmen Tawalika (translation to python), [mundialis](https://www.mundialis.de/)

<!-- source: r.slopeunits.metrics.md -->

## DESCRIPTION

*r.slopeunits.metrics* creates metrics for slope units. Returns output
"areamin, cvmin, v_fin and i_fin" to stdout, optionally writes to a
file.

## EXAMPLE

```sh
r.slopeunits.metrics \
    basin=basin_chk \
    demmap=dem_italia_isolegrandi@su_test \
    slumapclean=su_tmp_cl \
    cleansize=25000 \
    areamin=50000.0 \
    cvmin=0.05 \
    resolution=625 \
    outfile=objf_1.dat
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
[r.slopeunits.optimize](r.slopeunits.optimize.md)*

## AUTHORS

Main authors: Ivan Marchesini, Massimiliano Alvioli, CNR-IRPI  
Carmen Tawalika (translation to python),
[mundialis](https://www.mundialis.de/)

