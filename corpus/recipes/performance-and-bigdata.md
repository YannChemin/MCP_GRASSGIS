# Performance and big data: region-first optimization, tiling, zero-copy, export options

Where GRASS actually spends time on continental data: cache-sized imports, region
economy, linking instead of copying, tiled out-of-core evaluation, exchange-format
creation options, and an honest list of memory-hungry modules plus their knobs.
Verified surface: `r.tile`, `r.mapcalc.tiled`, `r.external(-out)`, `r.out.gdal` on
8.6.0dev.

## 1. Region is your first optimization pass

Every raster op runs over the *current region*, not over the map. Shipping workflow:

```bash
g.region raster=dem res=10 align=dem        # deterministic grid for a product line
g.region save=study_envelope                # fast rollback after exploratory zooms
g.region -p; g.region -m                    # cell count + geodesic resolution check
# and per task:
g.region zoom=plot_box res=1 align=dem      # cheap subset for wall-clock tests
```

A 55-billion-cell region with local-sized maps still scans region rows of NULL.
Trim before you profile.

## 2. Import: pay for cache once

```bash
# memory= is the GDAL cache in MB. Over NFS this is the difference between
# 77 h and 1.5 h for a 24 GB GeoTIFF (real benchmark, see Sources):
r.in.gdal input=eudem_25m.tif output=eudem memory=2000

# Or don't copy at all (read-only analysis on native-CRS data):
r.external input=continental.vrt output=elev_link
# -r builds a fast link without computing data range (instant link, lazy stats)
r.external -r input=big.tif output=big_link

# Internal VRT-style mosaic without gdalbuildvrt:
r.buildvrt input="$(g.list type=raster pattern='tile_*' separator=comma)" output=tiles_vrt
```

But measure: random access across a huge linked VRT on spinning/network storage can
be *slower* than a native copy (see Discourse "Large Grass Raster Notes").

## 3. Tiling and out-of-core compute

```bash
# Split for cluster/HPC chunking (width/height in cells; overlap for neighbourhood ops)
r.tile input=elev_link output=elev_tile width=4096 height=4096 overlap=32

# Out-of-core, parallel mapcalc over tiles (verified module: r.mapcalc.tiled here)
r.mapcalc.tiled expression="slope_ok = if(slope < 15., 1, null())" output=slope_ok \
                 width=2048 height=2048 overlap=1 nprocs=8 processes=8 \
                 patch_backend=r.patch
```

Note upstream: `r.mapcalc` itself takes `nprocs=`; neighbourhood modules
(`r.neighbors`, `r.resamp.filter`, `r.resamp.stats`, `r.slope.aspect`, `r.patch`,
`r.series`, `r.univar`) run threaded. The `itertools` of GRASS parallelism at the
*task* level is N × `grass --tmp-mapset ... --exec worker.py tile=$t` (see
batch-and-automation.md).

## 4. Exchange without duplication: r.external.out + r.out.gdal creation options

```bash
# All raster outputs of a pipeline go straight to tiled compressed GeoTIFF
r.external.out directory=/scratch/out format=GTiff extension=tif \
                options="COMPRESS=DEFLATE,ZLEVEL=6,TILED=YES,BIGTIFF=IF_SAFER"
r.mapcalc "ndvi = float(nir-red)/(nir+red)"    # written as /scratch/out/ndvi.tif
r.external.out -r                               # back to native GRASS output

# Or one-shot export with explicit RDtype and nodata contract:
r.out.gdal input=ndvi output=ndvi.tif format=GTiff type=Float32 \
           createopt="COMPRESS=DEFLATE,ZLEVEL=9,TILED=YES" nodata=-9999
```

`TILED=YES` matters twice: partial reads later (tiling/WMS pipelines) and write
parallelism. `COG` format= builds cloud-optimized GeoTIFF directly.

## 5. Memory-hungry module list (and their actual knobs)

| module | why | knob |
|---|---|---|
| `r.watershed` | whole-map A^T least-cost sweeps | `memory=`, `-m` disk swap; or `r.watershed.opencl` (local, GPU; verified here) |
| `v.surf.rst` | RST segments + quadtree over all points | `segmax=`, `npmin=` (segment size, RAM proxy), tile the input points spatially |
| `r.resamp.rst` | same engine | `overlap=`, split by region tiles |
| `i.atcorr` | 6S LUT + image stats per band | no memory param — reduce region or band count per run |
| `i.segment` | region-growing queue of whole image | `memory=`, `iterations=` |
| `r.in.pdal`/`r.in.xyz` (binned) | histogram accumulators per cell | region size, `percent=` multi-pass |
| 3D rasters (`r3.*`) | fully materialized voxels; each CELL/FCELL 4/8 B * nx*ny*nz | `g.region -3` z resolution — cost explodes linearly in `tbres` cells |

Precision trick straight from the wiki: `float(x)` (FCELL, 4 B) instead of DCELL
halves cache pressure for ratio stacks; scale-and-round to CELL for delivered
classification-grade data.

## 6. The mundane killers

```bash
ulimit -n 4096       # "Too many open files": r.series/r.patch over hundreds of maps
                     # (each raster opens 2 fds: cell + nullbitmap). r.series has
                     # file_limit= / -z on r.series to close what it can.
r.info -r map=huge   # metadata-only sanity checks instead of r.univar for min/max
```

OpenMP threading had correctness issues historically — spot-check `nprocs=1` vs
`nprocs=8` outputs on a window before unleashing on continental size.

## Pitfalls

- **`r.external` output maps of *algorithms* still materialize in GRASS native
  format** (unless `r.external.out`); linking only helps *inputs*. Configure both
  sides of the pipeline.
- **Linked inputs + region larger than file** scans NULL outside the file cheaply,
  but the *output* is allocated at region size. Wasted multiplication is a region bug.
- **`memory=` is per-module-run**, not per-session budget; N parallel workers ×
  `memory=3000` = OOM. Divide the budget in your launcher.
- **DCELL accumulation in `r.series method=sum` over 10⁴ maps** accumulates error and
  RAM; aggregate in two passes (sum per decade of maps, then sum the sums).
- **`r.tile` overlap for focal ops must exceed the neighbourhood radius** in cells
  (r.neighbors size=5 → overlap=2), else seams appear exactly at tile borders and
  only in the statistics.
- **Statistics caching**: `r.external` computing exact min/max on link (the slow part
  of linking 55-billion-pixel VRTs) can be skipped with `-r`/`-m` — know which tools
  then show empty ranges.

## Sources

- https://grasswiki.osgeo.org/wiki/Large_raster_data_processing
- https://grasswiki.osgeo.org/wiki/GRASS_GIS_Performance
- https://discourse.osgeo.org/t/grass-user-large-grass-raster-notes/143126
- https://discourse.osgeo.org/t/grass-dev-significant-r-in-gdal-speed-up-predefined-300-mib-as-default-cache-size/78975
- https://grass.osgeo.org/learn/tutorials/content/tutorials/parallelization/SIMWE_parallelization.html
- /usr/local/grass86/docs/html/r.tile.html, r.mapcalc.tiled.html, r.external.html, r.external.out.html, r.out.gdal.html
