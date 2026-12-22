# p.atcorr.hapke

> **Provenance**: Planetary-dev: nested folder (local repo (not necessarily online)) - `/home/yann/dev/Planetary-dev/planetary/p.atcorr.hapke`
> **Language**: c, make, python. Entry point: `main.c`.
> **Status**: local source; not necessarily published online.

Phase angle backplane [deg]

**Label**: Apply Hapke-model atmospheric correction to a planetary raster.

## Interface (from parser directives / C definitions)

Options:

| name | type | required | multiple | default | description |
|---|---|---|---|---|---|
| model |  |  |  | isotropic1 | Atmospheric scattering model |
| tau |  |  |  | 0.28 | Atmospheric optical depth (tau) — Mars dust: 0.28–1.5 |
| wha |  |  |  | 0.95 | Atmospheric dust single-scatter albedo (wha) |
| hnorm |  |  |  | 0.05 | Atmospheric shell thickness / planet radius |
| bha |  |  |  | 0.85 | Anisotropy parameter bha (Anisotropic models only) |
| rho |  |  |  | 1.0 | Surface albedo / reference albedo ratio rho |
| ah |  |  |  | 0.5 | Directional hemispheric albedo Ah (from photometric model) |
| ab |  |  |  | 0.3 | Bi-hemispheric albedo Ab |

## Source map

- `main.c`: `main@36`

## Documentation found in the project

<!-- source: p.atcorr.hapke.md -->

## DESCRIPTION

*p.atcorr.hapke* applies atmospheric correction to a planetary raster
using one of four Hapke radiative-transfer models from the `p_atmosmodel`
library. The correction removes the contribution of atmospheric scattering
and absorption, yielding a surface-leaving radiance factor I/F.

Atmospheric models:

| Model | Description |
|---|---|
| **Isotropic1** | Isotropic scattering, first-order approximation |
| **Isotropic2** | Isotropic scattering, Chandrasekhar H-function (second order) |
| **Anisotropic1** | Anisotropic (Henyey-Greenstein) scattering, first order |
| **Anisotropic2** | Anisotropic scattering, H-function (second order) |

Parameters:

- **tau** — Normal optical depth of atmosphere (τ)
- **wha** — Single-scatter albedo of atmospheric haze particles (ωₐ)
- **hga** — Henyey-Greenstein asymmetry factor for haze (gₐ, Anisotropic models)
- **bha** — Backscatter fraction (bₐ, Anisotropic models)
- **hnorm** — Normalisation atmospheric depth (h_norm)

## NOTES

The En and Ei integral tables are computed once per (tau, wha) pair and
cached; changing only geometry parameters does not trigger recomputation.

For Mars, typical values are τ ≈ 0.3–1.5 (dust storm), ωₐ ≈ 0.9.

## EXAMPLES

Apply Isotropic2 atmospheric correction to a MOC-NA image:

```sh
p.atcorr.hapke input=moc_na_dn \
    incidence=moc_incidence emission=moc_emission \
    model=Isotropic2 tau=0.5 wha=0.92 output=moc_atcorr
```

## REFERENCES

- Chandrasekhar, S. (1960). *Radiative Transfer*. Dover Publications.
  ISBN 0-486-60590-6.

- Hapke, B. (1993). *Theory of Reflectance and Emittance Spectroscopy*.
  Cambridge University Press. ISBN 0-521-30789-9.

- Ahmad, S.P. & Franz, G.W. (1984). Atmospheric effects on remote
  sensing. In: *Remote Sensing Yearbook*, pp. 31–61. Butterworths.

## SEE ALSO

*[p.photomet](p.photomet.md),
[p.albedo](p.albedo.md)*

## AUTHOR

Yann Chemin

