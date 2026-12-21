# Raster storage and the raster engine

2D rasters are row-major files of *compressed rows* next to a binary header; the
engine (`lib/raster`) resolves the current computational region to row/col
windows, decodes rows on demand, coerces types, and layers NULL semantics on
top. This page: on-disk formats, the `Rast_*` I/O model, the row/segment access
helpers, the r.mapcalc/lib/calc pipeline, and 3D rasters. Symbols verified in
`grass/defs/raster.h` against install 8.6.0dev.

## Files on disk (per raster map, current mapset)

- `cellhd` — binary `struct Cell_head` (proj/zone; n/s/e/w/top/bottom;
  rows/cols; ns_res/ew_res/tb_res) + data-format integers (compression method,
  reclass flag, ...) via `lib/gis/{rd_cellhd.c,adj_cellhd.c}`. Both the map's
  own extent and its stored rows/cols live here — distinct from the current
  region.
- `cell` (`CELL` integer) and/or `fcell` (`FCELL`/`DCELL` float) — the cell
  data, one **compressed row per raster row** (row-major, not tiled; tiles are
  a 3D-only concept). Integer maps can carry a *reclass* indirection instead of
  data ("reclass map" pointing at a base map).
- `cell_misc/<map>/null` — run-length/bitmap NULL mask covering the whole map
  (`NULL_FILE` in `lib/raster/close.c:32`; written at close together with
  `quant` — `QUANT_FILE` — and format metadata). `cell_misc` is also home to
  map metadata like semantic labels (`lib/raster/raster_metadata.c`) and the
  map timestamp (via `G_write_raster_timestamp`, defs/gis.h:837). TODO verify
  exact sidecar filenames (`nullc` second file, `format`, ...): close.c:308–334.
- `cats`, `colr` (+ `colr2` shared alternative), `hist` — categories, color
  rules, history. Sibling elements of every map handle copy/rename
  (`lib/manage`).

## Row compression

Each row is stored as length-prefixed compressed segments; the codec id lives in
the cellhd. Available codecs (`lib/gis/cmpr*.c` + `compress.c`):
RLE (`cmprrle.c`), zlib, bzip2, LZ4 (`cmprlz4.c`), ZSTD (`cmprzstd.c`).
API: `G_compress`/`G_expand`/`G_compress_bound` and
`G_compressor_number`/`G_compressor_name` (grass/defs/gis.h:233–242).
`Rast_open_new` (defs/raster.h:460) picks the best available codec;
`Rast_open_new_uncompressed` (:461) — for `r.recover`-style surgery. Partially
written rows are encoded via `Rast__open_null_write` (:463) bookkeeping.

## The Rast_* I/O model

```c
int Rast_open_old(const char *name, const char *mapset);   /* defs/raster.h:446 */
void *Rast_allocate_input_buf(RASTER_MAP_TYPE);            /* :24 */
Rast_set_null_value(buf, ncols, DCELL_TYPE);               /* :421 */
for (row...) Rast_get_row(fd, buf, row, DCELL_TYPE);       /* :328 */
Rast_close(fd);                                            /* :102 */
```

- **Windowing vs map region**: reads are always *current region* pixels —
  `Rast_get_row` resamples/crops from the map's own grid (cellhd) to
  `Rast_window_rows()`/`Rast_window_cols()`. `Rast_get_row` applies the MASK;
  `Rast_get_row_nomask` (:324) skips it. `Rast_set_window(struct Cell_head *)`
  (:581) temporarily swaps the window — buffered rows are invalidated.
- Typed fast paths `Rast_get_c_row`/`Rast_get_d_row` (:329/331) skip per-cell
  coercion; generic form coerces both ways (`CELL->DCELL` widening is lossless,
  `DCELL->CELL` rounds). (*Names `Rast_get_c_raster_row` are legacy `G_*`
  spellings; TODO verify.*)
- NULLs are per-cell flags: `Rast_is_null_value(void*, RASTER_MAP_TYPE)`
  (:425) reads through the null mask transparently on `Rast_get_row`;
  outputs created with `Rast_open_new` start all-NULL.
- Colors: `Rast_read_colors`/`Rast_write_colors` (:198/257) round-trip the
  `colr` element (`struct Colors`, grass/colors.h);
  `Rast_get_row_colors` (:336) expands a row to RGB triples.
- Map metadata: `Rast_get_map_type` (:459) (CELL/FCELL/DCELL as stored),
  `Range`/`FPRange` via `Rast_read_range`/`Rast_read_fp_range`
  (pygrass `RasterAbstractBase.read()` shows the canonical trio:
  `Rast_get_cellhd` + ranges).

## Random access: rowio and segment

Sequential `Rast_get_row` is O(1) per row but re-decodes per call. For
multi-pass algorithms:

- `lib/rowio` — LRU cache of decoded rows over a raster fd:
  `Rowio_setup(fd, nrows, len, n, read_cb, write_cb)` then `Rowio_get(row)`
  (grass/defs/rowio.h:4–10). This is what r.mapcalc's `map.c` uses for
  multi-map expressions and `pygrass.RasterRowIO` wraps.
- `lib/segment` — generic random-access 2D (or flattened ND) array on disk with
  a tile cache: `Segment_format` then `Segment_open`/`Segment_init` and
  `Segment_get(x,y)`/`Segment_put` (grass/defs/segment.h). Use for in-place
  neighbourhood filters, region growing, connected components. `pygrass
  RasterSegment` wraps it.

## r.mapcalc and lib/calc

- `raster/r.mapcalc/` = a flex/bacc parser (`mapcalc.l`, `mapcalc.y`,
  generated `mapcalc.tab.c`) + per-expression pieces (`expression.c`,
  `function.c`, `evaluate.c`) + region data access (`map.c` 2D, `map3.c` for
  `r3.mapcalc`) + functions (`xarea.c`, `xcoor.c`, `xres.c`, `xrowcol.c` and 3D
  twins).
- The operator/evaluator kernel is **lib/calc** (grass/calc.h): one source per
  primitive (`xadd.c` ... `xpow.c`, `xif.c`, `xisnull.c`, `xnull.c`, `xrand.c`,
  aggregators `xmin/xmax/xmedian/xmode.c`, bit ops `xbitand.c` ...). Both
  r.mapcalc and r3.mapcalc compile expressions down to a postfix program of
  these ops and evaluate it row-wise.
- Map references: `name` (search path), `name@mapset` (explicit mapset);
  reclass/quant maps transparently resolve to base data; `"..."` double quotes
  mark label (string) expressions vs `null()`/floats. The leading-`=` form
  (`=@mapset:...`) forces raw map identity in reclass chains — TODO verify
  exact semantics for `=map@mapset`.
- `gs.mapcalc` feeds expressions over stdin (`r.mapcalc file=-`) with
  `string.Template` substitution and `seed=`/`nprocs=` pass-through
  (`grass/script/raster.py:111`).

## 3D rasters (r3)

- Volume maps live in their own element (grid3-style directory with header +
  compressed **tiles**, not rows) — `Rast3d_*` API (grass/raster3d.h,
  defs/raster3d.h) with an LRU tile cache: `Rast3d_cache_new`
  (defs/raster3d.h:5–7), `Rast3d_cache_lock` (:14), plus open/get/put value
  calls (spellings TODO verify — modern prefix `Rast3d_*`, old docs `G3d_*`).
- Types are FCELL/DCELL only (`G_OPT_R3_TYPE`: "Type (FCELL or DCELL) of a new
  created raster3d map"); tile size is an interface option
  (`G_OPT_R3_TILE_DIMENSION`), compression `G_OPT_R3_COMPRESSION` — memory use
  maps to `MEMORYMB` gisenv var.
- Region for volumes extends `struct Cell_head` with top/bottom + t-b res —
  same WIND file, `rows/cols` plus depths; `r3.mapcalc` reuses lib/calc.
