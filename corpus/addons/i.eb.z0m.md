# i.eb.z0m

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.eb.z0m`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Name of the NDVI map [-1.0;1.0], SAVI if -p flag

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| coef |  |  |  | 0.1 | Value of the conversion factor from z0m and z0h  |
| hv_max |  |  |  | 1.5 | Value of the vegetation height at max(NDVI) i.e. standard C3 crop  |
| z0h |  |  |  | 0.02 | Name of the output z0h layer |

## Source map

- `main.c`: `main@27`
- `z0m.c`: `z0m_pawan@18`

## Documentation found in the project

<!-- source: i.eb.z0m.html -->

## DESCRIPTION

*i.eb.z0m* calculates the momentum roughness length (z0m) and optionally the surface roughness for heat transport (z0h) as per SEBAL requirements from Bastiaanssen (1995). Default: calculating from a NDVI with an deterministic equation, as seen in Bastiaanssen (1995). Flag -p : calculating from a SAVI with an empirical equation, as seen in Pawan (2004). This is a typical input to sensible heat flux computations of any energy balance modeling.

## NOTES

The NDVI map input and the ndvi_max operation set, is only to get a linear relationship from NDVI to vegetation height. The latter being related to z0m by a factor 7. If you happen to have a vegetation height (hv) map, then z0m=hv/7 and z0h=0.1\*z0m.

## TODO

## SEE ALSO

*[i.eb.h0](i.eb.h0.html)*

## REFERENCES

- Bastiaanssen, W.G.M., 1995. Regionalization of surface flux densities and moisture indicators in composite terrain; a remote sensing approach under clear skies in mediterranean climates. PhD thesis, Wageningen Agricultural Univ., The Netherland, 271 pp. ([PDF](https://edepot.wur.nl/206553))
- Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and Modeling. InTech. ([PDF](https://www.intechopen.com/books/evapotranspiration-remote-sensing-and-modeling/a-distributed-benchmarking-framework-for-actual-et-models), [DOI: 10.5772/23571](https://doi.org/10.5772/23571))

## AUTHOR

Yann Chemin

<!-- source: i.eb.z0m.md -->

## DESCRIPTION

*i.eb.z0m* calculates the momentum roughness length (z0m) and optionally
the surface roughness for heat transport (z0h) as per SEBAL requirements
from Bastiaanssen (1995). Default: calculating from a NDVI with an
deterministic equation, as seen in Bastiaanssen (1995). Flag -p :
calculating from a SAVI with an empirical equation, as seen in Pawan
(2004). This is a typical input to sensible heat flux computations of
any energy balance modeling.

## NOTES

The NDVI map input and the ndvi\_max operation set, is only to get a
linear relationship from NDVI to vegetation height. The latter being
related to z0m by a factor 7. If you happen to have a vegetation height
(hv) map, then z0m=hv/7 and z0h=0.1\*z0m.

## TODO

## SEE ALSO

*[i.eb.h0](i.eb.h0.md)*

## REFERENCES

- Bastiaanssen, W.G.M., 1995. Regionalization of surface flux
    densities and moisture indicators in composite terrain; a remote
    sensing approach under clear skies in mediterranean climates. PhD
    thesis, Wageningen Agricultural Univ., The Netherland, 271 pp.
    ([PDF](https://edepot.wur.nl/206553))
- Chemin, Y., 2012. A Distributed Benchmarking Framework for Actual ET
    Models, in: Irmak, A. (Ed.), Evapotranspiration - Remote Sensing and
    Modeling. InTech.
    ([PDF](https://www.intechopen.com/books/evapotranspiration-remote-sensing-and-modeling/a-distributed-benchmarking-framework-for-actual-et-models),
    [DOI: 10.5772/23571](https://doi.org/10.5772/23571))

## AUTHOR

Yann Chemin

