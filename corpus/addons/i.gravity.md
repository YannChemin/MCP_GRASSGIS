# i.gravity

> **Provenance**: grass-addons-emit-radiance (own GitHub repo) - `/home/yann/dev/grass-addons-emit-radiance/src/imagery/i.gravity`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Name of the slab density [kg/m3]

## Source map

- `gravity.c`: `g_lambda@5`, `delta_g_eotvos@14`, `free_air@24`, `delta_g_bouguer@32`
- `main.c`: `main@35`

## Documentation found in the project

<!-- source: i.gravity.html -->

## DESCRIPTION

*i.gravity* calculates the Bouguer gravity anomaly (after Mussett and Khan).  
Bouguer anomaly computation require:

- g_obs=observed gravity
- freeair_corr=free air correction
- bouguer_corr=bouguer correction
- terrain_corr=terrain correction
- latitude_corr=latitude correction
- eotvos_corr=eotvos correction

## NOTES

- International Gravity Formula (mGal), lambda=latitude (dd)
- Eotvos correction (mGal), v=velocity (kph), lambda=latitude (dd), alpha=direction of travel measured clockwise from North
- Free air Correction (mGal), h=height (m)
- Bouguer Correction (mGal), rho=density of slab (Mg/m3), h=height (m)
- 

For more details on the algorithms see \[1\].

## SEE ALSO

*[i.latlon](i.latlon.html)*

## REFERENCES

\[1\] Mussett, A.E. and Khan, M.A, M.A. Looking into the Earth: An Introduction to Geological Geophysics.

## AUTHOR

Yann Chemin, University of London at Birkbeck, United Kingdom.

<!-- source: i.gravity.md -->

## DESCRIPTION

*i.gravity* calculates the Bouguer gravity anomaly (after Mussett and
Khan).  
Bouguer anomaly computation require:

- g\_obs=observed gravity
- freeair\_corr=free air correction
- bouguer\_corr=bouguer correction
- terrain\_corr=terrain correction
- latitude\_corr=latitude correction
- eotvos\_corr=eotvos correction

## NOTES

- International Gravity Formula (mGal), lambda=latitude (dd)
- Eotvos correction (mGal), v=velocity (kph), lambda=latitude (dd),
    alpha=direction of travel measured clockwise from North
- Free air Correction (mGal), h=height (m)
- Bouguer Correction (mGal), rho=density of slab (Mg/m3), h=height (m)
-

For more details on the algorithms see \[1\].

## SEE ALSO

*[r.latlong](https://grass.osgeo.org/grass-stable/manuals/r.latlong.html)*

## REFERENCES

\[1\] Mussett, A.E. and Khan, M.A, M.A. Looking into the Earth: An
Introduction to Geological Geophysics.

## AUTHOR

Yann Chemin, University of London at Birkbeck, United Kingdom.

