# wxGUI, monitors and the display pipeline

The GUI (`gui/wxpython/`) is a wxPython application whose map rendering goes
through the same `lib/display` + framebuffer-driver stack used by headless
`d.*` runs — that is why `d.mon`, `grass.jupyter` and the GUI are one rendering
architecture with different front ends. This page maps the GUI packages, the
XML-driven menus/toolboxes, the render layer (demonstrating `d.mon`'s monitor
mechanics from its source), and the 3D/modeler/animation tooling. Verified
against `~/dev/grass/gui/wxpython`, `~/dev/grass/display/d.mon` and
`lib/init/variables.md` on 8.6.0dev.

## Package map (gui/wxpython/)

- Shell/UX: `wxgui.py` (entry `g.gui`), `main_window/` (GMFrame), `lmgr/`
  (Layer Manager), `gui_core/` (generic widgets/dialogs), `startup/`
  (project/mapset picker), `datacatalog/` (tree browser), `history/`.
- Maps: `mapdisp/` (MapFrame + toolbars/statusbar), `mapwin/`
  (`base.py`, `buffered.py` — the render surface, `decorations.py`, update/
  `graphics.py`, `analysis.py`), `mapswipe/`, `rdigit/` (raster digitizer),
  `vdigit/` (vector digitizer), `iscatt/`, `iclass/` (supervised
  classification), `web_services/`.
- 3D: `nviz/` (`wxnviz.py` is the C-extension bridge to `lib/nviz`+`lib/ogsf`,
  `main.py`, `mapwindow.py`, `tools.py`, `workspace.py`, `animation.py`).
- Analytics GUIs: `gmodeler/` (graphical modeler),
  `animation/` (`anim.py`, `controller.py`, `provider.py`, `nviztask.py`,
  `temporal_manager.py`), `timeline/`, `tplot/`, `wxplot/` (scatter/profile/
  histogram), `psmap/` (cartographic composer), `dbmgr/`, `gcp/` +
  `image2target/`+`photo2image/` (georectify family), `rlisetup/`,
  `jupyter_notebook/` (notebook launcher), `modules/` (module GUI glue),
  `tools/`, `xml/`, `menustrings.py`.

## Core plumbing (gui/wxpython/core/)

- `render.py` — the render document model: `render::Layer`, `MapLayer`,
  `Overlay`, `Map`, `RenderLayerMgr`, `RenderMapMgr` (docstring,
  core/render.py:7–12). A `Map` owns layers; each layer knows its `d.*`
  command; `RenderMapMgr` schedules re-renders and writes the composite through
  the display library exactly like a headless run (PNG file target).
- `toolboxes.py` — toolbox registry: system file
  `WXGUIDIR/xml/toolboxes.xml` (toolboxes.py:37), user overrides in
  `<settings>/toolboxes/toolboxes.xml` (:57), merged/cached keyed on
  `main_menu.xml`/`toolboxes.xml` mtimes (:131); falls back to the module tree
  `xml/module_tree.xml` (:876).
- `menutree.py` — typed menu trees for `manager`, `module_tree`, `modeler`,
  `psmap` (:236) from `menudata*.xml`.
- `gconsole.py`/`gcmd.py` (command console + subprocess wrappers),
  `giface.py` (the GRASS-interface callback facade layers use),
  `settings.py` (`GetSettingsPath()`), `workspace.py` (session `.gxw` files,
  DTD `gui/xml/grass-gxw.dtd`), `globalvar.py`, `units.py`, `watchdog.py`.

## XML/DTD assets (gui/wxpython/xml/ + gui/xml/)

- `menudata.dtd` + `menudata.xml` (+ `menudata_modeler.xml`,
  `menudata_psmap.xml`, `menudata_pyedit.xml`), `main_menu.dtd` +
  `main_menu.xml`, `module_items.dtd`, `module_tree_menudata.xml` +
  `module_tree.xml`, `toolboxes.dtd` + `toolboxes.xml`, `wxgui_items.dtd` +
  `wxgui_items.xml`.
- `gui/xml/` (installed `$GISBASE/gui/xml/`): `grass-interface.dtd` (module
  interfaces — see [module-system](module-system.md)), `grass-gxw.dtd`
  (workspace), `grass-gxm.dtd` (modeler models). GUI menus/toolboxes reference
  module names + keywords in `toolboxes.xml`; addons contribute entries from
  `grass-addons/src/toolboxes.xml`.

## Rendering chain and d.mon monitors

```
d.* module -> lib/display D_* -> lib/driver Graph_* -> {cairo,png,ps,html}driver -> file
```

- Drivers `lib/cairodriver` (default when built), `lib/pngdriver`,
  `lib/psdriver`, `lib/htmldriver`; selection and sizing by
  `GRASS_RENDER_IMMEDIATE`, `GRASS_RENDER_WIDTH/HEIGHT` (640x480),
  `GRASS_RENDER_FILE`, `GRASS_RENDER_FRAME`, `GRASS_RENDER_LINE_WIDTH`,
  `GRASS_RENDER_TEXT_SIZE`, `GRASS_RENDER_COMMAND` (variables.md).
- `d.mon` (`display/d.mon/{main,start,stop,select,list}.c`) manages monitors
  `wx0..wx7, png, ps, html, cairo` (verified `d.mon --help`); the monitor name
  *is* the driver name: `start.c:33–37` sets `GRASS_RENDER_IMMEDIATE=%s`,
  `GRASS_RENDER_WIDTH/HEIGHT` per monitor and remembers the selection in the
  `MONITOR` gisenv variable (`G_getenv_nofatal("MONITOR")`, main.c:176;
  `G_setenv("MONITOR", name)`, start.c:156). Flags: `-l` list, `-p` current,
  `-c` commands used, `-g` support-file paths, `-s` start w/o select, `-r`
  release+stop, `-t` no truecolor, `-u` update mode, `-x` light wx monitor
  without toolbars/statusbar.
- The closure of this design is in `display/d.mon/render_cmd.py`: "d.mon
  delegates rendering to Python script through GRASS_RENDER_COMMAND"
  (main.c:15–18). It runs the recorded `d.*` command list into the monitor's
  mapfile and strips file bookkeeping for the known non-rendering modules
  (`d.frame`, `d.info`, `d.mon`, `d.out.file`, `d.to.rast`, `d.what.*`, ... —
  `render_cmd.py:non_rendering_modules`).
- Note the moniker drift: older/newer docs show generic numbered monitors
  (`MONITOR=png1`); this 8.6.0dev build uses the names above. TODO verify the
  numbering change upstream. `grass.jupyter.Map` bypasses `d.mon` entirely —
  it sets `GRASS_RENDER_FILE` in a private env and calls `d.*` directly
  (`layers/python-jupyter.md` path: `corpus/languages/python-jupyter.md`).

## Map display widgets (mapdisp/ + mapwin/)

- `mapdisp/frame.py` — `MapFrame` (single interactive display, also the
  standalone `g.gui.mapdisplay`, `mapdisp/main.py`); `toolbars.py`,
  `statusbar.py` (region/zoom/scale readouts), `properties.py`.
- `mapwin/buffered.py` — the double-buffered window that captures ERender
  output; `base.py` interaction mixins; `decorations.py` overlays (legend,
  scalebar, northarrow — the `d.legend`/`d.barscale` snapshots become
  `render::Overlay`s in core/render.py).

## 3D, modeler, automation GUIs

- `nviz/wxnviz.py` wraps `lib/nviz` (`Nviz_*` over `lib/ogsf` `GS_*`) — same
  engine behind `m.nviz.image`, which is what `grass.jupyter.Map3D.render()`
  drives headlessly.
- `gmodeler/` (`frame.py`, `canvas.py`, `dialogs.py`) edits `.gxm`-style graph
  models (DTD `grass-gxm.dtd`) and emits Python/actinia scripts; model run is
  a translated `MODULE_TOPDIR`-free child module stream through `core/gcmd.py`.
- `animation/` + `timeline/` + `tplot/` are the TGRASS visualization trio
  (space-time sliders, temporal plots — `anim.py`'s `provider.py` reuses
  `render::Map`); `psmap/` composes print layouts through `lib/psdriver`.
- Everything GUI-side runs modules as child processes with `GRASS_*` env
  tweaks (region override per tool where needed) — the same discipline as
  batch use in [runtime-env](runtime-env.md); the GUI is a legitimate
  `WIND_OVERRIDE`/`GRASS_REGION` client rather than the WIND rewriter.
