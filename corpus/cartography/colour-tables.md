# Colour tables in GRASS: what a `r.colors` rules file may contain

`r.colors rules=` is how a published palette reaches a raster. The parser is much stricter
than most style sheets assume, and its failure mode is partly *silent*, so this page states
the grammar from the source plus what each form does on this build (GRASS 8.6.0dev,
`/usr/local/grass86`; everything below was run in `grass --tmp-project XY`).

Every shipped rules file, class tables and hypsometric tables alike, is applied to a scratch
raster at build time and passes; they are in `corpus/cartography/assets/colors/`
(`grass_mapstyle(palette=…)` prints the verdict per style).

## The grammar: one value, one colour, per line

`lib/raster/color_rules.c:64-70` reduces every rule line to two things:

```c
sscanf(buf, "%s %[^\n]", value, color)   /* first token = value, the REST = colour */
G_str_to_color(color, r, g, b)           /* that rest must be one colour string */
```

So a line is `value colour`. Verified behaviour of each form:

| line | result |
|---|---|
| `0 255:0:0` | ok — point rule |
| `0 #123456` | ok — hex is a colour string |
| `0 red` | ok — colour names are accepted |
| `50% 255:0:0` | ok — a percent value is mapped onto the map range (`color_rules.c:84-91`) |
| `-1050 120:120:120` | ok — negative values fine |
| `nv 255:255:255` | ok, **if the file has other rules too** — a file whose only line is `nv` fails with `Unable to load rules file` |
| `default 200:200:200` | ok (`color_rules.c:74-77`) |
| `x 120:120:120` | **rejected**: `bad rule (invalid value): [x 120:120:120]` — this build has no "remainder" keyword |
| `0 m 255:255:255` | **rejected**: `bad rule (syntax error in the color format)` — a unit token is not a colour |
| `0 1499 234:220:193` | **rejected**, same message — see the trap below |
| `0% 50% 255:0:0` | **rejected** — `50% 255:0:0` landed in the colour slot |
| `interp linear` | **rejected** — not a rule keyword |
| `# comment`, blank lines | ok, ignored |

**The trap**: the `value1 value2 colour` "range rule" that old examples show is *not* a
range here. `value1` becomes the value, and `"value2 colour"` is handed to the colour
parser, whose `%d %d %d` fallback happily reads three numbers out of it. So

* `0 100 255:0:0` is **accepted and wrong** — it paints the point 0 with the colour
  `100:255:0`, not the band 0-100;
* `0 1499 234:220:193` is **rejected** only because 1499 is not a valid 0-255 component.

Never write a three-number line. If a band must exist, write it as two point rules.

## Hard-edged bands: pin both ends

Between two different point rules the display driver **interpolates**. Measured on a
100-cell float ramp with `0 0:0:0` / `100 255:255:255`: 21 distinct greys drawn. Pin each
band at both ends and the same ramp renders exactly 2 colours:

```
0 234:220:193
1499 234:220:193        # 1500 m
1500 228:203:167
2500 228:203:167
```

That is the shape of every shipped `*_hypsometry.rules`; the report's band tables said
`0 m 255:255:255` and `0 1499 234:220:193`, both invalid here, so `grassify_hypsometry()`
converts them (36 bands) and the build then runs `r.colors` on each file to prove it loads
(`rules_ok: 18`, `rules_failed: {}`).

## Class palettes are a table, not a colour ramp

A class scheme should not be squeezed into a continuous ramp. The machine table
`corpus/cartography/assets/colors/<style>_class.csv` carries one row per class
(`cls, geom, group, ink_rgb, fill_rgb, width_pt, dash, casing_rgb, casing_pt, glyph,
symbol_line, opacity, named_in_standard, provenance`) and is what `grass_mapstyle(cls=…)`
reads. Two practical consequences:

* `width_pt` is **points at print scale** — convert before using it
  (`px = pt × DPI / 72`, see `cartography/grass-styling`);
* `dash`, `casing_rgb`, `opacity` have no `d.vect` counterpart on this build; the workarounds
  are in `cartography/grass-styling`.

If the classes are already integer categories in a raster, a rules file with one point rule
per category is the right object — that is what the shipped `<style>.rules` files are
(`1 0:0:0`, `2 143:163:204`, …).

## Checking a table

```bash
r.colors map=dem rules=corpus/cartography/assets/colors/ign_classique_hypsometry.rules
r.colors.out map=dem                    # back the rules out again
r.colors.out map=dem format=json color_format=rgb
r.colors -l                              # the built-in table names (also -d with descriptions)
```

`r.colors.out` has no `-e` flag on this build (only `-p`, percentages). `r.colors` itself
takes `-r` (remove), `-w` (write only if none), `-n` (invert), `-g`/`-a` (logarithmic),
`-e` (histogram equalization) — the last three rescale the *values*, so they destroy the
band-to-altitude correspondence a standard defines. Do not combine them with a rules file
from a style.

Contrast is measured at ingest, per style: `min_contrast`, `max_contrast` and
`inks_below_3:1` (inks closer than 3:1 to the paper) come back with
`grass_mapstyle(palette=…)`. Re-measuring one ink in ten lines:

```python
def lum(c):                      # c = (r,g,b) 0-255
    f = [v / 255 for v in c]
    f = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in f]
    return 0.2126 * f[0] + 0.7152 * f[1] + 0.0722 * f[2]
def contrast(a, b):              # 1.0 (identical) .. 21.0 (black on white)
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)
```

## What the surveyed standards actually do about legibility

The counts that come back with `grass_mapstyle(palette=…)` are measured **against white
paper** (that is why several maxima are exactly 21.00 — black on white — and `fr_ign25` tops
out at 18.24): `distinct_inks` counts each distinct colour value used by the style (ink,
fill and hypsometric band), and `inks_below_3:1` counts those with a WCAG ratio under 3:1.
Re-counting from the shipped class tables with the formula above lands within a few values
of the surveyed numbers once inks, fills and the hypsometric ramp are all included, so the
definition is "every colour the style can put on paper", not "every class".

| palette | distinct inks | coverage % | bands | contrast range | inks < 3:1 |
|---|---|---|---|---|---|
| `at_km50` | 23 | 41.6 | 0 | 1.05-21.00 | 15 |
| `atkis_sk25` | 24 | 66.4 | 0 | 1.01-21.00 | 18 |
| `be_top25` | 27 | 45.6 | 0 | 1.03-21.00 | 19 |
| `be_top50` | 28 | 45.6 | 0 | 1.06-21.00 | 21 |
| `ca_nts50` | 13 | 97.3 | 0 | 1.09-21.00 | 9 |
| `ch_basemap` | 32 | 32.2 | 0 | 1.09-21.00 | 19 |
| `cz_ztm25` | 25 | 57.7 | 0 | 1.07-20.87 | 14 |
| `es_mtn25` | 21 | 46.3 | 0 | 1.03-21.00 | 17 |
| `eu_clc` | 27 | 18.8 | 0 | 1.04-21.00 | 20 |
| `fi_m100` | 29 | 38.3 | 0 | 1.02-21.00 | 18 |
| `fr_ign25` | 13 | 97.3 | 0 | 1.01-18.24 | 6 |
| `id_sni25` | 14 | 46.3 | 0 | 1.05-21.00 | 12 |
| `ie_disc50` | 23 | 36.9 | 11 | 1.04-20.70 | 19 |
| `ign_attenue` | 51 | 81.9 | 8 | 1.05-21.00 | 48 |
| `ign_classique` | 50 | 81.9 | 8 | 1.08-21.00 | 28 |
| `ign_gris` | 44 | 81.9 | 8 | 1.06-21.00 | 29 |
| `ign_planign` | 53 | 81.9 | 8 | 1.11-21.00 | 36 |
| `ign_transparent` | 50 | 81.9 | 8 | 1.11-21.00 | 34 |
| `jp_dtk25` | 17 | 45.0 | 0 | 1.01-21.00 | 11 |
| `nato_mgcp50` | 14 | 69.1 | 0 | 1.06-21.00 | 10 |
| `no_n50` | 31 | 49.0 | 0 | 1.01-21.00 | 15 |
| `nz_topo50` | 15 | 47.7 | 0 | 1.08-21.00 | 10 |
| `osm_hot` | 41 | 46.3 | 0 | 1.07-14.70 | 31 |
| `ph_pms50k` | 13 | 50.3 | 0 | 1.11-21.00 | 12 |
| `pl_mt25` | 32 | 56.4 | 0 | 1.03-21.00 | 19 |
| `ppr_hazard` | 9 | 18.8 | 0 | 1.26-15.53 | 5 |
| `pt_et10k` | 7 | 47.7 | 0 | 1.30-21.00 | 3 |
| `sg_onemap` | 11 | 13.4 | 0 | 1.06-19.82 | 8 |
| `uk_osmm` | 33 | 30.2 | 0 | 1.07-21.00 | 22 |
| `un_ocha` | 8 | 8.1 | 0 | 1.13-15.13 | 5 |
| `un_unhcr` | 9 | 7.4 | 0 | 1.18-17.40 | 6 |
| `us_usgs_tm` | 13 | 97.3 | 0 | 1.12-17.04 | 7 |
| `vn_qcvn88` | 16 | 20.1 | 0 | 1.07-21.00 | 11 |
| `za_sd20_provincial` | 15 | 14.8 | 0 | 1.13-21.00 | 9 |
| `za_sd6_1000k` | 13 | 36.9 | 12 | 1.29-21.00 | 8 |
| `za_sd6_250k` | 14 | 41.6 | 14 | 1.24-21.00 | 9 |
| `za_sd6_500k` | 14 | 38.9 | 9 | 1.24-21.00 | 9 |
| `za_sd6_50k` | 17 | 59.1 | 0 | 1.29-21.00 | 10 |

Read that column as what it is: **a topographic style is mostly pale fills**, and the low
ratios are the *ground* the map stands on, not a defect. The same numbers regrouped by theme
(`group` in the class table, all 38 compiled styles pooled, distinct values only) say more:

| theme | distinct inks | median hue (range) | median value | median contrast | share < 3:1 |
|---|---|---|---|---|---|
| `vegetation` | 170 | 81 (0-300) | 0.95 | 1.29 | 88 % |
| `transport_road` | 147 | 34 (0-359) | 0.85 | 2.44 | 60 % |
| `settlement` | 126 | 39 (0-351) | 0.90 | 1.40 | 84 % |
| `hydrography` | 92 | 180 (0-240) | 0.92 | 1.61 | 73 % |
| `boundaries` | 89 | 113 (0-352) | 0.86 | 2.67 | 62 % |
| `services` | 88 | 25 (0-348) | 0.80 | 3.59 | 42 % |
| `relief` | 64 | 30 (0-289) | 0.75 | 3.00 | 50 % |
| `transport_rail` | 58 | 0 (0-358) | 0.75 | 3.50 | 41 % |
| `energy` | 33 | 0 (0-347) | 0.64 | 4.00 | 27 % |
| `risk` | 26 | 74 (0-351) | 0.95 | 1.70 | 69 % |
| `marks` | 19 | 0 (0-346) | 0.74 | 4.57 | 26 % |
| `toponymy` | 4 | 0 (0-0) | 0.09 | 17.91 | 0 % |

The conventions the textbooks describe are visible in the numbers, and each one has a cost
in this GRASS:

* **water is blue and pale**: hydrography inks `0:145:255`, `46:125:191`, `63:134:190` with
  fills `128:217:255`, `168:203:228` — median hue 180, 73 % under 3:1. Nothing to do, but
  blue-on-white is the worst pair for a projector: that is a venue problem, not a style one.
* **vegetation is green and the palest of all** (median value 0.95, 88 % under 3:1): woods
  are meant to recede. Expect them to fail any screen-contrast test and do not "fix" the
  standard to pass it.
* **relief is brown/beige and dark enough to read**: the compiled relief fills are
  `242:242:240 → 232:220:192 → 217:200:169 → 128:77:25`, i.e. a tint ramp ending in brown,
  with a higher median contrast than vegetation, water or settlement. In GRASS the ramp goes in
  `r.colors rules=` (`assets/colors/*_hypsometry.rules`, 8 bands for the five IGN styles, 9 to 14 for the Irish and South African ones) and
  the shading on top with `d.shade` — see `cartography/output-composition`.
* **settlement and transport are greys and reds**: dark greys `20:20:20`, `26:26:26`,
  `102:102:102` for built mass, greys `200:200:200…227:227:227` for road casings, red
  `255:0:51` for motorways. Grey families are where styles get *genuinely* close to each
  other: counting pairs of distinct inks whose channels all differ by less than 30/255,
  `ign_gris` has **297 of 861** such pairs and `ign_attenue` **359 of 1 225**, while
  `be_top25` has 7 of 378 and `fr_ign25` 0 of 78. A quiet IGN style separates classes by
  5 grey levels, which is a printer decision, not a screen decision: on a monitor, darken
  the inks you actually need to distinguish (and say so — it is then no longer the standard).
* **lettering is near-black**: `toponymy` is `0:0:0`, `20:20:20`, `26:26:26`, `28:28:28` in
  every style that styles it — the only theme where nothing falls under 3:1. Keep
  `label_color=` at that value and put the effort into the halo instead
  (`label_bcolor=`, measured to draw a real outline: see `cartography/type-labels`).
* **italic water names, casings under lines, size by hierarchy** are all *extra calls* here,
  never extra options: an oblique look means naming an oblique fontcap face
  (`font=DejaVuSans-Oblique`), a casing is the same feature drawn twice with a wider
  `width=` first, and a three-tier lettering hierarchy is three `d.vect` passes with three
  `label_size=` values (`cartography/type-labels` has the pattern).
* **translucent classes** cannot be expressed in a colour table or by one `d.vect` call. The
  shipped scripts draw them apart and blend with `g.pnmcomp` over the paper colour; for a map
  over an image, blend over that image instead (`cartography/output-composition`).

To list the classes that are thin against paper in one shipped style:

```bash
.venv/bin/python - <<'EOF'
import csv
def lum(c):
    f=[v/255 for v in c]; f=[v/12.92 if v<=0.03928 else ((v+0.055)/1.055)**2.4 for v in f]
    return .2126*f[0]+.7152*f[1]+.0722*f[2]
def cr(a): return (1.05)/(min(lum(a),1)+0.05) if lum(a)<=1 else 21.0
def rgb(s):
    return tuple(int(s[i:i+2],16) for i in (1,3,5)) if s.startswith("#") else tuple(int(x) for x in s.split(":")[:3])
p="corpus/cartography/assets/colors/ign_classique_class.csv"
rows=[(r["cls"],r["geom"],rgb(r["ink_rgb"])) for r in csv.DictReader(open(p)) if r["ink_rgb"]]
for cls,geom,c in sorted(rows, key=lambda t: cr(t[2]))[:12]:
    print("%-28s %-8s %-15s %.2f:1" % (cls, geom, ":".join(map(str,c)), cr(c)))
EOF
```

## Check it yourself

```bash
sed -n '55,100p' ~/dev/grass/lib/raster/color_rules.c     # value + colour, nothing else
grass --tmp-project XY --exec r.colors --help             # flags and the built-in tables
grass --tmp-project XY --exec r.colors.out --help         # -p only, format/color_format
```
