# i.destripe

> **Provenance**: grassAddonsIHyperDev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/grassAddonsIHyperDev/src/imagery/i.destripe`
> **Language**: c, make. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Destripes regularly, about vertical, striped image using Fourier.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| harmonic |  |  |  | 8 | Number of harmonics to use (less is smoother output) |

## Source map

- `fourier.c`: `fourier@9`
- `main.c`: `main@25`

## Documentation found in the project

<!-- source: i.destripe.html -->

## DESCRIPTION

*i.destripe* Destripes in a row-based Fourier smoothing way. Requires a near vertical striping. Input:

- Number of harmonics to use for reconstruction (less is smoother output).

## NOTES

## TODO

## SEE ALSO

*[i.rotate](i.rotate.html)*

## REFERENCES

## AUTHOR

Yann Chemin, International Water Management Institute, Sri Lanka.

<!-- source: i.destripe.md -->

## DESCRIPTION

*i.destripe* Destripes in a row-based Fourier smoothing way. Requires a
near vertical striping. Input:

- Number of harmonics to use for reconstruction (less is smoother
    output).

## NOTES

## TODO

## SEE ALSO

*[i.rotate](i.rotate.md)*

## REFERENCES

## AUTHOR

Yann Chemin, International Water Management Institute, Sri Lanka.

