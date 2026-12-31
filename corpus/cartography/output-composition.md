# Output and composition in GRASS: drivers, formats, frames, and what survives at print size

Everything here was run on GRASS 8.6.0dev in `/usr/local/grass86`, in a scratch
`grass --tmp-project XY` session, and measured on the produced files (bytes, magic
number, `pdfinfo`/`pdfimages`/`pdftotext`, ink bounding boxes and colour counts in PNGs).
The behaviour comes from `lib/display/r_raster.c`, `lib/cairodriver/graph.c`,
`lib/pngdriver/graph_set.c`, `lib/psdriver/graph_set.c`, `display/d.mon/{start.c,render_cmd.py}`,
`display/d.redraw/main.c` and the `d.frame`/`d.out.file` scripts in `scripts/`.

`cartography/legends-layout` covers the furniture (`d.legend`, `d.legend.vect`,
`d.barscale`, `d.northarrow`, `d.text`); this page covers how the plate reaches a file.

## Two ways to get a file, and they are not interchangeable

`D_open_driver()` (`lib/display/r_raster.c:86-131`) picks one path:

* **immediate mode** — `GRASS_RENDER_IMMEDIATE=<driver>`: the module itself opens the
  driver, draws, writes the file, exits. Values on this build: `cairo` (default driver),
  `png`, `ps`, `html`, and `default` (means "unset the choice").
* **monitor mode** — no `GRASS_RENDER_IMMEDIATE`, but `MONITOR` (set by `d.mon`) or
  `GRASS_RENDER_COMMAND`: the module does **not** draw. It spawns the monitor's
  `render.py` with its own command line and calls `exit(0)`; `render.py` re-runs the
  module against the monitor's map file and appends the command to a queue file.

Precedence is in the source, not configurable: **`GRASS_RENDER_IMMEDIATE` wins over a
selected monitor** (`if (!p && (m || c))`). With neither set, every `d.*` module dies with
`Neither MONITOR (managed by d.mon command) nor GRASS_RENDER_IMMEDIATE (used for direct
rendering) defined`. The shipped render scripts use immediate mode. A monitor buys you three
things immediate mode does not give you: layers stack on their own (its `env` file sets
`GRASS_RENDER_FILE_READ=TRUE`), the plate is kept as a replayable command list (`d.mon -c`)
that survives a `g.region` change, and the region is re-resolved to one cell per pixel. It
costs you the format choice: whatever `output=` ends in is fixed for the whole session.

The variables this build actually reads (`grep -o GRASS_RENDER_[A-Z_]* lib/ display/`):

| variable | effect |
|---|---|
| `GRASS_RENDER_IMMEDIATE` | driver for immediate mode (`cairo`/`png`/`ps`/`html`) |
| `GRASS_RENDER_FILE` | output file; **its extension selects the cairo format** |
| `GRASS_RENDER_WIDTH` / `_HEIGHT` | device pixels — and, on a PDF/PS/SVG surface, points |
| `GRASS_RENDER_FRAME` | `t,b,l,r` device pixels: draw inside a sub-rectangle (see frames) |
| `GRASS_RENDER_FILE_READ` | read the existing file first so layers stack — must be exactly `TRUE` (see below) |
| `GRASS_RENDER_FILE_MAPPED`, `_FILE_COMPRESSION` | alpha/transparent PNG handling, zlib level |
| `GRASS_RENDER_TRANSPARENT`, `_BACKGROUNDCOLOR`, `_ANTIALIAS` | no background / paper colour / antialiasing |
| `GRASS_RENDER_TRUECOLOR` | 24-bit (png, ps drivers) |
| `GRASS_RENDER_TEXT_SIZE`, `_LINE_WIDTH` | defaults for text size and line width at driver init |
| `GRASS_RENDER_PS_PAPER`, `_PS_LANDSCAPE`, `_PS_HEADER`, `_PS_TRAILER` | ps driver page setup |
| `GRASS_RENDER_CAIRO_SCREEN`, `_CAIRO_VISUAL` | X11 target for the cairo driver |
| `GRASS_RENDER_HTMLTYPE`, `_HTMLMINDIST`, `_HTMLMINBBOX`, `_HTMLMAXPOINTS` | html driver vector/hyperlink output |
| `GRASS_RENDER_COMMAND` | program that receives display commands (how `d.mon` works) |

`init()` in `lib/display/r_raster.c` also reads `GRASS_FONT`, `GRASS_ENCODING`,
`GRASS_RENDER_LINE_WIDTH`, `GRASS_RENDER_TEXT_SIZE` and `GRASS_RENDER_FRAME` before any
module draws — which is why `GRASS_RENDER_FRAME` works with no `d.frame` at all.

## The file extension is the format switch

`init_file()` in `lib/cairodriver/graph.c:132-160` maps the extension of
`GRASS_RENDER_FILE` onto a cairo surface: `.png` `.bmp` `.ppm` (image surfaces),
`.pdf` `.ps` `.svg` (vector surfaces), X11 otherwise. Measured, one `d.vect` (8×8 grid of
lines, `width=3`) at 600×450 with `GRASS_RENDER_IMMEDIATE=cairo`:

| `GRASS_RENDER_FILE` | bytes | first bytes / `pdfinfo` / PIL |
|---|---|---|
| `s.png` | 3 382 | `\x89PNG`, 600×450 px, 26 100 ink px |
| `s.pdf` | 1 764 | `%PDF-1.7`, page `600 x 450 pts`, 0 image objects |
| `s.ps` | 8 626 | `%!PS-Adobe-3.0`, `%%BoundingBox: 0 0 600 450` |
| `s.svg` | 34 992 | `<?xml version="1.0"`, `width="600"`, `viewBox="0 0 600 450"`, 178 `<path stroke-width="3">` |
| `s.ppm` | 810 015 | `P6 600 450`, same 26 100 ink px |
| `s.bmp` | 1 080 064 | `BM`, same 26 100 ink px |

The three raster extensions are the same image in three containers; only cairo chooses a
format from the name. The **other drivers do not follow the extension**:
`GRASS_RENDER_IMMEDIATE=png` writing to `.pdf` fails with `rc=1` and
`ERROR: write_image: unknown file type: .pdf`, and `IMMEDIATE=cairo` on an unknown extension
says `ERROR: Unknown file extension: /path/bad.xyz` (`rc=1` both). So the combination that
writes a vector file is `IMMEDIATE=cairo` + a vector extension.

**In a PDF/PS/SVG surface, 1 device pixel = 1 PostScript point = 1/72 inch.** Measured:
`WIDTH=1190 HEIGHT=842` → `pdfinfo` reports `1190 x 842 pts (A3)`; `WIDTH=400` →
`400 x 400 pts`; `WIDTH=600 HEIGHT=450` → `600 x 450 pts`. Practical consequence, and the
neat one: **at 72 dpi a pixel width is a width in points** — with `MS_DPI=72` the shipped scripts
write a 1.1 pt rule as `width=1`, and widths are whole numbers, so draw at a larger scale when
hairlines matter. For a raster
plate you pick DPI by resolution (300 dpi for print); for a vector one you pick DPI=72 and the
page size in points (`A3 = 1190x842`, `A4 = 842x595`, `mm -> pt = mm * 72 / 25.4`).

### What is vector in that PDF, and what is not

* **geometry is vector.** The same `d.vect` (8×8 grid of lines, `width=3`) at 600×450 gives
  `lines.pdf` = 1 764 bytes with **0 image objects**, and `lines.svg` = 34 992 bytes with
  **178 `<path stroke-width="3">` elements**. Re-rendering that PDF at 4× and downsampling to
  size changes 8.8 % of the pixels (mean 3.91 grey levels): the lines are re-rasterised, not
  enlarged.
* **rasters come along as images.** One `d.rast` into `.pdf` at 400×400 → 5 508 B with
  **1 image object** (400×400 rgb, 72 ppi). The same call on a band that has NULL cells →
  6 051 B with **2**: the second is a 400×400 gray `smask`, the transparency.
* **text does not survive as text.** `d.text text="Aa ville 1234"` (11 non-space glyphs)
  produces **11 glyph bitmaps, each with its own soft mask** — 22 XObjects in
  `pdfimages -list`, sizes like 5×8 or 15×21 px; add `-b` and it becomes 33 bitmaps (66
  XObjects), because bold draws each glyph three times. `pdftotext plate.pdf -` returns
  **nothing** either way. And it behaves like a bitmap: rendering that page at 4× and
  downsampling reproduces the native 72-ppi render to a mean of 0.10 grey levels (0.27 % of
  pixels), where the vector lines above differ by 3.91 (8.8 %). Same in PostScript: 12
  `BITMAP` blocks for one bold label, no `BeginFont`, no `selectfont`.

So a GRASS cairo PDF is "vector geometry, bitmap lettering". For on-screen and normal print
that is invisible; for a plate whose labels must stay sharp at 400 % zoom, or a PDF/X
submission that needs live text, compose the plate as a **high-resolution raster** instead
(300-600 dpi, `MS_DPI` in the shipped scripts set accordingly) and wrap that image into a PDF.

## Layers only stack when you say so — and never on a vector surface

Every `d.*` call opens the driver, draws, and closes it. Whether the next call keeps what is
already in the file comes down to one variable, read identically by both raster drivers:
`do_read = p && strcmp(p, "TRUE") == 0` (`lib/cairodriver/graph.c:180-181`,
`lib/pngdriver/graph_set.c:118-119`). So `GRASS_RENDER_FILE_READ` must be **exactly `TRUE`** —
unset, `true`, `1` and `YES` all mean "start from a blank page". Measured on a 400×400 cairo
PNG surface (160 000 px), `d.rast` of a coloured ramp then `d.vect type=line width=10
color=0:0:0`:

| `GRASS_RENDER_FILE_READ` | after `d.rast` | after `d.vect` |
|---|---|---|
| unset | 3 385 B, 160 000 ink px, 196 colours | 1 375 B, 57 600 ink px, **1 colour — the raster is gone** |
| `TRUE` | 3 385 B, 160 000 ink px, 196 colours | 5 374 B, 160 000 ink px, 57 600 of them black, **188 colours — stacked** |

`FALSE` is the unset case by construction (`strcmp(p, "TRUE")`). The colour count is the
cheapest detector there is: a stacked plate keeps the raster's palette, a truncated one is
down to the one or two inks of its last call. This is the expensive trap of the whole page: a
script of 200 calls run without the variable writes a valid file, returns 0 for every call,
and contains only its last layer. `d.erase -f` is the way to *ask* for a blank page; the
default is one anyway.

The same rule, measured with a shipped script: `render_ign_classique.sh` without `MS_OUT`, so that
it draws straight into one file, on the specimen of `scripts/check_render_runtime.sh` (one cell
per map, 924×1100 px, 150 dpi) —

| env | result | ink px | colours |
|---|---|---|---|
| `GRASS_RENDER_IMMEDIATE=cairo` only | 6 795 B PNG | 396 | 149 |
| the same with `GRASS_RENDER_FILE_READ=TRUE` | 40 173 B PNG | **95 614** | 1 126 |
| the same with `GRASS_RENDER_FILE=plate.pdf` | 370 142 B PDF, 1 page of 924×1100 pts, 450 image XObjects | 585 | 180 |

All three exit 0 without an error. The first PNG and the PDF hold only the last call, the
`d.labels` of one kind of name; every letter in the PDF is a bitmap. **With `MS_OUT` set the
question does not arise**: the script sets the variable itself, for a stack of images that it
blends at the end.

On a **vector** surface no value works: `init_file()` sets `is_vector` from the extension and
then forces `do_read = do_map = 0` (`lib/cairodriver/graph.c:184-187`), because cairo cannot
read its own PDF/PS/SVG output back — and that holds inside a monitor too, where the raster
case is fine (the monitor's `env` file sets `FILE_READ=TRUE`, see below).

| sequence (400×400, `GRASS_RENDER_FILE_READ=TRUE`) | file after call 1 | after call 2 |
|---|---|---|
| `IMMEDIATE=cairo`, `.pdf`: `d.rast` then `d.vect` | 5 510 B, 1 image (the raster) | 1 582 B, **0 images**; rendered page: 57 600 ink px, 1 colour |
| `IMMEDIATE=cairo`, `.pdf`: `d.vect` then `d.rast` | 1 582 B, 0 images | 5 510 B, 1 image — **whatever ran last is all there is** |
| `IMMEDIATE=ps`, `.ps`: `d.rast` then `d.vect` | 43 267 B | 13 300 B, raster gone |

A monitor does not rescue a vector surface either: each queued command is its own driver
invocation against the same file and `is_vector` has already turned read-back off for all of
them — through `d.mon start=cairo output=plate.pdf` the two queues came out the same size as
in immediate mode (5 509 B with 1 image, 1 582 B with 0). On a cairo **png** monitor the same
pair does stack (3 385 B → 5 374 B, 188 colours), because the monitor's `env` file sets
`GRASS_RENDER_FILE_READ=TRUE` and `read_env_file()` loads it over the caller's environment:
exporting `GRASS_RENDER_FILE_READ=FALSE` in the shell before the draws changed nothing (same
5 374 B, same 188 colours).

So a multi-layer plate is **one raster surface with `GRASS_RENDER_FILE_READ=TRUE`**, and the
file is wrapped afterwards if a PDF was asked for. Measured end to end:

```bash
export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE=plate.png \
       GRASS_RENDER_WIDTH=3508 GRASS_RENDER_HEIGHT=2480 \
       GRASS_RENDER_FILE_READ=TRUE          # A4 landscape at 300 dpi: mm * dpi / 25.4
d.erase -f; d.rast map=dem; d.vect map=spec ...; d.legend.vect input=spec.legend at=2,25 -b
python3 -c "from PIL import Image; Image.open('plate.png').save('plate.pdf', resolution=300.0)"
pdfinfo plate.pdf | grep -i 'page size'     # page in points = px * 72 / resolution
```

Verified twice: 400×400 px at `resolution=96` → `300 x 300 pts`; 1754×1240 px (= A4 landscape
at 300 dpi) at `resolution=150` → `842 x 595.2 pts (A4)`. So set `resolution` to the dpi you
rendered at and the page comes out at the intended paper size.

One more way to get a broken deliverable: the driver, not the file name, decides the format.
`GRASS_RENDER_IMMEDIATE=ps GRASS_RENDER_FILE=map.pdf` writes `%!PS-Adobe-3.0` into a file
called `.pdf` — `pdfinfo` then says `Syntax Warning: May not be a PDF file` and `pdftoppm`
fails. `IMMEDIATE=cairo` with `.ps` does the opposite and produces real PostScript with
`%%BoundingBox: 0 0 400 400`. Check the magic bytes, not the extension.

The ps driver has its own page-setup oddity, worth knowing before anyone converts a map to
PDF through it. It writes `%!PS-Adobe-3.0` with `%%BoundingBox: 0 0 W H` taken from
`GRASS_RENDER_WIDTH`/`_HEIGHT` (measured: `0 0 600 450`) and **never emits `setpagedevice`**
(0 occurrences in the file), so the physical page is whatever the converter defaults to:
ghostscript put that 600×450 job on `612 x 792 pts` (letter) until a papersize was given —
`gs -sDEVICE=pdfwrite -sPAPERSIZE=a4 -dFIXEDMEDIA` → `595 x 842 pts`. `GRASS_RENDER_PS_PAPER`
changes only the driver's own coordinates (`a4` → `%%BoundingBox: 36 1467 560 770`,
`a4` + `_PS_LANDSCAPE` → `36 1293 734 770`), and the converted page was `612 x 792` in every
one of those cases, so **pass the paper to ghostscript as well as to GRASS**.
`_PS_HEADER`/`_PS_TRAILER` control whether the PostScript prolog is written at all. And
text is bitmap there too: one bold label = 12 `BITMAP` blocks, no `BeginFont`, no
`selectfont`. All of this makes the ps path fine for a single-layer PostScript job and a poor
way to build a multi-layer plate.

## Translucent classes: composite them yourself (`g.pnmcomp`)

There is no alpha in GRASS vector drawing: `Cairo_Color()` hardcodes `1.0`
(`lib/cairodriver/color.c:25-33`), so no driver honours the `opacity` column of the shipped
class matrix. The wxGUI's answer works headless and is the only one
(`gui/wxpython/core/render.py:655-688`, mask naming at `:105`): render each translucent
class to its **own image + mask pair**, then blend once — alpha is per class, not per
vertex.

```bash
# per class (drawing twice with stacking is not enough — each class needs its own pair)
GRASS_RENDER_FILE=$D/a.ppm GRASS_RENDER_FILE_READ=TRUE GRASS_RENDER_TRANSPARENT=TRUE \
  d.vect map=grid type=area fill_color=255:0:0 color=none
# -> $D/a.ppm (image) plus $D/a.pgm (mask)
g.pnmcomp input=$D/a.ppm,$D/b.ppm mask=$D/a.pgm,$D/b.pgm \
  opacity=1.0,0.5 bgcolor=255:255:255 width=200 height=200 output=$D/comp.ppm
```

File-trap density is high here, all three measured on this build:

* **The mask exists only for `.ppm` names.** `write_image()` writes the mask in the PPM
  branch alone — `write_ppm(); if (png.has_alpha) write_pgm();` (`lib/pngdriver/write.c:25-28`) —
  so `…/a.png` gets **no** `.pgm` at all (measured: `.png` output produced one file; `.ppm`
  produced `a.ppm a.pgm` twice over, with **both** the png and the cairo driver).
* `g.pnmcomp` speaks PPM/PGM only: PNG input dies `ERROR: Invalid PPM file`, and its
  `output=` is PPM **whatever name you give it** (an `output=comp.png` came back
  `Netpbm image data`). Convert afterwards if you need PNG.
* The mask is about the filename, `GRASS_RENDER_TRANSPARENT` about the surface's own alpha
  (`lib/pngdriver/graph_set.c:132`, `lib/cairodriver/graph.c:262`): the `.pgm` mask
  appeared in a control run **without** `GRASS_RENDER_TRANSPARENT` too.

The opacity numbers are exact. Red area class at 1.0 over the whole frame and blue point
class at 0.5 composited on top, 200×200 px (`grass --tmp-project XY --exec bash
scripts/psmap_smoke.sh` from the checkout):

| file | colours (px) |
|---|---|
| `a.ppm` (opaque red area, opacity 1.0) | 1: 40 000 px `255:0:0` |
| `b.ppm` (blue points, opacity 0.5) | 2: 38 793 px `255:255:255`, 1 207 px `0:0:255` |
| `comp.ppm` | 2: 38 793 px `255:0:0`, 1 207 px **`127:0:126`** |

`127:0:126` is 50 % blue over red to the rounding: `g.pnmcomp` composites per-class
opacity exactly. `g.pnmcomp` also takes `output_mask=` for the composite's own mask.

## Monitors: what the `env` and `cmd` files really do

`d.mon start=<name>` creates `MONITORS/<name>/` in the current mapset with three files —
`env`, `cmd` and a copy of `display/d.mon/render_cmd.py` (`start.c:188-242`; `d.mon -g` prints
`path=`, `env=`, `cmd=`, `leg=`, `py=`) — and installs that script as `GRASS_RENDER_COMMAND`.
That is the entire mechanism, and it explains every oddity measured here:

* **`env`** holds the render settings for that monitor. Verbatim, from
  `d.mon start=cairo output=mon.png width=400 height=400`:

  ```sh
  GRASS_RENDER_IMMEDIATE=cairo
  GRASS_RENDER_FILE_READ=TRUE
  GRASS_RENDER_FILE=/…/final/mon.png
  GRASS_RENDER_WIDTH=400
  GRASS_RENDER_HEIGHT=400
  GRASS_LEGEND_FILE=/…/MONITORS/cairo/leg
  GRASS_RENDER_BACKGROUNDCOLOR=white
  GRASS_RENDER_TRUECOLOR=TRUE
  ```

  `TRANSPARENT=TRUE` replaces `BACKGROUNDCOLOR=` when `bgcolor=none`, and `-t` drops
  `TRUECOLOR`. `read_env_file()` (`render_cmd.py:40-64`) loads this into the environment of
  every queued command, **so the monitor's values win over your shell's**: with the caller
  exporting `GRASS_RENDER_FILE_READ=FALSE`, the two-call scene still came out stacked (5 374 B,
  188 colours, identical to the default). That single line is why a monitor stacks layers and
  immediate mode does not. `wx0-7` are the exception: they get `IMMEDIATE=default`,
  `FILE_READ=FALSE`, `TRANSPARENT=TRUE`, and `render_cmd.py:176-197` skips the render step for
  them entirely (*"wx monitors will render new layers internally so don't render them here"*),
  touching a temp `.ppm` (`.png` for `d.barscale`/`d.legend`/`d.northarrow`/`d.legend.vect`)
  instead — which is why a headless `d.mon start=wx0 output=x.png` leaves no `x.png` at all
  (plus GTK noise: `Could not load a pixbuf from icon theme`).
* **each drawing call renders immediately** into the monitor's file: 3 385 B right after
  `d.rast`, 5 374 B after the following `d.vect`, and `d.redraw` and `d.mon stop` leave those
  same bytes. The queue is not "pending output".
* **`cmd`** is the replay log: one command line per drawing call, appended by
  `update_cmd_file()`; `d.erase` **truncates** it (so a plate can start over), and `d.redraw`
  replays every line into the same file and rewrites the log without its own line
  (`display/d.redraw/main.c:55-99`, whose comment says it all: *"render next command into the
  same existing file"*). `d.mon -c` prints it with **all module defaults expanded**
  (`d.vect map=ln layer=1 display=shape type=line color=0:0:0 fill_color=0:103:204 width=10 …`),
  which makes it a readable record of a plate. Replaying is how a plate is repainted after a
  `g.region` change, since a monitor re-resolves the region to **one cell per pixel**
  (`adjust_region()` sets `os.environ["GRASS_REGION"]` with `ewres`/`nsres` = extent / width,
  height): monitor output ignores your `g.region res=`, immediate mode does not.
* a `# GRASS_RENDER_FRAME=t,b,l,r` comment is written in front of a queued command when the
  variable was in the caller's environment, and the replay honours it — that is how a
  sub-panel is placed on a monitor (see the frames section).
* modules in `render_cmd.py`'s `non_rendering_modules` list (`d.colorlist, d.font,
  d.fontlist, d.frame, d.info, d.mon, d.out.file, d.to.rast, d.what.rast, d.what.vect,
  d.where`) are never queued, and an empty output file they create is deleted again
  (`remove_mapfile()`).
* `output=` is not optional in practice: `d.mon start=cairo` with no `output=` rendered a
  queue and left **no file in the working directory**.
* **`d.mon start=html output=X` does not write an image to `X`.** Measured: `X` gets 72 bytes of
  HTML client-side image map and nothing else —

  ```html
  <MAP NAME="map">
  <AREA SHAPE="RECT" NOHREF COORDS="0,0 400,400">
  </MAP>
  ```

  The driver is called **HTMLMAP** (`lib/htmldriver`, `G_gisinit("HTMLMAP driver")`), it opens
  `GRASS_RENDER_FILE` for text and collects only clickable rectangles; `--verbose` says
  `html: collecting to file '<output>'`. `GRASS_RENDER_HTMLTYPE`, `_HTMLMINDIST`,
  `_HTMLMINBBOX` and `_HTMLMAXPOINTS` tune that geometry output. Use `cairo`, not `html`, for
  anything scripted.

Options worth knowing: `width`/`height` (default 720×480, used only if
`GRASS_RENDER_WIDTH`/`_HEIGHT` are unset), `resolution=` (multiplies the size: `resolution=2`
doubles it), `bgcolor=`, `--overwrite`, and flags `-l` (list running), `-p` (selected),
`-g` (support files), `-c` (queued commands), `-r` (release and stop the selected monitor),
`-s` (do not auto-select when starting), `-t` (disable true colors), `-u` (see below), `-x`
(lightweight wx monitor). `output=` is "ignored for wx monitors" in the module's own words.
Starting a monitor that is already running or stopping one that is not is an error:
`Monitor <cairo> is not running`.

`-u` is the flag for "continue this file", and it is the only way to resume a plate in a new
session. Measured on a 400×400 plate already holding a raster (3 385 B, 196 colours), then
`d.vect` one line layer:

| start | message | plate after the draw |
|---|---|---|
| `d.mon start=cairo output=plate.png` | `ERROR: option <output>: … exists. To overwrite, use the --overwrite flag`, rc 1 | untouched (196 colours) |
| the same with `--overwrite` | `WARNING: File <…> already exists and will be overwritten` | 1 375 B, **1 colour** — erased, then only the lines |
| the same with `-u --overwrite` | nothing | 5 374 B, **188 colours** — the raster is still there |

Without `-u`, `start()` either refuses or, with `--overwrite`, erases the file to white
(`display/d.mon/start.c:47-56`: `D_setup_unity(0); D_erase("white")`). With `-u` that check and
erase are skipped, and since the monitor's `env` file says `FILE_READ=TRUE`, the first draw
composites onto what is already in the file.

```bash
d.mon start=cairo output=preview.png width=1500 height=1200 bgcolor=none --overwrite
d.vect map=spec type=area fill_color=234:220:193 color=none   # preview.png has content right away
d.mon -c                       # the whole plate, as commands
d.redraw                       # after a g.region change: replay the queue onto the same file
d.mon stop=cairo
```

`d.out.file` is the part that is broken on this build, and the source says why
(`scripts/d.out.file/d.out.file.py:42-56`): it is a *non-rendering* module, it does not draw
anything, and all it does is append its own command line — `d.out.file output=… format=…`,
**with no trailing newline**, so it fuses with whatever line follows — to the monitor's `cmd`
file. Without a monitor it dies with `No graphics device selected. Use d.mon to select
graphics device.` Measured with the shot queued as the last command, as a mid-queue command,
and with `d.redraw` after it: **no file in any case**. It also cannot write PDF
(`format=png,jpg,bmp,gif,tif`). Use `d.mon ... output=` for a preview and immediate mode for
deliverables.

## Frames: `GRASS_RENDER_FRAME` places everything, `d.frame` only takes notes

The one mechanism is `GRASS_RENDER_FRAME=t,b,l,r`: the driver `sscanf`s it in `init()`
(`lib/display/r_raster.c`) and calls `COM_Set_window()`, so every drawing call is clipped and
scaled into that rectangle. It works in immediate mode **and** on a monitor (where
`render_cmd.py` carries it into the queue as a `# GRASS_RENDER_FRAME=…` comment in front of
the command it belongs to).

The four numbers are **device pixels counted from the top and the left of the produced
image**: `t` is the row of the band's upper edge, `b` the row of its lower edge. Measured with
a 400×400 device and the same `d.vect` (and the same `d.legend`) each time:

| `GRASS_RENDER_FRAME` | ink bounding box |
|---|---|
| unset | x 0-399, y 0-399 |
| `0,200,0,200` | x 0-199, y 0-199 — the **top**-left quarter |
| `200,400,200,400` | x 200-399, y 200-399 — the bottom-right quarter |
| `328,400,220,392` (same `d.legend`) | x 224-244, y 334-392 |
| `0,72,220,392` (same `d.legend`) | x 224-244, y 6-64 |
| `0,120,100,300` | x 140-259, y 0-119 — letterboxed: a square map in a 200×120 band is scaled to the band's height and centred in its width |

`d.frame` is a **Python script that keeps a list of named rectangles** for a monitor
(`scripts/d.frame/d.frame.py`, `calculate_frame()` — its doctest is the clearest statement of
the conversion: `at=0,49.8,0,50.2` on 500×500 → `GRASS_RENDER_FRAME=251,500,0,251`, i.e.
`t = height - top%`, `b = height - bottom%`). In immediate mode it is unavailable
(`ERROR: No graphics device selected. Use d.mon to select graphics device.`), and on a
headless monitor **its geometry is never applied**: nothing in the render path reads the
monitor's `frame` file, so the drawing goes wherever the module would have gone anyway.
Measured: `d.frame -c at=0,18,55,98 s=leg`, `d.frame -s s=leg`, then `d.legend raster=dem` →
ink at x 11-69, y 40-358 (the legend's own default corner, unclipped) and no `#
GRASS_RENDER_FRAME=` tag in the queue; the same `d.legend` with `GRASS_RENDER_FRAME=328,400,220,392`
exported → x 224-244, y 334-392, exactly the requested band. So `d.frame` is at most a
calculator here — `-a` prints the numbers it computed (`tl:200,400,0,200` for `at=0,50,0,50`
on 400×400), `-c` creates and selects, `-e` forgets them — and the useful trick is to copy
those numbers into the environment yourself. (The wxGUI is the consumer of the frame list;
that is what `d.frame` was written for.)

So a multi-panel sheet, or a map with a legend strip, is one script and no monitor —
**with `GRASS_RENDER_FILE_READ=TRUE`, or every frame wipes the previous one**:

```bash
export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE=plate.png \
       GRASS_RENDER_WIDTH=1500 GRASS_RENDER_HEIGHT=1300 \
       GRASS_RENDER_FILE_READ=TRUE
DPI=150
export GRASS_RENDER_FRAME=100,1300,0,1500   # the map
d.erase -f; d.rast map=dem; d.vect map=spec ...
export GRASS_RENDER_FRAME=0,100,0,1500      # the legend strip above it
d.legend.vect -b input=spec.legend at=1,70 columns=6 fontsize=$(px_pt 7)
unset GRASS_RENDER_FRAME
```

Measured on a 400×400 device with a map frame (`100,400`) and a `d.colortable` strip
(`0,100`): with `TRUE` the map keeps all 90 000 px and the strip adds 37 033 px; unset, the
map area is empty and only the strip remains.

### A map frame with margins: body inside, coordinates and credit outside

A report map wants its body framed, the coordinate labels **outside** the frame line, and a
credit line under it, so that no furniture text sits on the data. One immediate-mode plate
does it:

1. **Size the plate from print.** Width in pixels = printed width (mm) × dpi / 25.4 (160 mm
   at 300 dpi → 1890 px), so a size in points is that size on paper (`px = pt × dpi / 72`,
   `px_pt` in `cartography/type-labels`). Margins in points too, e.g. left 46 pt for
   seven-digit northings, bottom 30 pt for eastings plus two credit lines.
2. **Body height from the region's aspect**: `ih = iw × (n − s) / (e − w)`, plate height =
   `ih` + top + bottom margins, then `GRASS_RENDER_FRAME=t,t+ih,l,l+iw` for the body. The
   map then fills its frame exactly, with no letterbox.
3. **Draw the body** (`d.rast`, `d.vect`), then `d.grid size=… -c -t` (crosses and the
   border ticks, **no** labels — `d.grid` labels are drawn inside the frame, over the data).
4. **Furniture inside the body**: north arrow, scale bar (`cartography/legends-layout`
   pitfalls: `d.barscale` cannot draw a bar shorter than 1 unit), legend boxes. Draw them
   after the grid, so the crosses do not print over a key.
5. **Margin text** with `d.text -p` under a page region with the image's aspect
   (`WIND_OVERRIDE`, see `cartography/type-labels`, "places, sizes and clips against the
   map rectangle"): eastings `align=uc` under each grid line, northings `align=cr` left of
   the frame, credit lines `align=ul`. Skip a label whose half-width would cross the
   image's edge.

Use one helper for every map of a document, so that type sizes, inks and the credit line
are identical across plates. One ships here: `assets/frame/plate.sh`, drawn after the conventions of
IGN paper maps (double frame with grid ticks in the band, grid values with small leading
digits, scale as bar and ratio, grid convergence, every piece of furniture in the margin,
the key in a panel right of the map), with `check_plate.sh`, which renders test plates and
checks where the ink lands; see `cartography/assets/frame/README.md`.
Where the key goes: a single map on a portrait page takes the full text width with its key
below it, outside the image (`plate_key`, set in a box by the document); on a landscape
page the key goes in a panel right of the map (`plate_side_legend`); a pair of maps gets one
box with both keys under it. A key on the body is the last resort: it hides map.
Write the legend file yourself (nine fields, `cartography/legends-layout`) instead of
exporting `GRASS_LEGEND_FILE`.

**Scale bar length**: 1, 2 or 5 × 10ⁿ m nearest below a fifth of the body width (112 m →
20 m, 1.5 m → 20 cm), and a tick spacing equal to it or to half of it.

**Anchor corner furniture in points, not percent.** A percentage that suits a squarish
plate leaves too little room on a short one: on a 2:1 plate whose body is about 195 pt high,
`d.northarrow at=96,93` (7 % = 14 pt from the top) was cut at the top edge, while the same
call sat inside the frame on the squarish plates of the same document. Convert a distance in points from
the corner into percent of the body: `x = 100 − 100 × pt(10) / body_width_px`,
`y = 100 − 100 × pt(16) / body_height_px`.

### Pitfall: an exported `GRASS_RENDER_FRAME` carries over to the next image

The driver reads `GRASS_RENDER_FRAME` at every module start, so a frame exported for one
plate applies to every later render in the same shell, whatever its size. Measured: frame
`20,120,30,130` exported for a 400×400 plate, then `d.rast` into a new 200×200 file with no
frame meant → the map lands in x 30-130, y 20-120 of the new image; the same call under
`env -u GRASS_RENDER_FRAME` fills it (x 0-200). Unset the frame when a plate is done, or
run one-off renders under `env -u GRASS_RENDER_FRAME`.

### A clean basemap for another plotter

To hand a GRASS raster to matplotlib or a layout tool as an image, render it with one device
pixel per cell and no frame, so that the image's corners are the region's:

```bash
eval "$(g.region -g | grep -E '^(rows|cols)=')"
env -u GRASS_RENDER_FRAME GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE=base.png \
    GRASS_RENDER_WIDTH=$cols GRASS_RENDER_HEIGHT=$rows GRASS_RENDER_TRUECOLOR=TRUE \
    d.rast map=ortho_rgb@PERMANENT
```

then place it with the region's extent (`imshow(..., extent=(w, e, s, n), origin="upper")`).
This keeps the colour table and composite exactly as GRASS draws them, which `r.out.gdal`
of a palette or `r.composite` map does not.

### Render from a mapset of your own; read PERMANENT

A plate script changes things: colour tables, category labels, the region, imported
overlays, intermediate maps. Run it in a mapset of its own (`grass -c <project>/report_maps
-e` once) and name the data `map@PERMANENT`. Measured in a two-mapset project, map `c` in
PERMANENT with a grey table, a session in mapset `other`:

* `r.colors map=c@PERMANENT color=viridis` succeeds and writes the table to
  `other/colr2/PERMANENT/c`; PERMANENT's own `colr/c` is unchanged (same checksum), and
  `r.colors.out map=c` reads viridis from `other` and grey from PERMANENT. A colour table
  for a plate is therefore an override local to the plate's mapset.
* `r.category map=c@PERMANENT rules=...` stops: `Raster map <c@PERMANENT> not found in
  current mapset`. Put class names in the legend file instead of the map's categories.
* `g.region` changes the region of the mapset the session runs in, so a plate script run in
  PERMANENT rewrites the user's own region; in `report_maps` it rewrites only that mapset's.
* `v.import`, `v.extract` and `r.mapcalc` outputs land in the plate's mapset; reading
  `PERMANENT` by name keeps the data's owner mapset untouched.

## Graticules, collars, relief

**`d.grid`** — `size=` in map units or degrees (`0` = the region's ns-res: 124 880 ink px
of graticule on a 400×400 frame vs 9 940 at `size=200`), `origin=e,n`, `direction=` takes
**`n-s`, `e-w` or `both`** (`direction=ew` is refused), `width`, `color` (lines),
`border_color`, `text_color`, `bgcolor`, `fontsize` (integer, 1-20, default 9 — labels are
the coordinate values). Flags replace lines with marks (`-c` '+' 5 400 ink px, `-d` '.' 4 860,
`-f` fiducial 8 582, vs 9 940 lines) and switch parts off (`-n` no lines → border+labels
only, 2 750; `-b` no border, 9 050; `-t` no labels, 8 790), `-a` aligns the origin to the
east-north corner. `-g`/`-w` draw a geographic grid on the current ellipsoid / WGS84.

**`d.colortable map= lines= columns= color= -n`** — the ink collar of a raster. With no
`lines`/`columns` it fills the *whole canvas* (measured bbox x 2-399, y 1-398, 81 170 ink px
of 160 000), so it belongs in a small frame: `lines=8 columns=1` occupies the top strip
(y 1-98), and inside `GRASS_RENDER_FRAME=300,400,0,250` it lands exactly there
(x 2-249, y 301-398). `-n` drops the collar that shows the NULL colour of floating-point
maps — use it when the map has no `nv` ink to explain (see `cartography/colour-tables`).

**Relief, the way a standard wants it**: shade first, drape the hypsometric tint on top.

```bash
r.relief input=dem output=shade altitude=45 azimuth=315 zscale=1.4 scale=1 --overwrite
r.colors map=dem rules=corpus/cartography/assets/colors/ign_classique_hypsometry.rules
d.shade shade=shade color=dem brighten=10          # brighten: -100..100, default 0
```

`r.relief` defaults to `altitude=30 azimuth=270 zscale=1 scale=1` (`units=` overrides
`scale`), and it leaves NULLs at the region edges (792 null cells of 20 000 measured) —
that is why `d.shade -n` ("respect NULL values") exists. `brighten=` is measurable:
mean frame luminance 31.9 → 38.0 → 47.3 for `brighten=0/20/50` on the same drape. Two
modules to know and one that is broken here: `d.redraw` replays a monitor's queue, and
`r.blend first=a second=b output=bl percent=15` mixes two colormaps into `bl.r/.g/.b`
(rc 0, and it prints the `d.rgb r=bl.r g=bl.g b=bl.b` line to run next).

**`r.blend -c` fails on this machine, and the reason is a local module, not GRASS.** The
`-c` branch of `r.blend` (`scripts/r.blend/r.blend.py:112-134`) runs
`r.composite r=<out>.r g=<out>.g b=<out>.b output=<out>`, expects one map named `<out>`
(core `raster/r.composite/main.c:176` opens exactly that, `Rast_open_c_new(out_name)`), then
stamps metadata on it. Here `r.composite` is the **local addon in `~/dev/r.composite`**
installed over `/usr/local/grass86/bin/r.composite`, and that addon deliberately changed the
default: *"Default — true-colour FCELL writes three lossless floating-point maps:
output.r output.g output.b"*, with `-p` producing a single **palette-indexed CELL** map
instead. Neither is what `r.blend` asks for, so the run ends

```
Writing raster map <blc>...
r.composite complete. True-colour maps <blc.r>, <blc.g>, <blc.b> created.
ERROR: Raster map <blc> not found in current mapset   (then a CalledModuleError traceback,
                                                       r.blend line 142)
```

leaving `blc.r/.g/.b` behind, rc 1. Until the addon offers what `r.blend` wants (a single
true-colour map under `output=`), just run the `d.rgb` on the three channels, or use
`d.shade`. Any other module that calls `r.composite` and reads back `output=` has the same
problem — check with `r.composite --help | head -1`, which should say *Default output: three
true-colour FCELL maps* if this addon is installed.

## Print checklist

1. Decide the surface first: raster plate (`DPI=300`, `WIDTH×HEIGHT` = paper in mm × DPI / 25.4)
   or vector sheet (`DPI=72`, `WIDTH×HEIGHT` = paper in points). Every `width=`, `label_size=`,
   `size=`, `fontsize=` in GRASS is a device pixel, i.e. a point on a vector surface.
2. On a raster surface, **`export GRASS_RENDER_FILE_READ=TRUE`** before the first `d.*` call,
   or the plate contains only its last layer and every command still returns 0.
3. Keep the 1 px floor in mind: `MIN_WIDTH 1` in the cairo driver is the thinnest rule, so
   a 0.2 pt hairline and a 0.5 pt one are the same line (see `cartography/grass-styling`).
4. Expect bitmap lettering in PDF/PS/SVG (`pdfimages`, `pdftotext`); if that is not
   acceptable, ship the high-resolution raster instead.
5. Do not chain layers into a `.pdf`/`.ps`/`.svg` with repeated `d.*` calls, in immediate mode
   or through a monitor — only the last one survives. One plate = one raster surface = many
   `d.*` calls, then wrap the image if a PDF was requested.
6. Check the deliverable, do not trust the exit code: `pdfinfo` (page size), `pdfimages
   -list`, `pdftotext`, and for rasters a plain ink/colour count of the PNG (a real plate has
   hundreds of colours, a truncated one has a handful).
7. Check the format by its first bytes, not its extension: the driver decides it, so
   `GRASS_RENDER_IMMEDIATE=ps GRASS_RENDER_FILE=x.pdf` is really PostScript.
8. If a layer comes out flat, the map may be empty rather than the style being wrong: a band
   with no data renders as one uniform fill with rc 0. `r.info -r` (min/max) and
   `r.univar -g` settle it — and so does `n=` in `r.univar`: 0 of 400 cells is an empty map,
   not a flat one. (A first round of numbers on this page was measured on a map that had come
   out empty this way, and every one of them looked plausible. Note that `x()`/`y()` are not
   the cause: re-checked on this build, `sx = 400 + 300*sin(x()/120.0) + 250*cos(y()/150.0)`
   gives n=400, min 650.15, max 658.51. `e()`/`n()` however are a `Parse error`.)
9. If symbols stop drawing, look at where GRASS finds them, not at your script. `icon=` resolves
   only in `$GRASS_ETCDIR/symbol`, by default the installed `$GISBASE/etc/symbol`. Point the
   variable at the overlay of `scripts/symbol_overlay.sh` rather than linking signs into the
   installation, where any other job can remove them during a run
   (`cartography/grass-styling`). A missing sign is an error message and an empty place on the
   sheet; the script goes on.
10. A class at 50 % opacity cannot be drawn by any `d.*` call: alpha is per-render, and the
   only working route is one image + mask pair per translucent class composited with
   `g.pnmcomp` (this page, above). Costs one extra render per translucent class — and the
   pair only exists under `.ppm` names.
11. Anything with fill patterns, dashed/cased lines, line offsets or a true print scale is
   not a cairo problem to solve but a `ps.map` instruction file
   (`cartography/psmap-print`). If a `ps2pdf` step "produced" a PDF, still check the page:
   a failed run leaves a well-formed one-page error PDF behind.

## Check it yourself

```bash
sed -n '80,140p' ~/dev/grass/lib/display/r_raster.c        # IMMEDIATE vs MONITOR, GRASS_RENDER_FRAME
sed -n '120,200p' ~/dev/grass/lib/cairodriver/graph.c      # extension -> surface, FILE_READ, is_vector
sed -n '110,125p' ~/dev/grass/lib/pngdriver/graph_set.c    # the same read-back gate in the png driver
sed -n '188,242p' ~/dev/grass/display/d.mon/start.c         # the monitor's env file (FILE_READ=TRUE)
sed -n '1,110p' ~/dev/grass/display/d.mon/render_cmd.py    # the queue, adjust_region, FRAME tags
awk '/^def calculate_frame/,/^def create_frame/' ~/dev/grass/scripts/d.frame/d.frame.py   # what d.frame stores
sed -n '42,57p'  ~/dev/grass/scripts/d.out.file/d.out.file.py   # d.out.file only queues a command
sed -n '110,135p' ~/dev/grass/scripts/r.blend/r.blend.py    # the r.composite call that -c runs
sed -n '20,35p' ~/dev/grass/lib/pngdriver/write.c           # the mask .pgm exists only in the .ppm branch
sed -n '1,55p' ~/dev/grass/ps/ps.map/input.c; sed -n '21,75p' ~/dev/grass/ps/ps.map/r_paper.c   # ps.map blocks read until a lone end
# the alpha pair and the blend: comp ends 50 % blue over red (127:0:126)
grass --tmp-project XY --exec bash -c '
  g.region n=100 s=0 e=100 w=0 res=2 -a
  v.mkgrid --overwrite map=g grid=5,5 type=area; v.random --overwrite output=p npoints=20
  export GRASS_RENDER_WIDTH=200 GRASS_RENDER_HEIGHT=200
  GRASS_RENDER_FILE=/tmp/a.ppm GRASS_RENDER_FILE_READ=TRUE GRASS_RENDER_TRANSPARENT=TRUE d.vect map=g type=area fill_color=255:0:0 color=none
  GRASS_RENDER_FILE=/tmp/b.ppm GRASS_RENDER_FILE_READ=TRUE GRASS_RENDER_TRANSPARENT=TRUE d.vect map=p icon=basic/circle size=8 fcolor=0:0:255 color=0:0:255
  g.pnmcomp input=/tmp/a.ppm,/tmp/b.ppm mask=/tmp/a.pgm,/tmp/b.pgm opacity=1.0,0.5 bgcolor=255:255:255 width=200 height=200 output=/tmp/comp.ppm
  ls /tmp/a.ppm /tmp/a.pgm /tmp/b.ppm /tmp/b.pgm /tmp/comp.ppm
  python3 -c "from PIL import Image; print(sorted(Image.open(\"/tmp/comp.ppm\").convert(\"RGB\").getcolors(), reverse=True))"'
# the stacking rule, in one session: 1 colour without the variable, ~190 with it
grass --tmp-project XY --exec bash -c '
  g.region n=1000 s=0 e=1000 w=0 res=10 -m
  r.mapcalc --overwrite "dem = 100 + row()*9 + col()*4" >/dev/null; r.colors map=dem color=terrain >/dev/null
  v.mkgrid --overwrite map=ln grid=8,8 type=line >/dev/null
  export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_WIDTH=400 GRASS_RENDER_HEIGHT=400
  for v in unset TRUE; do f=/tmp/s_$v.png; rm -f $f; export GRASS_RENDER_FILE=$f
    if [ $v = TRUE ]; then export GRASS_RENDER_FILE_READ=TRUE; else unset GRASS_RENDER_FILE_READ; fi
    d.rast map=dem >/dev/null; d.vect map=ln type=line width=10 color=0:0:0 >/dev/null
    python3 -c "from PIL import Image; px=list(Image.open(\"$f\").convert(\"RGB\").getdata()); print(\"$v:\", len(set(px)-{(255,255,255)}), \"colours in the plate\")"
  done'
grass --tmp-project XY --exec bash -c 'export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE=/tmp/t.pdf GRASS_RENDER_WIDTH=842 GRASS_RENDER_HEIGHT=595; d.text size=5 at=5,5 font=DejaVuSans text="hello"; pdfinfo /tmp/t.pdf | grep -i "page size"; pdfimages -list /tmp/t.pdf | tail -3; pdftotext /tmp/t.pdf - | cat -A'
grass --tmp-project XY --exec bash -c 'export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_WIDTH=300 GRASS_RENDER_HEIGHT=300 GRASS_RENDER_FILE_READ=TRUE; for f in DejaVuSans NotAFont romans; do export GRASS_RENDER_FILE=/tmp/f_$f.png; rm -f /tmp/f_$f.png; d.text size=6 align=ll at=3,3 font=$f text="Aa ville 1234"; done; for f in DejaVuSans NotAFont romans; do python3 -c "
from PIL import Image
im=Image.open(\"/tmp/f_$f.png\").convert(\"RGB\"); print(\"$f\", sum(1 for c in im.getdata() if c!=(255,255,255)))"; done'   # the last two numbers are equal: the fallback is silent
d.mon --help; d.out.file --help; d.frame --help; d.grid --help; d.colortable --help; d.shade --help
```

And every shipped script at once, with the colour of each class read back from its sheet:

```bash
bash scripts/check_render_runtime.sh       # about 8 min; SECTIONS= and ONLY= limit it
```
