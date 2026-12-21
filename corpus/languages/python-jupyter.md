# python-jupyter: notebook maps and rendering

`grass.jupyter` (`~/dev/grass/python/grass/jupyter/`) renders GRASS maps into
notebooks: static PNG maps from `d.*` display modules, 3D maps through
`m.nviz.image`, animated series, and ipyleaflet web maps. It drives the same
`lib/display` + driver pipeline as `d.mon`, writing images to files instead of a
screen, so it works headless (no X, no wx). Verified against the 8.6.0dev tree;
older tutorials mention `render()`/`overlay()` methods that have since changed —
see caveats.

## Session setup

```python
import grass.jupyter as gj
gj.init("/path/to/grassdata/myproject", mapset="PERMANENT")   # setup.py:135
```

- `gj.init(path, location=None, mapset=None, grass_path=None)` wraps
  `grass.script.setup.init` and registers a `_JupyterGlobalSession`
  (setup.py:39) tracking the active session; `switch_mapset(path, ...)` /
  `finish()` let one notebook hop between mapsets safely.
- `_set_notebook_defaults()` (setup.py:22) adjusts matplotlib/IPython display
  defaults for inline output. Per-map `env=` isolation means several `Map`
  objects can render without interfering.

## Map (2D)

```python
m = gj.Map(width=600, height=400)
m.d_rast(map="elev")            # any d.* tool: d_rast, d_vect, d_legend, ...
m.d_legend(raster="elev")
m.show()                        # inline IPython.display.Image
m.save("map.png")               # shutil.copy of the rendered file
```

- `Map` (map.py:26) exposes `d_*` tools dynamically: `__getattr__`
  (map.py:176) resolves names via `ToolFunctionResolver(..., allowed_prefix="d_")`
  and dispatches to `run(tool_name_, **kwargs)` (map.py:158), which calls
  `grass.tools.Tools(env=...).run(...)`. Non-`d` tools raise `ValueError`.
- Each `run()` consults `region_manager` (`RegionManagerFor2D`,
  region.py:121): `set_region_from_command()` adopts the region implied by the
  tool args (e.g. `map=`) and `adjust_rendering_size_from_region()` keeps
  width/height consistent; the manager restores the user's region afterwards —
  so repeated `m.d_rast(...)` calls accumulate layers region-consistently.
- `filename` property returns the PNG path (temp file kept alive with the
  object when none was given); `show()` lazy-imports IPython.

## Map3D

```python
m3 = gj.Map3D(width=700, height=500)
m3.render(elevation_map="elev", color_map="landcover", perspective=20)
m3.show(); m3.save("scene.png")
```

`Map3D` (map3d.py:26) requires `render(**kwargs)` — it shells out to
`m.nviz.image` (the ogsf/nviz engine driven headlessly); no dynamic `d_*` here.
`RegionManagerFor3D` (region.py:281) pins the 3D region before rendering.

## SeriesMap / TimeSeriesMap

```python
s = gj.SeriesMap(width=500, height=400)      # seriesmap.py:20
s.add_rasters(["ndvi_1", "ndvi_2"]); s.add_names(["t1", "t2"])
s.render(); s.show()                          # IPython slider widget
s.save("series.gif")                          # save_gif (utils.py:456)

ts = gj.TimeSeriesMap()                       # timeseriesmap.py:73
ts.add_raster_series("ndvi_strds", fill_gaps=True)   # or add_vector_series
ts.d_legend(raster="ndvi_1")                  # legend drawn per frame :190
ts.render(); ts.show(slider_width="400px"); ts.save("anim.gif")
```

- Both derive from `BaseSeriesMap` (baseseriesmap.py): `render()` (:119)
  renders each frame (`_render_worker`, parallelized with
  `get_number_of_cores`), `show(slider_width=None)` builds an ipywidgets
  slider over the frames, `save(...)` writes GIF/sequence via `utils.save_gif`.
- `TimeSeriesMap` needs TGRASS registered data (see
  [python-temporal.md](python-temporal.md)); `fill_gaps=True` stretches map
  validity to the STDS granularity.

## InteractiveMap (ipyleaflet)

```python
im = gj.InteractiveMap(width=700)            # interactivemap.py:225
im.add_raster("ndvi", title="NDVI")          # -> Raster Layer :110
im.add_vector("plots", title="plots")        # vector -> GeoJSON overlay
im.add_layer_control()
im.setup_drawing_interface()                 # InteractiveDrawController :713
im.show(); im.save("map.html")
```

- `Layer`/`Raster`/`Vector` (interactivemap.py:73/110/170) render data into
  overlays through `ReprojectionRenderer` (reprojection_renderer.py): maps are
  redrawn in a temporary WGS84 lat/lon project (`utils.setup_location` +
  `set_target_region`, utils.py:308/329) because leaflet needs EPSG:4326.
- Interactive controllers: `InteractiveRegionController`
  (computational region from a drawn rectangle — `setup_computational_region_interface`),
  `InteractiveDrawController` (GeoJSON draw tools, `utils.save_vector`),
  `InteractiveQueryController` (click query: `query_raster`/`query_vector` ->
  styled HTML popups via `utils._style_table`).
- ipyleaflet/ipywidgets are imported lazily; `show()` works only in a live
  notebook kernel — for static export use `save()` (self-contained HTML).

## Headless use (CI, batch)

- Rendering needs no display manager: everything runs through the display
  library's immediate mode (`GRASS_RENDER_IMMEDIATE=png` or `cairo`,
  `GRASS_RENDER_FILE` per map object — the drivers `lib/pngdriver` /
  `lib/cairodriver` write the file directly). Safe under
  `grass --tmp-project XY --exec python3 script.py`.
- Do not use `show()` headless (needs IPython display machinery); use `save()`.
- The region managers deliberately mutate `GRASS_REGION` in the map's env — do
  not share that env dict with concurrent work.

## API-shape caveats (verified against 8.6.0dev)

- `Map.render()` and `Map.overlay()` do **not exist** in this tree: rendering
  happens eagerly in each `d_*` call and `show()`/`save()` just export the
  current PNG. `render()` exists only on `BaseSeriesMap`/`Map3D`. Old blog
  examples using `m.render()` + `m.overlay()` need rewriting to `m.d_*`.
  TODO verify the exact version that changed this.
- Monitor names in `d.mon` here are `wx0..wx7, png, ps, html, cairo` — not the
  generic `png1` numbering seen in newer dev docs. TODO verify.
- `SeriesMap.render()` renders series of *maps*; `TimeSeriesMap` renders *time*;
  mixing both on one figure is not supported.
