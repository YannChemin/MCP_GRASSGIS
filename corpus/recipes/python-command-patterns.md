# Python command patterns: grass.script, region discipline, notebooks, parallel sessions

The call idioms that make GRASS scripting safe: `run_command`/`parse_command`/
`read_command`, flag handling, `CalledModuleError`, computational-region save &
restore (`use_temp_region`/`region_env`), `grass.jupyter` setup, and running many
sessions concurrently with `--exec --tmp-mapset` without GIS_LOCK wars.

## The call family (know which one you need)

```python
import grass.script as gs

gs.run_command("r.slope.aspect", elevation="dem", slope="slope", nprocs=8)   # exit code / GCP
info = gs.parse_command("g.region", flags="g")       # key=value -> dict
txt  = gs.read_command("r.univar", map="ndvi", format="json")                # stdout -> str
gs.write_command("r.colors", map="ndvi", rules="-", stdin="0% 255:0:0\n100% 0:255:0\n")
proc = gs.feed_command("v.colors", map="cloud", rules="-")                   # stream stdin
proc.stdin.write(b"1 0:0:255\n"); proc.stdin.close(); proc.wait()
```

- `run_command` = fire and wait; `read_command` = capture stdout; `parse_command`
  = read + `key:val`/`key=val` parse (for `g.region -g`, `r.info -g`, `t.info -g`).
- For pipelines of C-modules also see `pipe_command`/`start_command`.
  stderr is **not** captured by these — wrap `start_command(..., stderr=gs.PIPE)`
  when you need warnings (progress parsing trick: `GRASS_MESSAGE_FORMAT=gui`).

## Flags and Python keywords

```python
gs.run_command("r.univar", map="ndvi", flags="eg")          # multiple flags: one string
gs.run_command("g.copy", raster=("old_name", "new_name"))   # tuples -> from,to pairs
gs.run_command("r.rescale", input="dem", output="dem8",     # reserved word -> trailing _
               from_="0,3000", to="0,255")
gs.run_command("r.resamp.bspline", input="sp", output="sp_s", lambda_=0.1)
```

`from` and `lambda` become `from_`/`lambda_` (PEP8 trailing underscore). Passing a
list where a comma-separated value is expected works (`type=["rast","vect"]`).

## Error handling

```python
from grass.exceptions import CalledModuleError

try:
    gs.run_command("r.fillnulls", input="dem", output="dem_f", method="rst")
except CalledModuleError as e:
    # module failed: parse / log / fall back (e.g. to method=bilinear)
    gs.warning(f"r.fillnulls rst failed: {e}; falling back to bilinear")
    gs.run_command("r.fillnulls", input="dem", output="dem_f", method="bilinear")
```

Check existence with `gs.find_file("dem", element="cell")["file"]` / `gs.list_strings`
instead of try/except on every call, and use `overwrite=` explicitly — or run in a
`--tmp-mapset` where overwrites are yours alone.

## Region discipline: save, narrow, restore — always in pairs

```python
# Way 1: temporary region, auto-restored at interpreter exit
gs.use_temp_region()                      # also registers atexit restore
gs.run_command("g.region", raster="dem_tile", res=5, align="dem_tile")
...                                       # all computations on the tile
gs.del_temp_region()                      # restore early if you can

# Way 2: per-call region environment (no global mutation at all)
env = gs.region_env(region="detail")      # or raster=..., res=...
gs.mapcalc("patch_relief = ...", ..., env=env)
gs.run_command("r.neighbors", input="dem", output="dem_f3", size=3, env=env)

# Reading the current region as a dict:
reg = gs.region()          # keys: n,s,e,w,nsres,ewres,rows,cols,...
```

For a per-mapset "processing envelope" remember `g.region save=` + `g.region region=`.

## Notebooks: grass.jupyter

```python
import grass.jupyter as gj
gj.init()          # 8.x name; gj.setup() is the older alias — inside an existing
                   # session started by `jupyter nbclassic` w/ kernel or via
                   # `grass --exec jupyter ...`; from scratch use SessionIPython-style
                   # startup scripts (see tutorial "Get started with GRASS & Python")

m = gj.Map()                       # static map object -> PNG render
m.d_rast(map="ndvi"); m.d_vect(map="streams"); m.d_legend(raster="ndvi"); m.show()

im = gj.InteractiveMap(tiles="OpenStreetMap")   # folium-backed
im.add_raster("ndvi", opacity=0.6); im.add_vector("streams"); im.show()

ts = gj.TimeSeriesMap()            # drives g.gui.animation-like output
ts.add_raster_series("ndvi_2026", fill_gaps=True); ts.show()
ts.save("ndvi_2026.gif")
```

`gj.Map(use_region=True)` respects the computational region; the default renders
at each map's region — set `g.region` first for composed figures.

## Parallel GRASS sessions

```bash
# N independent workers: each gets its own throwaway mapset in the real project
for tile in $(cat tiles.txt); do
  grass --tmp-mapset /grassdata/myproject/ --exec \
        python3 process_tile.py "$tile" &
done; wait
```

```python
# inside workers: write only into your own mapset; read shared inputs with @mapset
gs.run_command("r.neighbors", input=f"dem@PERMANENT", output="dem_f")   # OK read
```

Rules: (1) each concurrent `--exec` must target a **different mapset**
(`--tmp-mapset` guarantees one); (2) never write `PERMANENT`; (3) reading the same
maps concurrently is safe; (4) mapset locks — a second session on the same mapset
dies with "GIS_LOCK" errors; `grass --timeout 120 ...` waits instead of failing,
which is what you want for schedulers, not for deadlocks. Passing `WIND_OVERRIDE`/
`GRASS_REGION` env vars to each worker keeps region bugs out of parallel loops.

## Pitfalls

- **`gs.parser()` scripts need `#%option` headers** and `if __name__ == "__main__":
  options, flags = gs.parser()`. Without `g.parser`, options/flags globals don't exist.
- **Module output parsing on the fly**: `parse_command("r.univar", flags="g")` is
  deprecated-flag territory in 8.5+; prefer `format=json` and `json.loads()`.
- **Temporary maps**: register every temp name and `g.remove -f type=raster name=...`
  in `atexit` cleanup (pattern in the wiki page below); `--tmp-mapset` cleans
  everything but is per-process.
- **Long options in Python are kwargs — underscore convention**: `overwrite=True`,
  not `--overwrite`; `quiet=True`, `verbose=True` similarly.
- **`grass.jupyter` figures cache**: re-run `gj.Map()` after changing colors, or you
  will screenshot yesterday's PNG (rendered files are reused while valid).
- **Thread vs process**: `nprocs=` parallelizes inside one module; Python `threads`
  around `run_command` buys nothing (GIL-free but module-bound processes are fine —
  use `concurrent.futures.ProcessPoolExecutor` only with separate mapsets).

## Sources

- https://grasswiki.osgeo.org/wiki/GRASS_Python_Scripting_Library
- https://grass.osgeo.org/learn/tutorials/content/tutorials/get_started/fast_track_grass_and_python.html
- https://grass.osgeo.org/learn/tutorials/content/tutorials/external/GRASS_for_EO_in_Jupyter.html
- https://grass.osgeo.org/learn/tutorials/content/tutorials/numpy_integration/grass_numpy_integration.html
- https://grasswiki.osgeo.org/wiki/Unleash_the_power_of_GRASS_GIS_at_US-IALE_2017 (scripting section)
- /usr/local/grass86/docs/html/g.parser.html, /usr/local/grass86/docs/html/variables.html
- /usr/local/grass86/etc/python/grass/jupyter/ (verified importable: init, Map, InteractiveMap, TimeSeriesMap, ...)
