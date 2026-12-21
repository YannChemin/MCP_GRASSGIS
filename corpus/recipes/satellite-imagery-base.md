# Satellite imagery base: Landsat TOAR/6S, Sentinel-2 ingest, semantic labels, cloud masks

Radiometric and ingest base layer for every RS workflow: Landsat DN → TOAR →
surface reflectance with `i.landsat.toar` + `i.atcorr`, Sentinel-2 download/import
with the `i.sentinel` toolbox, band naming and semantic labels, cloud/shadow masks.
Module flags verified against the local GRASS 8.6.0dev; local deviations noted.

## Landsat: i.landsat.toar

```bash
# MTL sidecar drives everything (dates, sun elevation, gain). Keep band basenames
# as imported by i.landsat.toar convention: <basename>.<band>
i.landsat.toar input=lc08.2023.337 output=toar.2023 \
               metfile=LC08_L2SP_..._MTL.txt sensor=oli8 method=dos1 -p
```

`method=uncorrected` = pure TOA reflectance; `dos1`…`dos4` = dark-object subtractions
(honest quick atmospheric correction for reflectance work on hazy scenes without 6S
metadata). `-r` emits at-sensor radiance instead. `sensor=` options in this build:
`mss1..mss5,tm4,tm5,tm7,oli8` — there is **no `oli9`**: for Landsat 9 the metadata
file drives the calibration (verify `i.landsat.toar -p` output before trusting gain
handling in your build; local html only mentions `oli8`).

## Landsat: full 6S with i.atcorr

`i.atcorr` runs one band per call (6S parameter file is per-band geometry/sensor):

```bash
# Parameter file: 22 lines describing geometry, sensor, atmosphere (see manual).
# Key: line 2 = month/day/hour GMT + lat/lon; line 3 = sensor code (e.g. 57=OLI b2)
i.atcorr input=toar.2023.2 range=0,1 -r \
         elevation=ned10m visibility=vis_map \
         parameters=6s_b2.txt output=sr.2023.2 -i

for b in 2 3 4 5 6 7; do
  i.atcorr input=toar.2023.$b range=0,1 -r parameters=6s_b$b.txt \
           elevation=ned10m output=sr.2023.$b
done
```

`-r` tells 6S the input is already reflectance (else it assumes radiance).
`elevation=` and `visibility=` accept rasters (spatially varying AOD) or scalars via
the parameter file. This is the slowest module in the toolbox — budget minutes per
band at 30 m.

## Sentinel-2: i.sentinel.download + i.sentinel.import

```bash
# settings file: two lines, username + password (Copernicus Data Space Ecosystem)
i.sentinel.download -l map=aoi producttype=S2MSI2A settings=sentinel.txt \
                    start=2026-06-01 end=2026-09-30 area_relation=Contains clouds=10
i.sentinel.download    map=aoi producttype=S2MSI2A settings=sentinel.txt \
                    start=2026-06-01 end=2026-09-30 clouds=10 limit=2 output=$HOME/gisdata/s2

# Dry run first: -p prints file list + projection match flag per band
i.sentinel.import -p input=$HOME/gisdata/s2 pattern="B(02_1|03_1|04_1|08_1|8A_2|11_2|12_2)0m"

# Actual import: -r reproject on the fly via r.import, -c cloud masks,
# -s shadow masks, -j writes per-band metadata json (incl. semantic labels)
i.sentinel.import input=$HOME/gisdata/s2 \
    pattern="B(02_1|03_1|04_1|08_1|8A_2|11_2|12_2)0m" \
    extent=region flags=rcsj register_output=s2_timeseries.txt
```

`register_output=` writes a `t.register`-ready file (map|start|end) — always use it;
hand-building timestamps from regexes is how off-by-one-day time series are born.

Sentinel-2 atmospheric correction: prefer L2A (`S2MSI2A`) products directly. For L1C
this install provides `i.sentinel_2.sen2cor input_file=<scene.SAFE> output_dir=...
sen2cor_path=<sen2cor binary>` (wrapper: sen2cor itself is an external ESA tool,
not bundled; verify it is on the machine before promising L1C→L2A). Older course
material says `i.sen2cor` — that module name does **not** exist here.

## Semantic labels and band renaming

Semantic labels (`S2_08`, `S2_8A`, `LANDSAT_8_B4`, ...) travel with the map and are
what `t.list order=semantic_label` and band-aware tools key on. There is no
`r.semanticlabel` module; it is a `r.support` parameter (verified):

```bash
# Bulk rename to semantic short names (g.copy keeps metadata incl. semantic label)
for pair in "T32ULB_20260614_B04_10m:red" "T32ULB_20260614_B08_10m:nir"; do
  g.copy raster="${pair%%:*},${pair##*:}"
done

# Or bulk math/rename with one r.mapcalc pass from a file:
sed 's/$/ = @/' exprs.txt | tr '@' ' ' > /dev/null   # build lines like: out = in
r.mapcalc file=bulk_renames.txt

# Set/repair semantic labels (also clears with -b)
r.support map=nir semantic_label=S2_08
r.support map=red semantic_label=S2_04
```

Query in Python: `gs.raster_info("nir")["semantic_label"]`.

## Cloud and shadow masks

```bash
# Option A: computed by import (-c/-s flags above) — vector polygons from scene metadata
# Option B: i.sentinel.mask physical estimation from reflectances (verified signature)
i.sentinel.mask blue=s2_b02 green=s2_b03 red=s2_b04 nir=s2_b08 \
                nir8a=s2_b8a swir11=s2_b11 swir12=s2_b12 \
                cloud_mask=clouds shadow_mask=shadows mtd_file=MTD_MSIL2A.xml \
                cloud_threshold=25000 shadow_threshold=5000 scale_fac=10000

# Make the exclusion zone and apply as inverse mask for all downstream work
v.patch input=clouds,shadows output=cloud_shadow
r.mask vector=cloud_shadow -i
```

Keep the mask as a *map*, applied with `r.mask` per work session — burning NULLs into
every band early destroys the ability to reprocess with a better cloud product.

## Pitfalls

- **Scale factors**: S2 L2A reflectance is 0–10000 (uint16 encoded), Landsat L2 is
  0–1. `i.vi` ratios cancel the scale, EVI's `+1` offset does **not** — see
  vegetation-indices.md. Normalize to 0–1 once (`r.mapcalc "sref = b_raw / 10000."`)
  and name maps accordingly.
- **`i.atcorr radiance vs reflectance`**: forgetting `-r` on TOAR-reflectance input
  runs 6S on values 0–1 interpreted as W/(m²·sr·nm) → garbage output that still
  "looks like" a map in [-1,1]. The color table will not warn you.
- **Pattern-based import**: `pattern="B0[48]"` matches B04/B08 in *both* R10m and R20m
  paths depending on the SAFE layout. Pin resolution in the pattern (e.g. `_10m`).
- **Reprojecting bands independently with r.import** can yield sub-pixel-grid drift
  between bands if `resolution=` differs per call. Import once with
  `extent=region resolution=region` against a pre-set aligned region.
- **Cloud mask scale_fac** must match the reflectance scaling of the imported bands
  (10000 for raw S2 L2A). With 0–1 reflectance the thresholds never trigger and
  you get an empty mask — which `r.mask vector= -i` happily turns into "mask nothing".
- **MTL/MTD files are per-scene, not per-product-type.** Reusing an MTL across scenes
  silently mis-calibrates sun elevation (1–2° = several % TOA reflectance error).

## Sources

- https://grasswiki.osgeo.org/wiki/SENTINEL
- https://grass.osgeo.org/grass-stable/manuals/addons/i.sentinel.html
- https://veroandreo.github.io/curso-grass-gis/unidad_2/exercise_sentinel2.html
- https://gismentors.github.io/grass-gis-workshop-jena/units/20.html
- https://training.gismentors.cz/grass-gis-irsae-winter-course-2018/units/19.html
- https://github.com/neteler/jupyter_sentinel2_grass_gis
- /usr/local/grass86/docs/html/i.landsat.toar.html, i.atcorr.html, i.sentinel.import.html, i.sentinel.mask.html, r.support.html
