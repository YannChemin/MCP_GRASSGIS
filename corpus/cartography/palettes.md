# Compiled map styles (palettes) and how to apply them in GRASS

One entry per surveyed standard that could be turned into machine-readable rules.
`coverage` is how much of the 149-class topographic vocabulary (`classes.md`) the standard
names; `inks<3:1` counts inks whose WCAG contrast to paper is under 3:1 (quiet background
cartography, not a defect - but do not reuse those inks for linework that must read).
Colour model provenance is carried verbatim: a CMYK separation converted to sRGB without an
ICC profile is a translation, and says so.

| palette | standard | coverage | inks | inks<3:1 | hypsometry from | ink model |
|---|---|---|---|---|---|---|
| **atkis_sk25** | EU-DE-0002 | 66.4% | 24 | 18 | - m | CMYK percent (normative) -> sRGB (converted) |
| **ca_nts50** | CA-NRCAN-0001 | 97.3% | 13 | 9 | - m | CMYK percent (normative) -> sRGB (converted, unprofiled) |
| **eu_clc** | EU-CLC-COLOURS | 15.4% | 20 | 15 | - m | sRGB decimal triplets |
| **fr_ign25** | FR-IGN-0001 | 97.3% | 13 | 6 | - m | six separations, each with one full-strength value and one s |
| **ign_attenue** | FR-IGN-0004 | 81.9% | 51 | 48 | 1500 m | hex sRGB, as published |
| **ign_classique** | FR-IGN-0004 | 81.9% | 50 | 28 | 1500 m | hex sRGB, as published |
| **ign_gris** | FR-IGN-0004 | 81.9% | 44 | 29 | 1000 m | hex sRGB, as published |
| **ign_planign** | FR-IGN-0004 | 81.9% | 53 | 36 | 1500 m | hex sRGB, as published |
| **ign_transparent** | FR-IGN-0004 | 81.9% | 50 | 34 | 1500 m | hex sRGB, as published |
| **ppr_hazard** | FR-ENV-0001 | 18.8% | 9 | 5 | - m | sRGB, thematic overlay over a neutralised base |
| **us_usgs_tm** | US-USGS-0008 | 97.3% | 13 | 7 | - m | five numbered separations plus screens; ink values reconstru |

## Applying a style in GRASS

```bash
# 1. a class-coded raster (cat = scheme class code) -> r.colors rules
r.colors map=landcover rules=$GRASSGIS/corpus/cartography/assets/colors/ign_classique.rules

# 2. vectors: GRASS styles a whole map per d.vect call, so one call per class,
#    filtered on the class column - exactly what the generated render scripts do.
#    GRASS_RENDER_FILE_READ=TRUE is what makes the calls stack into one plate:
export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE=plate.png \
       GRASS_RENDER_WIDTH=3508 GRASS_RENDER_HEIGHT=2480 GRASS_RENDER_FILE_READ=TRUE
SPEC=commune_style DPI=300 bash $GRASSGIS/corpus/cartography/assets/render/render_ign_classique.sh

# 3. relief: the hypsometric ramp of the standard itself, pinned band by band
r.colors map=dem rules=$GRASSGIS/corpus/cartography/assets/colors/ign_classique_hypsometry.rules
```

> `$GRASSGIS` is this repository (`~/dev/MCP_GRASSGIS`). Inks are `R:G:B` or `#RRGGBB` - both
> are accepted by `d.vect color=` and by `r.colors rules=` (verified against this build).
> Four things a standard prescribes that GRASS cannot do, and what to do instead, are in
> `grass-styling.md`: no dashes, no casings, no fill patterns, no vector transparency.

## atkis_sk25 - ATKIS-SK25 Signaturkatalog, ColorTable-SYCAT025

- **standard**: `EU-DE-0002` - **origin**: measured
- **ink model**: CMYK percent (normative) -> sRGB (converted)
- **classes**: 99 named / 147 styled of 149 (66.4%), 48 substituted
- **contrast**: min 1.01:1, max 21.00:1, 18 inks below 3:1
- **source**: https://sg.geodatenzentrum.de/web_public/adv/sk/v2.1.3/atkis/docAtkisSK25/html/ColorTable-SYCAT025.html (accessed 2026-12-20)
- **provenance**: Parsed from the colour table published by the AdV via BKG (https://sg.geodatenzentrum.de/web_public/adv/sk/v2.1.3/atkis/docAtkisSK25/html/ColorTable-SYCAT025.html). The standard defines each ink by a CMYK quadruplet only, addressed by a semantic German name; the hex values below are a synthetic conversion without ICC profile or paper gain, recorded so the screen plate is honest about being a translation of a print st

**Assets**:

- `corpus/cartography/assets/colors/atkis_sk25.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/atkis_sk25_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_atkis_sk25.sh` - d.vect render script

From the generated script's own header:

```
ingest note: 141 paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes device pixels, so run the script with DPI=<the resolution you render at> (default 150)
```

## ca_nts50 - National Topographic System, polychrome 1:50 000

- **standard**: `CA-NRCAN-0001` - **origin**: converted: CMYK recipes as published, hex by synthetic conversion (no ICC)
- **ink model**: CMYK percent (normative) -> sRGB (converted, unprofiled)
- **classes**: 145 named / 149 styled of 149 (97.3%), 4 substituted
- **contrast**: min 1.09:1, max 21.00:1, 9 inks below 3:1
- **source**: https://ftp.maps.canada.ca/pub/nrcan_rncan/raster/toporama/doc/maps.nrcan.gc.ca_cartospecs.pdf (accessed 2026-12-20)
- **provenance**: Colour recipes and symbol number blocks from the NTS Polychrome Map Standards and Specifications at 1:50 000, version 2.0, as retrieved from the official mirror (see research/D-north-america.md [CA-NRCAN-0001], [CA-NRCAN-0007]). Nine printing colours; boundaries are drawn in three screens of black; hydrography and the UTM grid share one blue.

**Assets**:

- `corpus/cartography/assets/colors/ca_nts50.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ca_nts50_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ca_nts50.sh` - d.vect render script

From the generated script's own header:

```
ingest note: 156 paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes device pixels, so run the script with DPI=<the resolution you render at> (default 150)
```

## eu_clc - Corine Land Cover, légende colorée officielle

- **standard**: `EU-CLC-COLOURS` - **origin**: measured (as shipped by an engine)
- **ink model**: sRGB decimal triplets
- **classes**: 23 named / 147 styled of 149 (15.4%), 124 substituted
- **contrast**: min 1.04:1, max 21.00:1, 15 inks below 3:1
- **provenance**: Read from the colour rules file installed by GRASS GIS (/usr/local/grass86/etc/colors/corine), which is a verbatim implementation of the EEA CLC legend: `r.color -c corine` applies it. Chosen over a transcription of the EEA document because the report is about how a standard reaches the plate, and this is the transmission observed in situ. The palette is bound to the 5-digit CLC code, never to the class name, which i

**Assets**:

- `corpus/cartography/assets/colors/eu_clc.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/eu_clc_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_eu_clc.sh` - d.vect render script

From the generated script's own header:

```
ingest note: 151 paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes device pixels, so run the script with DPI=<the resolution you render at> (default 150)
```

## fr_ign25 - Carte IGN 1:25 000 Type 2010 — séparation en six encres

- **standard**: `FR-IGN-0001` - **origin**: reconstructed: six ink families of the printed sheet, anchored on the inks measured in FR-IGN-0004
- **ink model**: six separations, each with one full-strength value and one screen tint
- **classes**: 145 named / 149 styled of 149 (97.3%), 4 substituted
- **contrast**: min 1.01:1, max 18.24:1, 6 inks below 3:1
- **provenance**: The 1:25 000 specification of IGN (edition 2010) assigns each sign to one of six printing inks and prescribes screen percentages rather than colours. The families below are taken from that document; the hex values are the measured inks of the agency's own current digital style, one per family, so the plate differs from the digital product only in the number of inks allowed. Converting a family to a hue is an interpre

**Assets**:

- `corpus/cartography/assets/colors/fr_ign25.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/fr_ign25_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_fr_ign25.sh` - d.vect render script

From the generated script's own header:

```
ingest note: 155 paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes device pixels, so run the script with DPI=<the resolution you render at> (default 150)
```

## ign_attenue - Plan IGN (BD TOPO), style «attenue»

- **standard**: `FR-IGN-0004` - **origin**: measured
- **ink model**: hex sRGB, as published
- **classes**: 122 named / 147 styled of 149 (81.9%), 25 substituted
- **contrast**: min 1.05:1, max 21.00:1, 48 inks below 3:1
- **hypsometry**: 8 bands, lowest at 1500 m
- **source**: https://data.geopf.fr/annexes/ressources/vectorTiles/styles/PLAN.IGN/attenue.json (accessed 2026-12-20)
- **provenance**: Read mechanically out of the style file published by IGN. Every ink is a value from the file, never a transcription; every width is the value the file gives at tile level 16, which is how a zoom-dependent web style was made comparable with a millimetre-and-scale paper specification.

**Assets**:

- `corpus/cartography/assets/colors/ign_attenue.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ign_attenue_hypsometry.rules` - hypsometric rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ign_attenue_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ign_attenue.sh` - d.vect render script

From the generated script's own header:

```
ingest note: 142 paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes device pixels, so run the script with DPI=<the resolution you render at> (default 150)
```

## ign_classique - Plan IGN (BD TOPO), style «classique»

- **standard**: `FR-IGN-0004` - **origin**: measured
- **ink model**: hex sRGB, as published
- **classes**: 122 named / 147 styled of 149 (81.9%), 25 substituted
- **contrast**: min 1.08:1, max 21.00:1, 28 inks below 3:1
- **hypsometry**: 8 bands, lowest at 1500 m
- **source**: https://data.geopf.fr/annexes/ressources/vectorTiles/styles/PLAN.IGN/classique.json (accessed 2026-12-20)
- **provenance**: Read mechanically out of the style file published by IGN. Every ink is a value from the file, never a transcription; every width is the value the file gives at tile level 16, which is how a zoom-dependent web style was made comparable with a millimetre-and-scale paper specification.

**Assets**:

- `corpus/cartography/assets/colors/ign_classique.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ign_classique_hypsometry.rules` - hypsometric rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ign_classique_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ign_classique.sh` - d.vect render script

From the generated script's own header:

```
ingest note: 142 paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes device pixels, so run the script with DPI=<the resolution you render at> (default 150)
```

## ign_gris - Plan IGN (BD TOPO), style «gris»

- **standard**: `FR-IGN-0004` - **origin**: measured
- **ink model**: hex sRGB, as published
- **classes**: 122 named / 147 styled of 149 (81.9%), 25 substituted
- **contrast**: min 1.06:1, max 21.00:1, 29 inks below 3:1
- **hypsometry**: 8 bands, lowest at 1000 m
- **source**: https://data.geopf.fr/annexes/ressources/vectorTiles/styles/PLAN.IGN/gris.json (accessed 2026-12-20)
- **provenance**: Read mechanically out of the style file published by IGN. Every ink is a value from the file, never a transcription; every width is the value the file gives at tile level 16, which is how a zoom-dependent web style was made comparable with a millimetre-and-scale paper specification.

**Assets**:

- `corpus/cartography/assets/colors/ign_gris.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ign_gris_hypsometry.rules` - hypsometric rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ign_gris_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ign_gris.sh` - d.vect render script

From the generated script's own header:

```
ingest note: 142 paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes device pixels, so run the script with DPI=<the resolution you render at> (default 150)
```

## ign_planign - Plan IGN (BD TOPO), style «standard»

- **standard**: `FR-IGN-0004` - **origin**: measured
- **ink model**: hex sRGB, as published
- **classes**: 122 named / 147 styled of 149 (81.9%), 25 substituted
- **contrast**: min 1.11:1, max 21.00:1, 36 inks below 3:1
- **hypsometry**: 8 bands, lowest at 1500 m
- **source**: https://data.geopf.fr/annexes/ressources/vectorTiles/styles/PLAN.IGN/standard.json (accessed 2026-12-20)
- **provenance**: Read mechanically out of the style file published by IGN. Every ink is a value from the file, never a transcription; every width is the value the file gives at tile level 16, which is how a zoom-dependent web style was made comparable with a millimetre-and-scale paper specification.

**Assets**:

- `corpus/cartography/assets/colors/ign_planign.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ign_planign_hypsometry.rules` - hypsometric rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ign_planign_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ign_planign.sh` - d.vect render script

From the generated script's own header:

```
ingest note: 142 paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes device pixels, so run the script with DPI=<the resolution you render at> (default 150)
```

## ign_transparent - Plan IGN (BD TOPO), style «transparent»

- **standard**: `FR-IGN-0004` - **origin**: measured
- **ink model**: hex sRGB, as published
- **classes**: 122 named / 147 styled of 149 (81.9%), 25 substituted
- **contrast**: min 1.11:1, max 21.00:1, 34 inks below 3:1
- **hypsometry**: 8 bands, lowest at 1500 m
- **source**: https://data.geopf.fr/annexes/ressources/vectorTiles/styles/PLAN.IGN/transparent.json (accessed 2026-12-20)
- **provenance**: Read mechanically out of the style file published by IGN. Every ink is a value from the file, never a transcription; every width is the value the file gives at tile level 16, which is how a zoom-dependent web style was made comparable with a millimetre-and-scale paper specification.

**Assets**:

- `corpus/cartography/assets/colors/ign_transparent.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ign_transparent_hypsometry.rules` - hypsometric rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ign_transparent_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ign_transparent.sh` - d.vect render script

From the generated script's own header:

```
ingest note: 142 paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes device pixels, so run the script with DPI=<the resolution you render at> (default 150)
```

## ppr_hazard - Plans de prévention des risques et aléas nationaux

- **standard**: `FR-ENV-0001` - **origin**: de-facto: the code prescribes the document, not the ink; orange/yellow for clay hazard are published values
- **ink model**: sRGB, thematic overlay over a neutralised base
- **classes**: 28 named / 149 styled of 149 (18.8%), 121 substituted
- **contrast**: min 1.26:1, max 15.53:1, 5 inks below 3:1
- **provenance**: Zone definitions from articles R. 562-1 to R. 562-11-9 of the Code de l'environnement (FR-ENV-0001) and from the national clay shrink-swell hazard map specification at 1:125 000 (FR-ENV-0002). No colour value is prescribed by the PPR text; the palette records the convention observed in published plans and marks it as unattributable, which is itself the finding.

**Assets**:

- `corpus/cartography/assets/colors/ppr_hazard.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ppr_hazard_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ppr_hazard.sh` - d.vect render script

From the generated script's own header:

```
ingest note: 142 paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes device pixels, so run the script with DPI=<the resolution you render at> (default 150)
```

## us_usgs_tm - USGS topographic quadrangle, modèle à cinq séparations

- **standard**: `US-USGS-0008` - **origin**: reconstructed: plate assignment measured from Table 5-1, ink values ours
- **ink model**: five numbered separations plus screens; ink values reconstructed
- **classes**: 145 named / 149 styled of 149 (97.3%), 4 substituted
- **contrast**: min 1.12:1, max 17.04:1, 7 inks below 3:1
- **provenance**: Feature-to-separation assignment from Table 5-1 "Color Composites and Feature Separations" of USGS Standards for Topographic Maps, Part 5, and from the six-colour statement of US-USGS-0025 (black, blue, green, red, brown, purple: green for woodland, brown for contours). The USGS publishes no numeric colour in that document, so the inks below are reconstructions of the traditional quadrangle hues and are marked as suc

**Assets**:

- `corpus/cartography/assets/colors/us_usgs_tm.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/us_usgs_tm_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_us_usgs_tm.sh` - d.vect render script

From the generated script's own header:

```
ingest note: 156 paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes device pixels, so run the script with DPI=<the resolution you render at> (default 150)
```

## Machine-checked against this build

Every `d.*` call in the render scripts was checked option-by-option against the interfaces in
`src/grassgis/data/modules.json` (this machine's GRASS), and every `.rules` file was applied to
a scratch raster with `r.colors` by `scripts/build_cartography.py` at build time:

- 11 `d.legend.vect` calls, 1729 `d.vect` calls - all options exist here
- no unknown module, option or flag in any script
- 16 rules file(s) applied without error by `r.colors`

Applied at ingest by `scripts/build_cartography.py` (visible in each script's header notes),
because the report's GRASS backend was written against a different GRASS build:

- 1143 option name(s) renamed (`icon_size`→`size`, `label_column`→`attribute_column`, `labl_*`→`label_*`/`font`);
- 1611 paper-unit value(s) wrapped in `$(px_pt …)`/`$(px_cm …)` - `width`, `label_size`
  and `fontsize` are device pixels here while the standards state pt at print scale, so run
  a script with `DPI=<the resolution you render at>` (default 150);
- 8 sub-millimetre `size=` values turned into `size=0`, which is how this `d.vect`
  says `no glyph, label only`;
- 1729 themed `layer=<name>` value(s) turned into `layer=$L_<name>` (default 1) -
  `layer=` is numeric here and a name parses as 0 and aborts;
- 440 `type=boundary+centroid` turned into `type=area` - the compound is not one
  of this `d.vect`'s types, while `type=area` fills with `fill_color` and outlines with `color`
  (`color=none` leaves it unstroked; `type=boundary,centroid` strokes and draws centroid symbols);
- 440 `alpha=` removed - this `d.vect` has no transparency option;
- 0 glyph file(s) rewritten onto the grammar lib/symbol/read.c parses
  (`COLOR r g b`, not `COLOR r:g:b`; a `RING` holds `LINE` elements, so a bare coordinate
  list has to be wrapped) - as generated, those glyphs did not load at all;
- 1959 legend rows written into one `.legend` file per style and passed to
  `d.legend.vect input=` - without a legend file that module stops with
  `No legend file defined`, and `d.vect` appends to `$GRASS_LEGEND_FILE` on every run;
- 11 glyph director(ies) linked into `$GISBASE/etc/symbol` by the scripts (and unlinked on exit)
  themselves - `d.vect` builds its `icon=` value list by scanning that one directory,
  so a symbol shipped anywhere else is refused at parse time;
- 1342 `icon_area=0`/`icon_line=0` removed - those are legend symbol
  names here and `0` aborts the call; use `-s` to keep a layer out of the legend;
- 36 hypsometric bands rewritten as pinned point rules;
- 8 comment(s) about label haloes corrected - this `d.vect` does draw one
  with `label_bgcolor=`/`label_bcolor=`, and `d.text -b` is bold, not a background;
- the claim that GRASS takes no hex colour corrected in the headers (hex is accepted).

Hypsometric tables ship as **point rules pinned at both ends of each band**. A `r.colors` rule
line is one value and one colour (`lib/raster/color_rules.c`: `sscanf(buf, "%s %[^\n]")`, then
the colour parser gets the *rest of the line*), so there is no range form here: `0 m 1499 c` is a
syntax error, `0 1499 234:220:193` is refused only because 1499 is not a colour component, and
`0 100 255:0:0` is **accepted and wrong** - it paints the value 0 with `100:255:0`. Bands also
interpolate between unpinned rules (measured: 21 greys across a ramp pinned to black and white,
2 with both ends pinned), so each band is written twice. The ingest converts the report's band
tables to that form and says so in each file's header; `cartography/colour-tables` has the rest.

