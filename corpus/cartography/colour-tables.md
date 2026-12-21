# Colour tables in GRASS: what a `r.colors` rules file may contain

`r.colors rules=` is how a published palette reaches a raster. The parser is much stricter
than most style sheets assume, and its failure mode is partly *silent*, so this page states
the grammar from the source plus what each form does on this build (GRASS 8.6.0dev,
`/usr/local/grass86`; everything below was run in `grass --tmp-project XY`).

Eighteen shipped rules files are applied to a scratch raster at build time and all pass:
11 class tables and 7 hypsometric tables in `corpus/cartography/assets/colors/`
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

## Check it yourself

```bash
sed -n '55,100p' ~/dev/grass/lib/raster/color_rules.c     # value + colour, nothing else
grass --tmp-project XY --exec r.colors --help             # flags and the built-in tables
grass --tmp-project XY --exec r.colors.out --help         # -p only, format/color_format
```
