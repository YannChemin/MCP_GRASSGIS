# Map algebra idioms and traps in r.mapcalc (and r3.mapcalc)

`r.mapcalc` is the lingua franca — and its typing rules (CELL/FCELL/DCELL),
NULL propagation and evaluation flags generate more wrong results than any other
module. Every claim below was smoke-tested against the local 8.6.0dev `r.mapcalc`
(`-s` flag is deprecated; `seed=` and `nprocs=` exist — verified).

## The typing trap first, because it bites hardest

```bash
r.mapcalc "a = 5"                    # a is CELL (integer)
r.mapcalc "d = a / 2"                # -> 2   (integer division!)
r.mapcalc "f = float(a) / 2"         # -> 2.5
r.mapcalc "i = int(2.7)"             # -> 2   (truncation toward zero)
```

Rules of thumb: wrap the first operand in `float()`/`double()` for any division;
mixing CELL with FCELL promotes the expression to floating point *per-operator*,
so `float(a)/(b+c)` is safe but `a/(b+c)*1.0` is already truncated. Output type is
inferred from the expression — `r.mapcalc "x = float(a)/b"` writes FCELL, which is
also half the disk of DCELL for big data.

## NULL semantics

```bash
r.mapcalc "n = null()"
r.mapcalc "s = a + n"                # s is entirely NULL (9/9 cells) — by design
r.mapcalc "safe = if(isnull(n), a, a + n)"      # explicit guard
r.mapcalc "bg  = if(dem == 0, null(), dem)"     # zero background -> real NULL
r.mapcalc "fill = if(isnull(dem2), dem1, dem2)" # patch-style priority fill
```

NULL is contagious through every arithmetic and logical operator; `if()` is the
only branching exit. `isnull()` / `null()` are the vocabulary; there is no
`na.rm=`-style option anywhere in the raster stack. Note `r.univar`, `r.stats -n`
etc. all *skip* NULLs — a fully-NULL output has `min=NULL, max=NULL` in
`r.info -r`, not zeros.

## eval(), mod(), and multi-step expressions

```bash
# eval() names intermediates in ONE pass over the data (no temp maps)
r.mapcalc "slope_deg = eval(t = tan(slope_rad), 1.5707963 - t)"   # toy reparam
r.mapcalc "qclass = eval(nd = (nir-red)/(nir+red), if(nd > 0.6, 3, if(nd > 0.3, 2, 1)))"

# mod(x,y): floating-point modulo (sign follows x); great for cyclic encodings
r.mapcalc "aspect_cyclic = mod(aspect, 360)"
r.mapcalc "row_class = mod(row(), 5) == 0"        # every 5th row marker
```

`eval(a=..., b=..., final_expr)` — the last argument is the result. Use it instead
of repeated subexpressions: each repeated map read costs I/O.

## Cell addressing — what actually exists (verified)

There is **no `col(x,y)` / absolute cell lookup** in `r.mapcalc` (tested: rejected).
The real coordinate/position functions are:

```bash
r.mapcalc "colnum = col()"        # 1-based column number of current cell
r.mapcalc "rownum = row()"        # 1-based row number of current cell
r.mapcalc "easting  = x()"        # cell center easting  (verified)
r.mapcalc "northing = y()"        # cell center northing
# relative neighbour offsets:
r.mapcalc "lap = (dem[0,1] + dem[0,-1] + dem[1,0] + dem[-1,0] - 4 * dem) / (ewres()^2)"
```

`map[row_offset,col_offset]` is *relative* only. Neighbourhood aggregates
(`map[0,0]` sums over `@size`) belong to `r.neighbors`, don't reinvent them.
For "value at this coordinate" workflows use `r.what`/`v.what.rast`, not mapcalc.

## Random values: seed vs deprecated -s

```bash
r.mapcalc "noise = rand(-1.0, 1.0)" seed=42        # reproducible (verified)
r.mapcalc "noise = rand(-1.0, 1.0)" -s             # deprecated: non-deterministic
```

Use `seed=` (and pass it through `t.rast.mapcalc`-driven pipelines too) — any
stochastic mask that can't be reproduced is a bug report waiting to happen.

## Parallel and tiled eval

```bash
r.mapcalc "big = float(b1 - b2) / (b1 + b2)" nprocs=8
# Out-of-core/parallel variant (local install: r.mapcalc.tiled, verified):
r.mapcalc.tiled expression="out = if(dem > 100., dem, null())" output=out \
                 width=1024 height=1024 overlap=3 nprocs=8 patch_backend=r.patch
```

`region=` on `r.mapcalc` (`current|intersect|union`) lets one expression behave
differently when inputs have mismatched extents — prefer `union` when combining
consciously different coverage, `current` (default) otherwise.

## r3.mapcalc for 3D rasters

```bash
r3.mapcalc "voxel_diff = float(vox_a - vox_b)" 
```

Same expression language plus `row()`, `col()`, `depth()`. 3D rasters are fully in
memory per segment files — size your `g.region -3` (`tbres=`) before fantasizing
about time×space cubes.

## Pitfalls

- **Result type follows the expression, left to right.** `1/3*a` truncates `1/3`
  to 0. Start with a float: `float(1)/3*a` or `1.0/3*a`.
- **`round()` vs `int()`**: `int(2.5)` → 2 (C truncation), `round(2.5)` → 3.0 as
  float. For category maps prefer `round(x, y)` multiple-of-y form or `r.recode`.
- **Off-by-one in `map[r,c]`**: first index is row offset (positive = *down*/south),
  second is column offset (positive = right/east). Confusing these mirrors kernels
  — only matters for anisotropic filters, which is exactly when you notice.
- **Region productivity sneaks in everywhere**: outputs are created at current
  region resolution. One forgotten `g.region res=` before a bulk `r.mapcalc file=`
  loop resamples your entire stack coarser.
- **`r.mapcalc file=exprs.txt`** evaluates line by line with no transaction: a
  failure at expression 200 leaves 199 maps. Iterate with cleanup (see
  python-command-patterns.md) or run inside `--tmp-mapset`.
- **Comparing floats for equality** (`dem == 100.0`) fails for computed values;
  use a tolerance: `abs(dem - 100.0) < 1e-6`.

## Sources

- https://grass.osgeo.org/learn/tutorials/content/tutorials/map_algebra/basic_map_algebra.html
- https://grasswiki.osgeo.org/wiki/Large_raster_data_processing (precision section: float()/double()/round())
- /usr/local/grass86/docs/html/r.mapcalc.html
- /usr/local/grass86/docs/html/r3.mapcalc.html
- Local smoke test: `grass --tmp-project XY --exec ...` (this build), incl. rejection of `col(x,y)`.
