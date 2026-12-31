# i.spec.sam

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.spec.sam`
> **Language**: c, make, python, shell. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Matrix file containing spectral signatures

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| result |  |  |  |  | Raster map prefix to hold spectral angles |

## Source map

- `hist.c`: `make_history@4`
- `main.c`: `main@66`, `myround@266`
- `open.c`: `open_files@17`, `G_matrix_read2@109`
- `spec_angle.c`: `spectral_angle@33`
- `test1_spec_angle.py`: `prod@32`, `l2@37`, `specangle@42`

## Documentation found in the project

<!-- source: i.spec.sam.html -->

## DESCRIPTION

*i.spec.sam* is used to perform Spectral Angle Mapping.

*Input matrix of signatures* \# Channels: r g b i1 i2 i3 \# Enter spectra linewise! \# 1. Sagebrush \# 2. Saltbush \# 3. Soil \# 4. Dry grass \# Matrix: 4 by 6 row0: 8.87 13.14 11.71 35.85 28.26 10.54 row1: 13.59 20.12 19.61 70.66 34.82 16.35 row2: 28.26 34.82 38.27 40.1 38.27 23.7 row3: 10.54 16.35 23.7 38.98 40.1 38.98

## EXAMPLES

<div class="code">

    TODO

</div>

## REFERENCES

- Neteler, M., 1999: Spectral Mixture Analysis von Satellitendaten zur Bestimmung von Bodenbedeckungsgraden im Hinblick auf die Erosionsmodellierung. M.Sc. thesis, University of Hannover, Germany.
- Neteler, M., D. Grasso, I. Michelazzi, L. Miori, S. Merler, and C. Furlanello, 2004. New image processing tools for GRASS. - In Proc. Free/Libre and Open Source Software for Geoinformatics: GIS-GRASS Users Conference, 12-14 Sep 2004, Bangkok, Thailand.
- Neteler, M., D. Grasso, I. Michelazzi, L. Miori, S. Merler, and C. Furlanello, 2005. An integrated toolbox for image registration, fusion and classification. International Journal of Geoinformatics, 1(1), pp. 51-61. ([PDF](https://www.grassbook.org/wp-content/uploads/neteler/papers/neteler2005_IJG_051-061_draft.pdf))

## SEE ALSO

[i.spec.unmix](i.spec.unmix.html),

## AUTHORS

Markus Neteler, University of Hannover, 1999  
Updated to GRASS GIS 7: Yann Chemin, 2015

<!-- source: i.spec.sam.md -->

## DESCRIPTION

*i.spec.sam* is used to perform Spectral Angle Mapping.

*Input matrix of signatures* \# Channels: r g b i1 i2 i3 \# Enter
spectra linewise\! \# 1. Sagebrush \# 2. Saltbush \# 3. Soil \# 4. Dry
grass \# Matrix: 4 by 6 row0: 8.87 13.14 11.71 35.85 28.26 10.54 row1:
13.59 20.12 19.61 70.66 34.82 16.35 row2: 28.26 34.82 38.27 40.1 38.27
23.7 row3: 10.54 16.35 23.7 38.98 40.1 38.98

## REFERENCES

- Neteler, M., 1999: Spectral Mixture Analysis von Satellitendaten zur
    Bestimmung von Bodenbedeckungsgraden im Hinblick auf die
    Erosionsmodellierung. M.Sc. thesis, University of Hannover, Germany.
- Neteler, M., D. Grasso, I. Michelazzi, L. Miori, S. Merler, and C.
    Furlanello, 2004. New image processing tools for GRASS. - In Proc.
    Free/Libre and Open Source Software for Geoinformatics: GIS-GRASS
    Users Conference, 12-14 Sep 2004, Bangkok, Thailand.
- Neteler, M., D. Grasso, I. Michelazzi, L. Miori, S. Merler, and C.
    Furlanello, 2005. An integrated toolbox for image registration,
    fusion and classification. International Journal of Geoinformatics,
    1(1), pp. 51-61.
    ([PDF](https://www.grassbook.org/wp-content/uploads/neteler/papers/neteler2005_IJG_051-061_draft.pdf))

## SEE ALSO

[i.spec.unmix](i.spec.unmix.md),

## AUTHORS

Markus Neteler, University of Hannover, 1999  
Updated to GRASS GIS 7: Yann Chemin, 2015

