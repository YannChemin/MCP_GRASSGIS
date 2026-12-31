# Compiled map styles (palettes) and how to apply them in GRASS

One entry per surveyed standard that could be turned into machine-readable rules.
`coverage` is how much of the 149-class topographic vocabulary (`classes.md`) the standard
names; `inks<3:1` counts inks whose WCAG contrast to paper is under 3:1 (quiet background
cartography, not a defect - but do not reuse those inks for linework that must read).
Colour model provenance is carried verbatim: a CMYK separation converted to sRGB without an
ICC profile is a translation, and says so.

| palette | standard | coverage | inks | inks<3:1 | hypsometry from | ink model |
|---|---|---|---|---|---|---|
| **at_km50** | AT-BEV-0001 | 41.6% | 23 | 15 | - m | CMYK percent (from the file) -> sRGB (converted, unprofiled) |
| **atkis_sk25** | EU-DE-0002 | 66.4% | 24 | 18 | - m | CMYK percent (normative) -> sRGB (converted) |
| **be_top25** | BE-NGI-0002 | 45.6% | 27 | 19 | - m | CMYK percent (published raster) -> sRGB (converted, unprofil |
| **be_top50** | BE-NGI-0002 | 45.6% | 28 | 21 | - m | CMYK percent (published raster) -> sRGB (converted, unprofil |
| **ca_nts50** | CA-NRCAN-0001 | 97.3% | 13 | 9 | - m | CMYK percent (normative) -> sRGB (converted, unprofiled) |
| **ch_basemap** | EU-CH-0004 | 32.2% | 32 | 19 | - m | RGB (published) |
| **cz_ztm25** | CZ-CUZK-0003 | 57.7% | 25 | 14 | - m | published RGB, with the published CMYK beside it |
| **es_mtn25** | EU-ES-0006 | 46.3% | 21 | 17 | - m | CMYK percent (published) -> sRGB (converted, unprofiled) |
| **eu_clc** | EU-CLC-COLOURS | 18.8% | 27 | 20 | - m | sRGB decimal triplets |
| **fi_m100** | FI-MAV-0001 | 38.3% | 29 | 18 | - m | CMYK percent (from the file) -> sRGB (converted, unprofiled) |
| **fr_ign25** | FR-IGN-0001 | 97.3% | 13 | 6 | - m | six separations, each with one full-strength value and one s |
| **id_sni25** | ID-BIG-0001 | 46.3% | 14 | 12 | - m | CMYK percent and RGB, both normative |
| **ie_disc50** | IE-TE-0002 | 36.9% | 23 | 19 | 0 m | CMYK percent (published raster) -> sRGB (converted, unprofil |
| **ign_attenue** | FR-IGN-0004 | 81.9% | 51 | 48 | 1500 m | hex sRGB, as published |
| **ign_classique** | FR-IGN-0004 | 81.9% | 50 | 28 | 1500 m | hex sRGB, as published |
| **ign_gris** | FR-IGN-0004 | 81.9% | 44 | 29 | 1000 m | hex sRGB, as published |
| **ign_planign** | FR-IGN-0004 | 81.9% | 53 | 36 | 1500 m | hex sRGB, as published |
| **ign_transparent** | FR-IGN-0004 | 81.9% | 50 | 34 | 1500 m | hex sRGB, as published |
| **jp_dtk25** | JP-GSI-0001 | 45.0% | 17 | 11 | - m | RGB, 0 to 255 (normative) |
| **nato_mgcp50** | NATO-DGIWG-0001 | 69.1% | 14 | 10 | - m | CMYK percent (published) -> sRGB (converted, unprofiled) |
| **no_n50** | EU-NO-0001 | 49.0% | 31 | 15 | - m | RGB (published) |
| **nz_topo50** | NZ-LINZ-0002 | 47.7% | 15 | 10 | - m | RGB as shipped, with the CMYK of the project palette where g |
| **osm_hot** | UN-HOT-0001 | 46.3% | 41 | 31 | - m | sRGB (published) |
| **ph_pms50k** | PH-JICA-0001 | 50.3% | 13 | 12 | - m | named plates with screens; green and black, cyan, white have |
| **pl_mt25** | PL-GUGIK-0002 | 56.4% | 32 | 19 | - m | CMYK percent (normative) -> sRGB (converted, unprofiled) |
| **ppr_hazard** | FR-ENV-0001 | 18.8% | 9 | 5 | - m | sRGB, thematic overlay over a neutralised base |
| **pt_et10k** | PT-DGT-0001 | 47.7% | 7 | 3 | - m | RGB (published) |
| **sg_onemap** | SG-SLA-0003 | 13.4% | 11 | 8 | - m | RGB (measured) |
| **uk_osmm** | EU-UK-0002 | 30.2% | 33 | 22 | - m | RGB hexadecimal (published) |
| **un_ocha** | UN-OCHA-0001 | 8.1% | 8 | 5 | - m | CMYK percent (published) -> sRGB (converted, unprofiled) |
| **un_unhcr** | UN-UNHCR-0001 | 7.4% | 9 | 6 | - m | CMYK, RGB and hexadecimal (published) |
| **us_usgs_tm** | US-USGS-0008 | 97.3% | 13 | 7 | - m | five numbered separations plus screens; ink values reconstru |
| **vn_qcvn88** | VN-BTNMT-0003 | 20.1% | 16 | 11 | - m | CMYK percent (normative) -> sRGB (converted) |
| **za_sd20_provincial** | ZA-NGI-0003 | 14.8% | 15 | 9 | - m | screen RGB (normative), 0-255 and percent in lamps |
| **za_sd6_1000k** | ZA-NGI-0002 | 36.9% | 13 | 8 | 0 m | RGB, CMYK and CIELAB, all three as published; RGB is drawn |
| **za_sd6_250k** | ZA-NGI-0004 | 41.6% | 14 | 9 | 0 m | RGB, CMYK and CIELAB, all three as published; RGB is drawn |
| **za_sd6_500k** | ZA-NGI-0005 | 38.9% | 14 | 9 | 0 m | RGB, CMYK and CIELAB, all three as published; RGB is drawn |
| **za_sd6_50k** | ZA-NGI-0002 | 59.1% | 17 | 10 | - m | RGB, CMYK and CIELAB, all three as published; RGB is drawn |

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

## at_km50 - Austria: cartographic model 1:50 000, symbol key of 2021

- **standard**: `AT-BEV-0001` - **origin**: measured: CMYK, widths and dashes read from the vector comparison sheet
- **ink model**: CMYK percent (from the file) -> sRGB (converted, unprofiled)
- **classes**: 62 of 149 named by the standard (41.6%), 86 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.05:1, max 21.00:1, 15 inks below 3:1
- **provenance**: BEV, comparison of the symbol keys of the ÖK50 raster (to 2020) and vector (from 2021), pages 2 and 3. The document prints no figure; each value is that of the path in the row, at the size of the sheet. Tints of the land use table and the lettering are pictures in the file and were sampled.

**Assets**:

- `corpus/cartography/assets/colors/at_km50.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/at_km50_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_at_km50.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_at_km50.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Austria: cartographic model 1:50 000, symbol key of 2021
standard AT-BEV-0001 (measured: CMYK, widths and dashes read from the vector comparison sheet)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/at_km50.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## atkis_sk25 - ATKIS-SK25 Signaturkatalog, ColorTable-SYCAT025

- **standard**: `EU-DE-0002` - **origin**: measured
- **ink model**: CMYK percent (normative) -> sRGB (converted)
- **classes**: 99 of 149 named by the standard (66.4%), 48 given a group or neutral ink instead, 2 not drawn
- **contrast**: min 1.01:1, max 21.00:1, 18 inks below 3:1
- **source**: https://sg.geodatenzentrum.de/web_public/adv/sk/v2.1.3/atkis/docAtkisSK25/html/ColorTable-SYCAT025.html (accessed 2026-12-20)
- **provenance**: Parsed from the colour table published by the AdV via BKG (https://sg.geodatenzentrum.de/web_public/adv/sk/v2.1.3/atkis/docAtkisSK25/html/ColorTable-SYCAT025.html). The standard defines each ink by a CMYK quadruplet only, addressed by a semantic German name; the hex values below are a synthetic conversion without ICC profile or paper gain, recorded so the screen plate is honest about being a translation of a print st

**Assets**:

- `corpus/cartography/assets/colors/atkis_sk25.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/atkis_sk25_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_atkis_sk25.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_atkis_sk25.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
ATKIS-SK25 Signaturkatalog, ColorTable-SYCAT025
standard EU-DE-0002 (measured)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/eu_de_atkis.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## be_top25 - Belgium: topographic map 1:25 000

- **standard**: `BE-NGI-0002` - **origin**: published legend: CMYK of its plates and sizes measured at 600 dpi
- **ink model**: CMYK percent (published raster) -> sRGB (converted, unprofiled)
- **classes**: 68 of 149 named by the standard (45.6%), 80 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.03:1, max 21.00:1, 19 inks below 3:1
- **provenance**: National Geographic Institute, legend sheet. The PDF holds the four printing plates as one CMYK raster, so inks are exact and widths are good to 0.04 mm. Double carriageways are one fill here. The institute asks that reuse of its legend be agreed beforehand.

**Assets**:

- `corpus/cartography/assets/colors/be_top25.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/be_top25_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_be_top25.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_be_top25.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Belgium: topographic map 1:25 000
standard BE-NGI-0002 (published legend: CMYK of its plates and sizes measured at 600 dpi)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/be_top25.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## be_top50 - Belgium: topographic map 1:50 000

- **standard**: `BE-NGI-0002` - **origin**: published legend: CMYK of its plates and sizes measured at 600 dpi
- **ink model**: CMYK percent (published raster) -> sRGB (converted, unprofiled)
- **classes**: 68 of 149 named by the standard (45.6%), 80 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.06:1, max 21.00:1, 21 inks below 3:1
- **provenance**: National Geographic Institute, legend sheet. The PDF holds the four printing plates as one CMYK raster, so inks are exact and widths are good to 0.04 mm. Double carriageways are one fill here. The institute asks that reuse of its legend be agreed beforehand.

**Assets**:

- `corpus/cartography/assets/colors/be_top50.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/be_top50_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_be_top50.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_be_top50.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Belgium: topographic map 1:50 000
standard BE-NGI-0002 (published legend: CMYK of its plates and sizes measured at 600 dpi)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/be_top50.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## ca_nts50 - National Topographic System, polychrome 1:50 000

- **standard**: `CA-NRCAN-0001` - **origin**: converted: CMYK recipes as published, hex by synthetic conversion (no ICC)
- **ink model**: CMYK percent (normative) -> sRGB (converted, unprofiled)
- **classes**: 145 of 149 named by the standard (97.3%), 4 given a group or neutral ink instead, 0 not drawn
- **contrast**: min 1.09:1, max 21.00:1, 9 inks below 3:1
- **source**: https://ftp.maps.canada.ca/pub/nrcan_rncan/raster/toporama/doc/maps.nrcan.gc.ca_cartospecs.pdf (accessed 2026-12-20)
- **provenance**: Colour recipes and symbol number blocks from the NTS Polychrome Map Standards and Specifications at 1:50 000, version 2.0, as retrieved from the official mirror (see research/D-north-america.md [CA-NRCAN-0001], [CA-NRCAN-0007]). Nine printing colours; boundaries are drawn in three screens of black; hydrography and the UTM grid share one blue.

**Assets**:

- `corpus/cartography/assets/colors/ca_nts50.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ca_nts50_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ca_nts50.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_ca_nts50.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
National Topographic System, polychrome 1:50 000
standard CA-NRCAN-0001 (converted: CMYK recipes as published, hex by synthetic conversion (no ICC))
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/ca_nts50.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## ch_basemap - Switzerland: light base map vector style (screen)

- **standard**: `EU-CH-0004` - **origin**: published style: colours as written, widths near zoom 15 to 16
- **ink model**: RGB (published)
- **classes**: 48 of 149 named by the standard (32.2%), 100 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.09:1, max 21.00:1, 19 inks below 3:1
- **provenance**: Federal Office of Topography swisstopo, style of the vector tiles ch.swisstopo.basemap.vt. Colours with an opacity are flattened on white. Widths are the style's pixels at 1/96 inch. The printed national maps have another design, whose colours are not published.

**Assets**:

- `corpus/cartography/assets/colors/ch_basemap.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ch_basemap_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ch_basemap.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_ch_basemap.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Switzerland: light base map vector style (screen)
standard EU-CH-0004 (published style: colours as written, widths near zoom 15 to 16)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/ch_basemap.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## cz_ztm25 - Czechia: basic topographic map ZTM 25, symbol key 2026

- **standard**: `CZ-CUZK-0003` - **origin**: published: CMYK and RGB of each colour, sizes in mm per sign
- **ink model**: published RGB, with the published CMYK beside it
- **classes**: 86 of 149 named by the standard (57.7%), 62 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.07:1, max 20.87:1, 14 inks below 3:1
- **provenance**: Symbol key of the basic topographic maps of the Czech Republic, state of 1 January 2026: colour table (pp. 54-55, CMYK and RGB both printed; the RGB is used) and the ZTM25 column of the sign tables. Where the sign table shows a colour without naming it, the uses listed in the colour table settle it.

**Assets**:

- `corpus/cartography/assets/colors/cz_ztm25.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/cz_ztm25_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_cz_ztm25.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_cz_ztm25.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Czechia: basic topographic map ZTM 25, symbol key 2026
standard CZ-CUZK-0003 (published: CMYK and RGB of each colour, sizes in mm per sign)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/cz_ztm25.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## es_mtn25 - Spain: Mapa Topográfico Nacional, 1:25 000

- **standard**: `EU-ES-0006` - **origin**: published: CMYK and mm, read from the vector drawing of each sign
- **ink model**: CMYK percent (published) -> sRGB (converted, unprofiled)
- **classes**: 69 of 149 named by the standard (46.3%), 79 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.03:1, max 21.00:1, 17 inks below 3:1
- **provenance**: Instituto Geográfico Nacional, sign catalogue of the MTN25. Inks and widths are the vector paths of the catalogue itself. The motorway axis (0.1 mm, red) is not drawn. Letter sizes are those of the printed specimens.

**Assets**:

- `corpus/cartography/assets/colors/es_mtn25.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/es_mtn25_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_es_mtn25.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_es_mtn25.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Spain: Mapa Topográfico Nacional, 1:25 000
standard EU-ES-0006 (published: CMYK and mm, read from the vector drawing of each sign)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/es_mtn25.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## eu_clc - Corine Land Cover, official colour legend

- **standard**: `EU-CLC-COLOURS` - **origin**: measured (as shipped by an engine)
- **ink model**: sRGB decimal triplets
- **classes**: 28 of 149 named by the standard (18.8%), 119 given a group or neutral ink instead, 2 not drawn
- **contrast**: min 1.04:1, max 21.00:1, 20 inks below 3:1
- **provenance**: Read from the colour rules file installed by GRASS GIS (/usr/local/grass86/etc/colors/corine), which is a verbatim implementation of the EEA CLC legend: `r.color -c corine` applies it. Chosen over a transcription of the EEA document because the report is about how a standard reaches the plate, and this is the transmission observed in situ. The palette is bound to the 3-digit CLC code, never to the class name, which i

**Assets**:

- `corpus/cartography/assets/colors/eu_clc.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/eu_clc_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_eu_clc.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_eu_clc.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Corine Land Cover, official colour legend
standard EU-CLC-COLOURS (measured (as shipped by an engine))
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/eu_clc.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## fi_m100 - Finland: topographic map 1:100 000 (legend sheet of the raster)

- **standard**: `FI-MAV-0001` - **origin**: measured: CMYK, widths and dashes read from the vector legend sheet
- **ink model**: CMYK percent (from the file) -> sRGB (converted, unprofiled)
- **classes**: 57 of 149 named by the standard (38.3%), 91 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.02:1, max 21.00:1, 18 inks below 3:1
- **provenance**: Legend sheet of the 1:100 000 topographic map raster, 8 May 2012. The document prints no figure for colour or width; each value is that of the path drawn in the row, at the size of the sheet. The state boundary also has a hatched band, left out here.

**Assets**:

- `corpus/cartography/assets/colors/fi_m100.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/fi_m100_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_fi_m100.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_fi_m100.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Finland: topographic map 1:100 000 (legend sheet of the raster)
standard FI-MAV-0001 (measured: CMYK, widths and dashes read from the vector legend sheet)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/fi_m100.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## fr_ign25 - Carte IGN 1:25 000 Type 2010 — séparation en six encres

- **standard**: `FR-IGN-0001` - **origin**: reconstructed: six ink families of the printed sheet, anchored on the inks measured in FR-IGN-0004
- **ink model**: six separations, each with one full-strength value and one screen tint
- **classes**: 145 of 149 named by the standard (97.3%), 4 given a group or neutral ink instead, 0 not drawn
- **contrast**: min 1.01:1, max 18.24:1, 6 inks below 3:1
- **provenance**: The 1:25 000 specification of IGN (edition 2010) assigns each sign to one of six printing inks and prescribes screen percentages rather than colours. The families below are taken from that document; the hex values are the measured inks of the agency's own current digital style, one per family, so the plate differs from the digital product only in the number of inks allowed. Converting a family to a hue is an interpre

**Assets**:

- `corpus/cartography/assets/colors/fr_ign25.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/fr_ign25_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_fr_ign25.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_fr_ign25.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Carte IGN 1:25 000 Type 2010 — séparation en six encres
standard FR-IGN-0001 (reconstructed: six ink families of the printed sheet, anchored on the inks measured in FR-IGN-0004)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/fr_ign25.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## id_sni25 - Indonesia: rupa bumi map, 1:25 000 (SNI 6502.2:2010)

- **standard**: `ID-BIG-0001` - **origin**: published: CMYK and RGB per sign; no line width
- **ink model**: CMYK percent and RGB, both normative
- **classes**: 69 of 149 named by the standard (46.3%), 79 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.05:1, max 21.00:1, 12 inks below 3:1
- **provenance**: Annex A of SNI 6502.2:2010 gives name, drawing, CMYK and RGB for every sign, as extracted to data/styles/e3/id/id-big-sni6502-lampiranA-cmyk-rgb.csv. Its RGB is the arithmetic conversion of its CMYK, so the hex is both. The drawings carry no dimensions: line widths are those of the report's scheme. Letter heights are those of annex B.

**Assets**:

- `corpus/cartography/assets/colors/id_sni25.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/id_sni25_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_id_sni25.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_id_sni25.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Indonesia: rupa bumi map, 1:25 000 (SNI 6502.2:2010)
standard ID-BIG-0001 (published: CMYK and RGB per sign; no line width)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/id_sni25.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## ie_disc50 - Ireland: Discovery Series 1:50 000

- **standard**: `IE-TE-0002` - **origin**: published legend: CMYK of its plates and sizes measured at 300 dpi
- **ink model**: CMYK percent (published raster) -> sRGB (converted, unprofiled)
- **classes**: 55 of 149 named by the standard (36.9%), 93 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.04:1, max 20.70:1, 19 inks below 3:1
- **hypsometry**: 11 bands, lowest at 0 m
- **provenance**: Ordnance Survey Ireland (Tailte Éireann), legend of the Discovery Series. The PDF holds the printing plates as one CMYK raster, so inks are exact and widths are good to 0.08 mm. Woods are screens; their mean colour is used.

**Assets**:

- `corpus/cartography/assets/colors/ie_disc50.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ie_disc50_hypsometry.rules` - hypsometric rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ie_disc50_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ie_disc50.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_ie_disc50.legend written with 160 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
```

## ign_attenue - Plan IGN (BD TOPO), style «attenue»

- **standard**: `FR-IGN-0004` - **origin**: measured
- **ink model**: hex sRGB, as published
- **classes**: 122 of 149 named by the standard (81.9%), 25 given a group or neutral ink instead, 2 not drawn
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
ingest note: render_ign_attenue.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
```

## ign_classique - Plan IGN (BD TOPO), style «classique»

- **standard**: `FR-IGN-0004` - **origin**: measured
- **ink model**: hex sRGB, as published
- **classes**: 122 of 149 named by the standard (81.9%), 25 given a group or neutral ink instead, 2 not drawn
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
ingest note: render_ign_classique.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
```

## ign_gris - Plan IGN (BD TOPO), style «gris»

- **standard**: `FR-IGN-0004` - **origin**: measured
- **ink model**: hex sRGB, as published
- **classes**: 122 of 149 named by the standard (81.9%), 25 given a group or neutral ink instead, 2 not drawn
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
ingest note: render_ign_gris.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
```

## ign_planign - Plan IGN (BD TOPO), style «standard»

- **standard**: `FR-IGN-0004` - **origin**: measured
- **ink model**: hex sRGB, as published
- **classes**: 122 of 149 named by the standard (81.9%), 25 given a group or neutral ink instead, 2 not drawn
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
ingest note: render_ign_planign.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
```

## ign_transparent - Plan IGN (BD TOPO), style «transparent»

- **standard**: `FR-IGN-0004` - **origin**: measured
- **ink model**: hex sRGB, as published
- **classes**: 122 of 149 named by the standard (81.9%), 25 given a group or neutral ink instead, 2 not drawn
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
ingest note: render_ign_transparent.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
```

## jp_dtk25 - Japan: electronic topographic map, 1:25 000 (display standard)

- **standard**: `JP-GSI-0001` - **origin**: published: RGB and width in mm per sign
- **ink model**: RGB, 0 to 255 (normative)
- **classes**: 67 of 149 named by the standard (45.0%), 81 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.01:1, max 21.00:1, 11 inks below 3:1
- **provenance**: Display standard of the electronic topographic map 25000, 2012, as amended on 30 March 2026. The width of a road is that of its width class and its colour that of its administrative class; one of each is combined here for every road class of the scheme. The boundary signs are read on the drawings: a stroke of 2.0 or 3.0 mm, then dots.

**Assets**:

- `corpus/cartography/assets/colors/jp_dtk25.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/jp_dtk25_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_jp_dtk25.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_jp_dtk25.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Japan: electronic topographic map, 1:25 000 (display standard)
standard JP-GSI-0001 (published: RGB and width in mm per sign)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/jp_dtk25.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## nato_mgcp50 - MGCP topographic map 1:50 000 (DGIWG 109)

- **standard**: `NATO-DGIWG-0001` - **origin**: published portrayal rules: CMYK and millimetres
- **ink model**: CMYK percent (published) -> sRGB (converted, unprofiled)
- **classes**: 103 of 149 named by the standard (69.1%), 0 given a group or neutral ink instead, 46 not drawn
- **contrast**: min 1.06:1, max 21.00:1, 10 inks below 3:1
- **provenance**: Defence Geospatial Information Working Group, MGCP Portrayal Standard 2.0.1, 29 May 2015, for hardcopy at 1:50 000 and 1:100 000. Fill patterns and point signs are the forms of this scheme in the inks of the rule.

**Assets**:

- `corpus/cartography/assets/colors/nato_mgcp50.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/nato_mgcp50_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_nato_mgcp50.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_nato_mgcp50.legend written with 117 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
MGCP topographic map 1:50 000 (DGIWG 109)
standard NATO-DGIWG-0001 (published portrayal rules: CMYK and millimetres)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/nato_mgcp50.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## no_n50 - Norway: N50 map data, screen cartography at 1:42 000 to 1:12 000

- **standard**: `EU-NO-0001` - **origin**: published: RGB and mm per object type
- **ink model**: RGB (published)
- **classes**: 73 of 149 named by the standard (49.0%), 75 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.01:1, max 21.00:1, 15 inks below 3:1
- **provenance**: Kartverket, Spesifikasjon for skjermkartografi, version 2.0 of 1 January 2023: the rules of the data set N50 for the scale band that holds 1:25 000. Each rule states RGB, hexadecimal, width in pixels, points and millimetres, and the dash in points.

**Assets**:

- `corpus/cartography/assets/colors/no_n50.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/no_n50_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_no_n50.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_no_n50.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Norway: N50 map data, screen cartography at 1:42 000 to 1:12 000
standard EU-NO-0001 (published: RGB and mm per object type)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/no_n50.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## nz_topo50 - New Zealand: Topo50, the published QGIS map style

- **standard**: `NZ-LINZ-0002` - **origin**: published as code: QML and QGIS project, RGB with CMYK beside it
- **ink model**: RGB as shipped, with the CMYK of the project palette where given
- **classes**: 71 of 149 named by the standard (47.7%), 77 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.08:1, max 21.00:1, 10 inks below 3:1
- **provenance**: Map-side layers (*_map.qml and the inline styles of nztopo50.qgs) of the public linz/topographic-qgis repository, reference scale 1:50 000. The style reaches its tints by transparency (alpha 51 and 64 of 255); they are printed here as the equivalent opaque tint on white. The project has no administrative boundary layer, hence no boundary sign.

**Assets**:

- `corpus/cartography/assets/colors/nz_topo50.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/nz_topo50_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_nz_topo50.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_nz_topo50.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
New Zealand: Topo50, the published QGIS map style
standard NZ-LINZ-0002 (published as code: QML and QGIS project, RGB with CMYK beside it)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/nz_topo50.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## osm_hot - Humanitarian OpenStreetMap Team: HDM style

- **standard**: `UN-HOT-0001` - **origin**: style sheets published under CC0 1.0
- **ink model**: sRGB (published)
- **classes**: 69 of 149 named by the standard (46.3%), 0 given a group or neutral ink instead, 80 not drawn
- **contrast**: min 1.07:1, max 14.70:1, 31 inks below 3:1
- **provenance**: Humanitarian Data Model style (HDM-CartoCSS) for the Humanitarian OpenStreetMap Team. Widths are those of zoom 15 at 1/96 inch, or of the first zoom that shows the sign. Shades that the style computes are computed here.

**Assets**:

- `corpus/cartography/assets/colors/osm_hot.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/osm_hot_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_osm_hot.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_osm_hot.legend written with 83 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Humanitarian OpenStreetMap Team: HDM style
standard UN-HOT-0001 (style sheets published under CC0 1.0)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/osm_hot.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## ph_pms50k - Philippines: topographic map 1:50 000, symbol catalogue PMS50K

- **standard**: `PH-JICA-0001` - **origin**: published: ink names with screen percentages and sizes in mm
- **ink model**: named plates with screens; green and black, cyan, white have numbers
- **classes**: 75 of 149 named by the standard (50.3%), 73 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.11:1, max 21.00:1, 12 inks below 3:1
- **provenance**: JICA and NAMRIA, Specifications for Topographic Mapping at Scale of 1:50,000, Volume III, March 2008 (catalogue PMS50K). Green is the spot colour of Manual IV-9, C 55 M 0 Y 85 K 0 (PH-JICA-0002). Neither document gives a value for brown: the contour colour of the agency's web service, #A8946C, is a stand-in, and its screens follow from it.

**Assets**:

- `corpus/cartography/assets/colors/ph_pms50k.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ph_pms50k_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ph_pms50k.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_ph_pms50k.legend written with 165 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Philippines: topographic map 1:50 000, symbol catalogue PMS50K
standard PH-JICA-0001 (published: ink names with screen percentages and sizes in mm)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/ph_pms50k.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## pl_mt25 - Poland: digital topographic map, 1:25 000 (annex 5)

- **standard**: `PL-GUGIK-0002` - **origin**: published: CMYK per sign element and sizes in mm; hex by synthetic conversion
- **ink model**: CMYK percent (normative) -> sRGB (converted, unprofiled)
- **classes**: 84 of 149 named by the standard (56.4%), 64 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.03:1, max 21.00:1, 19 inks below 3:1
- **provenance**: Regulation of 27 July 2021 (Dz.U. 2021 poz. 1412), annex 5, chapter 2, Dziennik Ustaw pp. 118-160. Colours are the CMYK of each row, widths are read on the dimensioned drawings. Dual carriageways are drawn in the document as two fills with a 0.2 mm gap; they are one fill here. Letter heights are in Didot points, with a floor of 5 pt body size here.

**Assets**:

- `corpus/cartography/assets/colors/pl_mt25.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/pl_mt25_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_pl_mt25.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_pl_mt25.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Poland: digital topographic map, 1:25 000 (annex 5)
standard PL-GUGIK-0002 (published: CMYK per sign element and sizes in mm; hex by synthetic conversion)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/pl_mt25.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## ppr_hazard - Plans de prévention des risques et aléas nationaux

- **standard**: `FR-ENV-0001` - **origin**: de-facto: the code prescribes the document, not the ink; orange/yellow for clay hazard are published values
- **ink model**: sRGB, thematic overlay over a neutralised base
- **classes**: 28 of 149 named by the standard (18.8%), 121 given a group or neutral ink instead, 0 not drawn
- **contrast**: min 1.26:1, max 15.53:1, 5 inks below 3:1
- **provenance**: Zone definitions from articles R. 562-1 to R. 562-11-9 of the Code de l'environnement (FR-ENV-0001) and from the national clay shrink-swell hazard map specification at 1:125 000 (FR-ENV-0002). No colour value is prescribed by the PPR text; the palette records the convention observed in published plans and marks it as unattributable, which is itself the finding.

**Assets**:

- `corpus/cartography/assets/colors/ppr_hazard.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/ppr_hazard_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_ppr_hazard.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_ppr_hazard.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Plans de prévention des risques et aléas nationaux
standard FR-ENV-0001 (de-facto: the code prescribes the document, not the ink; orange/yellow for clay hazard are published values)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/ppr_hazard.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## pt_et10k - Portugal: topographic cartography 1:10 000, output model

- **standard**: `PT-DGT-0001` - **origin**: published: RGB table and colour number per object; pen numbers, not mm
- **ink model**: RGB (published)
- **classes**: 71 of 149 named by the standard (47.7%), 77 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.30:1, max 21.00:1, 3 inks below 3:1
- **provenance**: Direção-Geral do Território, technical specifications of the 1:10 000 cartography, table I (colours) and annex (objects), output model MNC. Where the annex gives two colours, e.g. 3/31, the first is used. Line widths are pen numbers 0 to 2; 0.10, 0.20 and 0.30 mm are chosen here.

**Assets**:

- `corpus/cartography/assets/colors/pt_et10k.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/pt_et10k_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_pt_et10k.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_pt_et10k.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Portugal: topographic cartography 1:10 000, output model
standard PT-DGT-0001 (published: RGB table and colour number per object; pen numbers, not mm)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/pt_et10k.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## sg_onemap - Singapore: OneMap default style (measured on the screen)

- **standard**: `SG-SLA-0003` - **origin**: measured: no colour specification is published
- **ink model**: RGB (measured)
- **classes**: 20 of 149 named by the standard (13.4%), 127 given a group or neutral ink instead, 2 not drawn
- **contrast**: min 1.06:1, max 19.82:1, 8 inks below 3:1
- **provenance**: Singapore Land Authority, OneMap, default raster tiles. The published style file names the tiles and no colour, so the values are the most frequent pixel colours of a sample of tiles. A record of what the map looks like, not of a rule.

**Assets**:

- `corpus/cartography/assets/colors/sg_onemap.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/sg_onemap_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_sg_onemap.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_sg_onemap.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Singapore: OneMap default style (measured on the screen)
standard SG-SLA-0003 (measured: no colour specification is published)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/sg_onemap.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## uk_osmm - Great Britain: OS MasterMap Topography Layer, outdoor style

- **standard**: `EU-UK-0002` - **origin**: published: hexadecimal colours and widths per feature description
- **ink model**: RGB hexadecimal (published)
- **classes**: 45 of 149 named by the standard (30.2%), 103 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.07:1, max 21.00:1, 22 inks below 3:1
- **provenance**: Ordnance Survey stylesheets, schema version 9, outdoor style v2, under the Open Government Licence. Made for 1:4 000 and larger. Widths are metres on the ground, converted for a sheet at 1:2 500. The data set holds a road as an area without a class, so no class of road is named.

**Assets**:

- `corpus/cartography/assets/colors/uk_osmm.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/uk_osmm_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_uk_osmm.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_uk_osmm.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
Great Britain: OS MasterMap Topography Layer, outdoor style
standard EU-UK-0002 (published: hexadecimal colours and widths per feature description)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/uk_osmm.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## un_ocha - OCHA: graphics stylebook, A3 map

- **standard**: `UN-OCHA-0001` - **origin**: published table of layers
- **ink model**: CMYK percent (published) -> sRGB (converted, unprofiled)
- **classes**: 12 of 149 named by the standard (8.1%), 0 given a group or neutral ink instead, 137 not drawn
- **contrast**: min 1.13:1, max 15.13:1, 5 inks below 3:1
- **provenance**: OCHA Graphics Stylebook, chapter on maps, January 2018: table of layers of the A3 example. The ground is white because the sheet shows the featured country; other countries are K 10. Signs of towns are left out: the specimen has no such points.

**Assets**:

- `corpus/cartography/assets/colors/un_ocha.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/un_ocha_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_un_ocha.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_un_ocha.legend written with 16 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
OCHA: graphics stylebook, A3 map
standard UN-OCHA-0001 (published table of layers)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/un_ocha.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## un_unhcr - UNHCR: mapping guidelines, A4 map

- **standard**: `UN-UNHCR-0001` - **origin**: published table of layers
- **ink model**: CMYK, RGB and hexadecimal (published)
- **classes**: 11 of 149 named by the standard (7.4%), 0 given a group or neutral ink instead, 138 not drawn
- **contrast**: min 1.18:1, max 17.40:1, 6 inks below 3:1
- **provenance**: UNHCR Mapping Guidelines, 2024: table of layers, values of an A4 map. The ground is white because the sheet shows the featured country; other countries are #EAE6E4. Signs of towns are left out: the specimen has no such points.

**Assets**:

- `corpus/cartography/assets/colors/un_unhcr.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/un_unhcr_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_un_unhcr.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_un_unhcr.legend written with 15 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
UNHCR: mapping guidelines, A4 map
standard UN-UNHCR-0001 (published table of layers)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/un_unhcr.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## us_usgs_tm - USGS topographic quadrangle, model of five separations

- **standard**: `US-USGS-0008` - **origin**: reconstructed: plate assignment measured from Table 5-1, ink values ours
- **ink model**: five numbered separations plus screens; ink values reconstructed
- **classes**: 145 of 149 named by the standard (97.3%), 4 given a group or neutral ink instead, 0 not drawn
- **contrast**: min 1.12:1, max 17.04:1, 7 inks below 3:1
- **provenance**: Feature-to-separation assignment from Table 5-1 "Color Composites and Feature Separations" of USGS Standards for Topographic Maps, Part 5, and from the six-colour statement of US-USGS-0025 (black, blue, green, red, brown, purple: green for woodland, brown for contours). The USGS publishes no numeric colour in that document, so the inks below are reconstructions of the traditional quadrangle hues and are marked as suc

**Assets**:

- `corpus/cartography/assets/colors/us_usgs_tm.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/us_usgs_tm_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_us_usgs_tm.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_us_usgs_tm.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
USGS topographic quadrangle, model of five separations
standard US-USGS-0008 (reconstructed: plate assignment measured from Table 5-1, ink values ours)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/us_usgs_tm.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## vn_qcvn88 - QCVN 88:2025/BNNMT — presentation colours, annex D

- **standard**: `VN-BTNMT-0003` - **origin**: measured
- **ink model**: CMYK percent (normative) -> sRGB (converted)
- **classes**: 30 of 149 named by the standard (20.1%), 119 given a group or neutral ink instead, 0 not drawn
- **contrast**: min 1.07:1, max 21.00:1, 11 inks below 3:1
- **source**: https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/9/59-bnnmt-kem.pdf (accessed 2026-12-20)
- **provenance**: Parsed from the colour-roles table of QCVN 88:2025/BNNMT annex D (national fundamental geographic database, presentation annex), 1:25 000 column, as extracted to data/styles/e3/vn/vn-qcvn-colour-roles-by-scale.csv. The regulation is mandatory (QCVN) and gives CMYK only; the hex values are a synthetic conversion without ICC profile or paper gain. The regulation fixes no line weight and no point size: widths below are 

**Assets**:

- `corpus/cartography/assets/colors/vn_qcvn88.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/vn_qcvn88_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_vn_qcvn88.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_vn_qcvn88.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
QCVN 88:2025/BNNMT — presentation colours, annex D
standard VN-BTNMT-0003 (measured)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/vn_qcvn88.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## za_sd20_provincial - South Africa -- provincial map series colour palette (SD.20)

- **standard**: `ZA-NGI-0003` - **origin**: published: RGB (0-255) and screen percentages as printed, hex from RGB
- **ink model**: screen RGB (normative), 0-255 and percent in lamps
- **classes**: 22 of 149 named by the standard (14.8%), 125 given a group or neutral ink instead, 2 not drawn
- **contrast**: min 1.13:1, max 21.00:1, 9 inks below 3:1
- **provenance**: QLAS.SD.20_PROV_v3 (2023-03-24), provincial map series specification, colour pallet section, as extracted to data/styles/e4/za-ngi-qlas-sd20-provincial-pallet.csv. 34 entries, including entry 1 as paper white. No CMYK is published; none is invented.

**Assets**:

- `corpus/cartography/assets/colors/za_sd20_provincial.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/za_sd20_provincial_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_za_sd20_provincial.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_za_sd20_provincial.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
South Africa -- provincial map series colour palette (SD.20)
standard ZA-NGI-0003 (published: RGB (0-255) and screen percentages as printed, hex from RGB)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/za_sd20_provincial.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## za_sd6_1000k - South Africa -- CD:NGI colours, 1:1 000 000 aeronautical chart series (B.5.3.4)

- **standard**: `ZA-NGI-0002` - **origin**: published: colour numbers and CMYK/RGB/Lab as printed, hex from the RGB
- **ink model**: RGB, CMYK and CIELAB, all three as published; RGB is drawn
- **classes**: 55 of 149 named by the standard (36.9%), 93 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.29:1, max 21.00:1, 8 inks below 3:1
- **hypsometry**: 12 bands, lowest at 0 m
- **provenance**: Appendix B, table B.5.3.4 of QLAS.SD.6_PRINT_v4 (2024-02-28), the mandatory CD:NGI printing specification, as extracted to data/styles/e4/za-ngi-qlas-sd6-colour-code-tables.csv. 32 colours. Signs: inferred from SD.12 (ZA-NGI-0005) by equal colour, not published.

**Assets**:

- `corpus/cartography/assets/colors/za_sd6_1000k.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/za_sd6_1000k_hypsometry.rules` - hypsometric rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/za_sd6_1000k_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_za_sd6_1000k.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_za_sd6_1000k.legend written with 160 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
```

## za_sd6_250k - South Africa -- CD:NGI colours, 1:250 000 topographical map series (B.5.3.2)

- **standard**: `ZA-NGI-0004` - **origin**: published: colour numbers and CMYK/RGB/Lab as printed, hex from the RGB
- **ink model**: RGB, CMYK and CIELAB, all three as published; RGB is drawn
- **classes**: 62 of 149 named by the standard (41.6%), 86 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.24:1, max 21.00:1, 9 inks below 3:1
- **hypsometry**: 14 bands, lowest at 0 m
- **provenance**: Appendix B, table B.5.3.2 of QLAS.SD.6_PRINT_v4 (2024-02-28), the mandatory CD:NGI printing specification, as extracted to data/styles/e4/za-ngi-qlas-sd6-colour-code-tables.csv. 32 colours. Signs, widths and tints: QLAS.SD.11 TOPO 250K v4, style chart (ZA-NGI-0004).

**Assets**:

- `corpus/cartography/assets/colors/za_sd6_250k.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/za_sd6_250k_hypsometry.rules` - hypsometric rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/za_sd6_250k_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_za_sd6_250k.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_za_sd6_250k.legend written with 162 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
```

## za_sd6_500k - South Africa -- CD:NGI colours, 1:500 000 topographic / aeronautical chart series (B.5.3.3)

- **standard**: `ZA-NGI-0005` - **origin**: published: colour numbers and CMYK/RGB/Lab as printed, hex from the RGB
- **ink model**: RGB, CMYK and CIELAB, all three as published; RGB is drawn
- **classes**: 58 of 149 named by the standard (38.9%), 90 given a group or neutral ink instead, 1 not drawn
- **contrast**: min 1.24:1, max 21.00:1, 9 inks below 3:1
- **hypsometry**: 9 bands, lowest at 0 m
- **provenance**: Appendix B, table B.5.3.3 of QLAS.SD.6_PRINT_v4 (2024-02-28), the mandatory CD:NGI printing specification, as extracted to data/styles/e4/za-ngi-qlas-sd6-colour-code-tables.csv. 30 colours. Signs, widths and tints: QLAS.SD.12 TOPO 500K v3, style chart (ZA-NGI-0005).

**Assets**:

- `corpus/cartography/assets/colors/za_sd6_500k.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/za_sd6_500k_hypsometry.rules` - hypsometric rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/za_sd6_500k_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_za_sd6_500k.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_za_sd6_500k.legend written with 162 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
```

## za_sd6_50k - South Africa -- CD:NGI colours, 1:50 000 topographic map series (B.5.3.1)

- **standard**: `ZA-NGI-0002` - **origin**: published: colour numbers and CMYK/RGB/Lab as printed, hex from the RGB
- **ink model**: RGB, CMYK and CIELAB, all three as published; RGB is drawn
- **classes**: 88 of 149 named by the standard (59.1%), 59 given a group or neutral ink instead, 2 not drawn
- **contrast**: min 1.29:1, max 21.00:1, 10 inks below 3:1
- **provenance**: Appendix B, table B.5.3.1 of QLAS.SD.6_PRINT_v4 (2024-02-28), the mandatory CD:NGI printing specification, as extracted to data/styles/e4/za-ngi-qlas-sd6-colour-code-tables.csv. 21 colours. Signs, widths and lettering: QLAS.SD.10 TOPO 50K v4 (ZA-NGI-0001), B 3 and C 2.

**Assets**:

- `corpus/cartography/assets/colors/za_sd6_50k.rules` - r.colors rules (`r.colors` check: ok)
- `corpus/cartography/assets/colors/za_sd6_50k_class.csv` - class table (cat -> ink/width/casing)
- `corpus/cartography/assets/render/render_za_sd6_50k.sh` - d.vect render script

From the generated script's own header:

```
ingest note: render_za_sd6_50k.legend written with 166 legend row(s): draw it with d.legend.vect input=<that file>, which stops with 'No legend file defined' without one. The file holds only 9-field rows - a comment line, a blank line or a short row segfaults d.legend.vect, so never add one
=====================================================================
South Africa -- CD:NGI colours, 1:50 000 topographic map series (B.5.3.1)
standard ZA-NGI-0002 (published: colour numbers and CMYK/RGB/Lab as printed, hex from the RGB)
=====================================================================
GENERATED by scripts/compile_scheme.py on 2026-12-31 from scheme/palettes/za_sd6_50k.yaml

A GRASS GIS 8 template: one d.vect call per class and per pass, in the order
of scheme/draw_order.yaml. Run it inside a GRASS session whose mapset holds
one vector map per class, named <SPEC>_<class with dots as _>, plus the
derived layers of the report's scripts/derive_engraving.py (dashes, hatches, patterns,
repeated signs). The report's scripts/render_engines.sh prepares all of it.

SPEC=spec MS_DPI=300 GRASS_ETCDIR=$(scripts/symbol_overlay.sh) \
```

## Machine-checked against this build

Every `d.*` call in the render scripts was checked option-by-option against the interfaces in
`src/grassgis/data/modules.json` (this machine's GRASS), and every `.rules` file was applied to
a scratch raster with `r.colors` by `scripts/build_cartography.py` at build time:

- 38 `d.labels` calls, 114 `d.vect` calls, 2084 `ms_area` calls, 3634 `ms_line` calls, 2131 `ms_point` calls - all options, signs and colours valid here
- no unknown module, option or flag in any script
- 47 rules file(s) applied without error by `r.colors`

Changed by `scripts/build_cartography.py` in its last run, when copying from the report:

- 5854 legend rows written into one `.legend` file per style, for `d.legend.vect input=`: that module stops with `No legend file defined` without one;
- 6 hypsometric bands rewritten as pinned point rules.

Hypsometric tables ship as **point rules pinned at both ends of each band**. A `r.colors` rule
line is one value and one colour (`lib/raster/color_rules.c`: `sscanf(buf, "%s %[^\n]")`, then
the colour parser gets the *rest of the line*), so there is no range form here: `0 m 1499 c` is a
syntax error, `0 1499 234:220:193` is refused only because 1499 is not a colour component, and
`0 100 255:0:0` is **accepted and wrong** - it paints the value 0 with `100:255:0`. Bands also
interpolate between unpinned rules (measured: 21 greys across a ramp pinned to black and white,
2 with both ends pinned), so each band is written twice. The ingest converts the report's band
tables to that form and says so in each file's header; `cartography/colour-tables` has the rest.

