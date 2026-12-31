# i.wavelet

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.wavelet`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Decompostion/Recomposition in temporal dimension using wavelets

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| wavelet_sample_rate |  |  |  |  | 4,6,8,10,12,14,16,18,20 |

## Source map

- `arrays.c`: `ai1d@5`, `af1d@11`, `ad1d@17`, `ai2d@24`, `af2d@33`, `ad2d@42`
- `main.c`: `main@34`

## Documentation found in the project

<!-- source: i.wavelet.html -->

## DESCRIPTION

*i.wavelet* Decomposes the time-series with the requested wavelet. The output will have 4 components, High-Pass Level 1 and 2, Low-Pass Level 1 and 2. Low Pass Level 1 can be recomposed using HP2 and LP2 using the recomposition mode.  
This module is designed to make a temporal fusion from multi-sources.

## NOTES

## TODO

More wavelet families to be included.

## SEE ALSO

*[r.hants](r.hants.html), [i.lmf](i.lmf.html)*

## AUTHOR

Yann Chemin, International Water Management Institute

<!-- source: i.wavelet.md -->

## DESCRIPTION

*i.wavelet* Decomposes the time-series with the requested wavelet. The
output will have 4 components, High-Pass Level 1 and 2, Low-Pass Level 1
and 2. Low Pass Level 1 can be recomposed using HP2 and LP2 using the
recomposition mode.  
This module is designed to make a temporal fusion from multi-sources.

## NOTES

## TODO

More wavelet families to be included.

## SEE ALSO

*[r.hants](r.hants.md), [i.lmf](i.lmf.md)*

## AUTHOR

Yann Chemin, International Water Management Institute

