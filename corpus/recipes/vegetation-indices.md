# Vegetation and spectral indices: i.vi, hand-rolled formulas, hyperspectral

`i.vi` covers the classic broadband indices; anything with red-edge, narrowband or
non-standard coefficients you write yourself with `r.mapcalc` — or use the local
hyperspectral addon `i.hyper.indices` (source at `~/dev/i.hyper.indices`). Focus here
is on coefficient and scaling traps, which is where EVI/SAVI results usually die.
Verified against GRASS 8.6.0dev.

## i.vi — classic indices, correct inputs

```bash
# NDVI from surface reflectance (scale cancels in the ratio)
i.vi output=ndvi viname=ndvi red=sref_red nir=sref_nir

# EVI needs blue; coefficients in i.vi are fixed G=2.5, C1=6, C2=7.5, L=1
i.vi output=evi viname=evi red=sref_red nir=sref_nir blue=sref_blue

# SAVI (soil line) and MSAVI2
i.vi output=savi viname=savi red=sref_red nir=sref_nir soil_line_slope=1.0 soil_line_intercept=0.0
i.vi output=msavi2 viname=msavi2 red=sref_red nir=sref_nir
```

Full `viname` list in this build (verified):
`arvi, ci, dvi, evi, evi2, gvi, gari, gemi, ipvi, msavi, msavi2, ndvi, ndwi, pvi,
savi, sr, vari, wdvi`. `band5=`/`band7=` feed GARI/GEMI-style indices that need extra
channels; `storage_bit` affects integer backscaling of some outputs.

## Hand-rolled indices with r.mapcalc

When you need EVI with your own L, EVI2, NDMI, or a normalized difference over
red-edge, write it out — and write `float()` explicitly:

```bash
# NDVI, explicit float (see Pitfalls on integer maps)
r.mapcalc "ndvi = float(nir - red) / (nir + red)"

# EVI with L=1, C1=6, C2=7.5, G=2.5 on 0-1 reflectance
r.mapcalc "evi = 2.5 * (nir - red) / (nir + 6.0 * red - 7.5 * blue + 1.0)"

# SAVI with adjustable L
r.mapcalc "savi_l05 = 1.5 * (nir - red) / (nir + red + 0.5)"

# EVI2 (no blue band, e.g. MODIS-NDVI-only archives)
r.mapcalc "evi2 = 2.5 * (nir - red) / (nir + 2.4 * red + 1.0)"
```

Normalize Sentinel-2 once, at the top of the chain:

```bash
r.mapcalc "sref_red  = b04_raw / 10000."    # L2A scaling
r.mapcalc "sref_nir  = b08_raw / 10000."
r.mapcalc "sref_blue = b02_raw / 10000."
```

## Hyperspectral / narrowband: i.hyper.indices (local addon)

Local source tree `~/dev/i.hyper.indices` (script `i.hyper.indices.py`; internal
module text says `i.indices.hyper`). Not installed in this GRASS build — install
with `g.extension extension=i.hyper.indices url=$HOME/dev/i.hyper.indices`.
It computes 86+ indices and matches bands to required wavelengths numerically,
so naming is irrelevant — wavelengths are the contract (example from the tree):

```bash
# List indices and themes (vegetation, pigments, metabolism, biochemistry,
# water, soil, urban, stress, materials -> 86+ formulas)
i.hyper.indices -l

# Red-edge / pigment indices from a hyperspectral cube's selected bands,
# wavelengths in nm in the same order as input maps
i.hyper.indices input=b450,b550,b670,b750,b850 \
                wavelengths=450,550,670,750,850 \
                output_prefix=crop indices=ARI1,CRI550,MARI,REIP

# Or from a 3D raster whose Z slices are spectral bands
i.hyper.indices input3d=hyper_cube band_wavelengths=400,410,...,2500 \
                output_prefix=field theme=vegetation -n    # -n normalizes to 0-1
```

Emit sources are inside the source tree (`SpectralIndex` records: formula lambda,
required band wavelength windows, reference), so this recipe and the addon can't
drift apart — read `~/dev/i.hyper.indices/i.hyper.indices.py` for the authoritative
formula list when a result looks odd.

## EVI / SAVI coefficient pitfalls (read this before comparing literature values)

- **EVI offset `+1` assumes 0–1 reflectance.** On raw S2 (0–10000) the `+1` is a
  rounding error and EVI collapses toward scaled NDVI. On 0–100 DN it's noise.
  Huete 2002's G=2.5, C1=6, C2=7.5, L=1 is a *default tuned for MODIS*; for
  Sentinel-2/OLI several papers re-fit C1≈4–8. If you compare EVI across sensors,
  state coefficients in the map history: `r.support map=evi history="EVI G=2.5 C1=6 C2=7.5 L=1"`.
- **SAVI L (soil adjustment)**: 0.5 dense veg, 0.25 intermediate, 0 bare. Using
  `soil_line_slope/intercept` in `i.vi` only affects `msavi`/`pvi` — plain `savi`
  hardcodes L=0.5. For custom L use the `r.mapcalc` form above.
- **ARVI gamma and GEMI nonlinearity**: GEMI is not normalized to [-1,1]; never
  compare it to NDVI thresholds. `i.vi`'s `storage_bit` rescaling can additionally
  shift integer outputs — prefer float maps and skip `storage_bit` games.
- Keep inputs in one scale and one semantic naming scheme (`sref_*` = 0–1 surface
  reflectance; `toar_*` = 0–1 TOA) — mixing toar and sref in one EVI is a common
  silent error after partial atmospheric correction.

## Pitfalls

- **Integer input maps truncate ratios.** A CELL (integer) `red`/`nir` pair with
  `float()` wrapper is fine; without it, and with integer literals, `a / b` floors.
  See map-algebra.md. NDVI from DN-scaled integer bands without `float()` gives a
  stepped 0/1 map.
- **NULL semantics in denominators**: `float(x)/(nir+red)` yields NULL where
  `nir+red == 0` (background 0, not NULL, in some Landsat collections). Mask or
  convert zero background to NULL first.
- **Regions**: `i.vi` runs on the current region at current resolution. Mixing
  10 m red with 20 m nir silently resamples nothing — you get a region-shaped
  crop of whichever grid the region holds. Align all bands
  (`g.region raster=sref_red res=10 align=sref_red`) or resample explicitly.
- **`i.vi` vs custom EVI won't bit-match** if `i.vi`'s coefficient vintage differs
  from yours; pick one and document it in the map history.

## Sources

- https://grass.osgeo.org/learn/tutorials/content/tutorials/remote_sensing_visualization/GRASS_remotesensing.html
- https://veroandreo.github.io/curso-grass-gis/unidad_2/exercise_sentinel2.html
- https://gitlab.com/veroandreo/maie-procesamiento
- /usr/local/grass86/docs/html/i.vi.html
- /home/yann/dev/i.hyper.indices/i.hyper.indices.md, i.hyper.indices.py
