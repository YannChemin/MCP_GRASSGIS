#!/usr/bin/env python3
"""Ingest the map-styles/standards report into the corpus (cartography section).

Source (default ``$HOME/Documents/LaTex/Report/20261220_PERSO_Map_Styles_Standards_Display``,
override with ``GRASSGIS_MAP_STYLES`` or the first argument): a LaTeX report that
surveys how official bodies prescribe the appearance of maps (IGN PLAN.IGN and
1:25 000, ATKIS-SK25, NTS 1:50 000, USGS Topo, Corine Land Cover, PPR hazard,
CÚZK, NGI, BEV...) and compiles them into one neutral 149-class scheme with
generated rule sets per rendering engine - including a GRASS GIS one.

What is taken (only what a GRASS map can use; no figures, no 900 MB of raw data):

  * ``templates/grass/colors/*.rules`` + ``*_class.csv`` + ``*_hypsometry.rules``
    -> ``corpus/cartography/assets/colors/`` (direct ``r.colors rules=`` input)
  * ``templates/grass/render_<pal>.sh``  -> ``assets/render/`` (worked d.vect examples)
  * ``templates/grass/symbol/**``        -> ``assets/symbols/`` (GRASS symbol files)
  * ``scheme/*.yaml``, ``scheme/palettes/*.yaml`` -> ``assets/scheme/``
  * ``registry/*.csv``, ``standards/index.csv`` (+ per-entry URLs) -> ``assets/registry/``

and it writes ``corpus/cartography/{palettes,classes,standards,glyphs}.md`` plus
``src/grassgis/data/cartography.json``.

Usage: python3 scripts/build_cartography.py [REPORT_DIR]

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import csv
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "src" / "grassgis" / "data"
OUT = HERE / "corpus" / "cartography"
ASSETS = OUT / "assets"

DEFAULT_SOURCE = os.environ.get(
    "GRASSGIS_MAP_STYLES", str(Path.home() / "Documents/LaTex/Report/20261220_PERSO_Map_Styles_Standards_Display")
)


def _same_bytes(dst: Path, src: Path) -> bool:
    """True when two files hold the same bytes (size alone lies: see the note on copy_one)."""
    try:
        return dst.stat().st_size == src.stat().st_size and dst.read_bytes() == src.read_bytes()
    except OSError:
        return False


def sync(src: Path, dst: Path) -> int:
    """Copy a file tree, skipping identical files; returns number written."""
    n = 0
    if not src.is_dir():
        return 0
    for f in sorted(src.rglob("*")):
        if not f.is_file():
            continue
        target = dst / f.relative_to(src)
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists() and _same_bytes(target, f):
            continue
        shutil.copy2(f, target)
        n += 1
    return n


def copy_one(src: Path, dst: Path) -> bool:
    """Copy one file when its bytes differ; returns True when the copy happened.

    Size alone is not enough here: the ingest rewrites what it copies (glyph grammar, legend
    format), so an rewritten file can match its source by length while differing in content, and a
    size-only check would leave the old conversion in place.
    """
    if not src.is_file():
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and _same_bytes(dst, src):
        return False
    shutil.copy2(src, dst)
    return True


def read_csv(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    with path.open(encoding="utf-8", errors="replace") as fh:
        return list(csv.DictReader(fh))


_RGB = r"\d{1,3}:\d{1,3}:\d{1,3}"
BAND_RE = re.compile(rf"^([\d.]+)\s*m\s+(?:f\s+)?([\d.]+)\s+({_RGB})\s*(?:#\s*(.*))?$")
POINT_RE = re.compile(rf"^([\d.]+)\s*m\s+({_RGB})\s*(?:#\s*(.*))?$")


def grassify_hypsometry(path: Path) -> int:
    """Rewrite one hypsometric band table into rules ``r.colors`` accepts; returns the band count.

    The report emits its bands with a unit token (``0 m 1499 234:220:193``). ``r.colors`` takes
    point rules only (``value r:g:b``): both the unit token and a two-value range line fail with
    ``bad rule (syntax error in the color format)``. Each band is therefore pinned at both ends,
    which keeps the bands hard-edged instead of letting r.colors interpolate from one ink to the
    next. Point rules that duplicate a band start are dropped. Idempotent: a converted file has
    no unit tokens and is left alone.
    """
    header: list[str] = []
    bands: list[tuple[float, float, str, str]] = []
    points: list[tuple[float, str]] = []
    for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line, _, _note = raw.partition("#")
        line = line.strip()
        if not line:
            if raw.lstrip().startswith("#") and len(header) < 2:
                header.append(raw.lstrip("# ").rstrip())
            continue
        note = raw.rsplit("#", 1)[1].strip() if "#" in raw else ""
        band = BAND_RE.match(line)
        point = POINT_RE.match(line)
        if band:
            bands.append((float(band.group(1)), float(band.group(2)), band.group(3), note))
        elif point:
            points.append((float(point.group(1)), point.group(2)))
        else:
            return 0  # already plain rules (or an unknown shape): leave the file alone
    # a point rule at a band start is the report's placeholder for "below the lowest published
    # band the style paints nothing": the band's own colour wins, so the point is dropped
    starts = {start for start, _, _, _ in bands}
    dropped = sum(1 for value, _ in points if value in starts)
    rules: dict[float, tuple[str, str]] = {v: (c, "") for v, c in points if v not in starts}
    for start, end, colour, note in bands:
        rules[start] = (colour, "")
        rules[end] = (colour, note)
    out = [
        f"# {header[0]}" if header else "# hypsometric bands",
        "# GRASS rules, converted from the report's band tables by scripts/build_cartography.py:",
        "# r.colors takes point rules (value r:g:b); each band is pinned at both ends so the",
        "# inks do not interpolate into each other. Unit tokens and 'a b colour' ranges are rejected.",
    ]
    if dropped:
        out.append(f"# {dropped} placeholder point rule(s) at a band start dropped.")
    out += [f"{value:g} {colour}" + (f"   # {note}" if note else "") for value, (colour, note) in sorted(rules.items())]
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return len(bands)


def validate_rules(files: list[Path]) -> dict[str, str]:
    """Apply each rules file to a scratch raster in one GRASS session; ``{name: 'ok' | error}``."""
    grass = shutil.which("grass")
    if not grass or not files:
        return {}
    script = ['r.mapcalc --overwrite "grassgis_check = row()" >/dev/null 2>&1 || exit 3']
    for f in files:
        # printf, not echo: bash's echo leaves \t literal, and the verdict lines are tab-separated
        script.append(
            f'err=$(r.colors map=grassgis_check rules="{f}" 2>&1) '
            f'&& printf "OK\\t%s\\n" "{f.name}" || printf "FAIL\\t%s\\t%s\\n" "{f.name}" "$(echo "$err" | tail -1)"'
        )
    with tempfile.NamedTemporaryFile("w", suffix=".sh", delete=False) as fh:
        fh.write("\n".join(script) + "\n")
        runner = Path(fh.name)
    try:
        res = subprocess.run(
            [grass, "--tmp-project", "XY", "--exec", "bash", str(runner)],
            capture_output=True,
            text=True,
            timeout=900,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return {}
    finally:
        runner.unlink(missing_ok=True)
    verdicts: dict[str, str] = {}
    for line in res.stdout.splitlines():
        parts = line.split("\t")
        if parts[0] == "OK":
            verdicts[parts[1]] = "ok"
        elif parts[0] == "FAIL":
            verdicts[parts[1]] = parts[2] if len(parts) > 2 else "failed"
    return verdicts


def header_comment(script: Path, limit: int = 14) -> str:
    """The generator's usage comment block of a render script."""
    if not script.is_file():
        return ""
    out = []
    for line in script.read_text(errors="replace").splitlines():
        if line.startswith("#!"):
            continue
        if line.startswith("#"):
            out.append(line.lstrip("# ").rstrip())
            if len(out) >= limit:
                break
        elif out:
            break
    return "\n".join(out).strip()


def yaml_top_sections(path: Path) -> dict[str, list[str]]:
    """Top-level YAML sections -> entry keys (indent 2), for classes/glyphs files."""
    sections: dict[str, list[str]] = {}
    cur = None
    if not path.is_file():
        return sections
    for line in path.read_text(errors="replace").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if not line.startswith(" ") and line.rstrip().endswith(":"):
            cur = line.rstrip()[:-1].strip()
            sections.setdefault(cur, [])
        elif line.startswith("  ") and not line.startswith("   ") and cur:
            key = line.strip()
            if key.endswith(":") and ":" not in key[:-1]:
                sections[cur].append(key[:-1].strip())
    return sections


def build_palettes_md(palettes: dict[str, dict], render_check: dict | None = None) -> str:
    lines = [
        "# Compiled map styles (palettes) and how to apply them in GRASS",
        "",
        "One entry per surveyed standard that could be turned into machine-readable rules.",
        "`coverage` is how much of the 149-class topographic vocabulary (`classes.md`) the standard",
        "names; `inks<3:1` counts inks whose WCAG contrast to paper is under 3:1 (quiet background",
        "cartography, not a defect - but do not reuse those inks for linework that must read).",
        "Colour model provenance is carried verbatim: a CMYK separation converted to sRGB without an",
        "ICC profile is a translation, and says so.",
        "",
        "| palette | standard | coverage | inks | inks<3:1 | hypsometry from | ink model |",
        "|---|---|---|---|---|---|---|",
    ]
    for name, p in sorted(palettes.items()):
        band = p.get("lowest_hypsometric_band_m") or "-"
        lines.append(
            f"| **{name}** | {p.get('standard', '')} | {p.get('coverage_pct', '')}% "
            f"| {p.get('distinct_inks', '')} | {p.get('inks_below_3:1', '')} | {band} m | {p.get('ink_model_short', '')} |"
        )
    lines += [
        "",
        "## Applying a style in GRASS",
        "",
        "```bash",
        "# 1. a class-coded raster (cat = scheme class code) -> r.colors rules",
        "r.colors map=landcover rules=$GRASSGIS/corpus/cartography/assets/colors/ign_classique.rules",
        "",
        "# 2. vectors: GRASS styles a whole map per d.vect call, so one call per class,",
        "#    filtered on the class column - exactly what the generated render scripts do.",
        "#    GRASS_RENDER_FILE_READ=TRUE is what makes the calls stack into one plate:",
        "export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE=plate.png \\",
        "       GRASS_RENDER_WIDTH=3508 GRASS_RENDER_HEIGHT=2480 GRASS_RENDER_FILE_READ=TRUE",
        "SPEC=commune_style DPI=300 bash $GRASSGIS/corpus/cartography/assets/render/render_ign_classique.sh",
        "",
        "# 3. relief: the hypsometric ramp of the standard itself, pinned band by band",
        "r.colors map=dem rules=$GRASSGIS/corpus/cartography/assets/colors/ign_classique_hypsometry.rules",
        "```",
        "",
        "> `$GRASSGIS` is this repository (`~/dev/MCP_GRASSGIS`). Inks are `R:G:B` or `#RRGGBB` - both",
        "> are accepted by `d.vect color=` and by `r.colors rules=` (verified against this build).",
        "> Four things a standard prescribes that GRASS cannot do, and what to do instead, are in",
        "> `grass-styling.md`: no dashes, no casings, no fill patterns, no vector transparency.",
        "",
    ]
    for name, p in sorted(palettes.items()):
        lines += [f"## {name} - {p.get('title', '')}", ""]
        lines += [f"- **standard**: `{p.get('standard', '')}` - **origin**: {p.get('origin', '')}"]
        lines += [f"- **ink model**: {p.get('ink_model', '')}"]
        lines += [
            (
                f"- **classes**: {p.get('classes_named', '?')} named / {p.get('classes_styled', '?')} styled of "
                f"{p.get('classes_total', '?')} ({p.get('coverage_pct', '?')}%), {p.get('substitutions', '?')} substituted"
            )
        ]
        lines += [
            (
                f"- **contrast**: min {p.get('min_contrast', '?')}:1, max {p.get('max_contrast', '?')}:1, "
                f"{p.get('inks_below_3:1', '?')} inks below 3:1"
            )
        ]
        if p.get("hypsometric_bands") and p["hypsometric_bands"] not in {"0", ""}:
            lines += [f"- **hypsometry**: {p['hypsometric_bands']} bands, lowest at {p.get('lowest_hypsometric_band_m', '?')} m"]
        if p.get("source", "").startswith("http"):
            lines += [f"- **source**: {p['source']} (accessed 2026-12-20)"]
        lines += [f"- **provenance**: {p.get('provenance_short', '')}"]
        lines += ["", "**Assets**:", ""]
        for key, label in (
            ("rules", "r.colors rules"),
            ("hypsometry", "hypsometric rules"),
            ("class_csv", "class table (cat -> ink/width/casing)"),
            ("render", "d.vect render script"),
        ):
            if p.get(key):
                verdict = p.get(f"{key}_ok", "")
                tag = f" - {label} (`r.colors` check: {verdict})" if verdict else f" - {label}"
                lines.append(f"- `corpus/cartography/{p[key]}`{tag}")
        if p.get("usage"):
            lines += ["", "From the generated script's own header:", "", "```", p["usage"], "```"]
        lines.append("")
    if render_check and not render_check.get("skipped"):
        calls = render_check.get("calls", {})
        unknown = render_check.get("unknown", {})
        lines += [
            "## Machine-checked against this build",
            "",
            "Every `d.*` call in the render scripts was checked option-by-option against the interfaces in",
            "`src/grassgis/data/modules.json` (this machine's GRASS), and every `.rules` file was applied to",
            "a scratch raster with `r.colors` by `scripts/build_cartography.py` at build time:",
            "",
        ]
        if calls:
            lines.append("- " + ", ".join(f"{n} `{m}` calls" for m, n in sorted(calls.items())) + " - all options exist here")
        if unknown:
            lines.append(f"- **not runnable as written** ({len(unknown)} script(s)):")
            for script, problems in sorted(unknown.items()):
                lines.append(f"  - `{script}`: {', '.join(problems)}")
        else:
            lines.append("- no unknown module, option or flag in any script")
        failed = {k: v for k, v in (render_check.get("rules_failed") or {}).items()}
        if failed:
            lines.append(f"- **rules rejected by `r.colors`**: {', '.join(f'`{k}` ({v})' for k, v in sorted(failed.items()))}")
        else:
            ok = sum(1 for p in palettes.values() for key in ("rules", "hypsometry") if p.get(f"{key}_ok") == "ok")
            if ok:
                lines.append(f"- {ok} rules file(s) applied without error by `r.colors`")
        bad_types = render_check.get("types") or {}
        if bad_types:
            lines += [
                "- **options given a value this build refuses** (a symbol file that is not there, or a value",
                "  outside the manual's `Options:` list):",
            ]
            for script, problems in sorted(bad_types.items()):
                lines.append(f"  - `{script}`: {', '.join(problems[:6])}")
        ingest = render_check.get("ingest") or {}
        if ingest:
            lines += [
                "",
                "Applied at ingest by `scripts/build_cartography.py` (visible in each script's header notes),",
                "because the report's GRASS backend was written against a different GRASS build:",
                "",
                f"- {ingest.get('renamed', 0)} option name(s) renamed (`icon_size`→`size`, `label_column`→`attribute_column`, `labl_*`→`label_*`/`font`);",
                f"- {ingest.get('units_ported', 0)} paper-unit value(s) wrapped in `$(px_pt …)`/`$(px_cm …)` - `width`, `label_size`",
                "  and `fontsize` are device pixels here while the standards state pt at print scale, so run",
                "  a script with `DPI=<the resolution you render at>` (default 150);",
                f"- {ingest.get('glyphs_hidden', 0)} sub-millimetre `size=` values turned into `size=0`, which is how this `d.vect`",
                "  says `no glyph, label only`;",
                f"- {ingest.get('layer_names_ported', 0)} themed `layer=<name>` value(s) turned into `layer=$L_<name>` (default 1) -",
                "  `layer=` is numeric here and a name parses as 0 and aborts;",
                f"- {ingest.get('types_ported', 0)} `type=boundary+centroid` turned into `type=area` - the compound is not one",
                "  of this `d.vect`'s types, while `type=area` fills with `fill_color` and outlines with `color`",
                "  (`color=none` leaves it unstroked; `type=boundary,centroid` strokes and draws centroid symbols);",
                f"- {ingest.get('alpha_dropped', 0)} `alpha=` removed - this `d.vect` has no transparency option;",
                f"- {ingest.get('glyph_files_repaired', 0)} glyph file(s) rewritten onto the grammar lib/symbol/read.c parses",
                "  (`COLOR r g b`, not `COLOR r:g:b`; a `RING` holds `LINE` elements, so a bare coordinate",
                "  list has to be wrapped) - as generated, those glyphs did not load at all;",
                f"- {ingest.get('legend_rows', 0)} legend rows written into one `.legend` file per style, for",
                "  `d.legend.vect input=` - without a legend file that module stops with",
                "  `No legend file defined`, and `d.vect` appends to `$GRASS_LEGEND_FILE` on every run;",
                f"- {ingest.get('glyph_dir_links', 0)} glyph director(ies) linked into `$GISBASE/etc/symbol` by the scripts (and unlinked on exit)",
                "  themselves - `d.vect` builds its `icon=` value list by scanning that one directory,",
                "  so a symbol shipped anywhere else is refused at parse time;",
                f"- {ingest.get('legend_symbol_dropped', 0)} `icon_area=0`/`icon_line=0` removed - those are legend symbol",
                "  names here and `0` aborts the call; use `-s` to keep a layer out of the legend;",
                f"- {ingest.get('hypsometry_bands_converted', 0)} hypsometric bands rewritten as pinned point rules;",
                f"- {ingest.get('comments_corrected', 0)} comment(s) about label haloes corrected - this `d.vect` does draw one",
                "  with `label_bgcolor=`/`label_bcolor=`, and `d.text -b` is bold, not a background;",
                "- the claim that GRASS takes no hex colour corrected in the headers (hex is accepted).",
            ]
        lines += [
            "",
            "Hypsometric tables ship as **point rules pinned at both ends of each band**. A `r.colors` rule",
            'line is one value and one colour (`lib/raster/color_rules.c`: `sscanf(buf, "%s %[^\\n]")`, then',
            "the colour parser gets the *rest of the line*), so there is no range form here: `0 m 1499 c` is a",
            "syntax error, `0 1499 234:220:193` is refused only because 1499 is not a colour component, and",
            "`0 100 255:0:0` is **accepted and wrong** - it paints the value 0 with `100:255:0`. Bands also",
            "interpolate between unpinned rules (measured: 21 greys across a ramp pinned to black and white,",
            "2 with both ends pinned), so each band is written twice. The ingest converts the report's band",
            "tables to that form and says so in each file's header; `cartography/colour-tables` has the rest.",
            "",
        ]
    return "\n".join(lines) + "\n"


def build_classes_md(classes: list[dict]) -> str:
    lines = [
        "# The 149-class topographic entity scheme",
        "",
        "A neutral vocabulary (from the map-styles report's `scheme/classes.yaml`) large enough to hold",
        "every surveyed standard and small enough to compare them. Use it as the `cls` column of your",
        "vector maps: the generated rules and render scripts style on it, and a legend then follows the",
        "standard's themed block order instead of an arbitrary one.",
        "",
        "Per-class inks, widths (pt), dash, casings and glyphs per palette: `assets/registry/class_matrix.csv`",
        "and `assets/colors/<palette>_class.csv`.",
        "",
        f"Total classes: {len(classes)}.",
        "",
        "| cls | geom | group | name | named by | substituted in |",
        "|---|---|---|---|---|---|",
    ]
    for c in classes:
        pass_by = [k for k, v in c["palettes"].items() if v.get("status") == "PASS"]
        other = [f"{k}({v['status']})" for k, v in c["palettes"].items() if v.get("status") not in {None, "", "PASS"}]
        lines.append(
            f"| **{c['cls']}** | {c['geom']} | {c['group']} | {c.get('name_en') or c.get('name_fr', '')} "
            f"| {len(pass_by)} palettes | {', '.join(other) if other else '-'} |"
        )
    lines += ["", "## Quantitative rules that are part of the sign", ""]
    for c in classes:
        if c.get("qty_rule"):
            lines.append(f"- **{c['cls']}** - {c['qty_rule']}")
    return "\n".join(lines) + "\n"


def build_standards_md(standards: dict[str, dict]) -> str:
    by_juris: dict[str, list[str]] = {}
    for code in sorted(standards):
        s = standards[code]
        by_juris.setdefault(s.get("jurisdiction") or code.split("-")[0], []).append(code)
    lines = [
        "# Surveyed cartographic standards index",
        "",
        (
            f"{len(standards)} entries (codes, issuers, status, URLs) surveyed by the map-styles report; "
            "`inks` counts machine-readable colour values found, `->` is the drawing implication for a map."
        ),
        "Colour values themselves are only in `assets/` for the compiled palettes (`palettes.md`); the rest",
        "of these entries document standards that publish no machine-readable colour.",
        "",
    ]
    for juris in sorted(by_juris):
        codes = by_juris[juris]
        label = juris if len(juris) <= 48 else juris[:48].rstrip() + "…"
        lines += [f"## {label} ({len(codes)})", ""]
        for code in codes:
            s = standards[code]
            bits = [f"- **{code}** - {s.get('title', '')}"]
            meta = [b for b in (s.get("issuer_short"), s.get("type_short"), s.get("year_or_status")) if b]
            if meta:
                bits[0] += f" _({' | '.join(meta)})_"
            if s.get("n_colours"):
                bits[0] += f" [{s['n_colours']} inks]"
            lines.append(bits[0])
            for url in s.get("urls", [])[:2]:
                lines.append(f"  - {url}")
            if s.get("draw"):
                lines.append(f"  - draws: {s['draw'][:150]}")
        lines.append("")
    return "\n".join(lines) + "\n"


def build_glyphs_md(glyphs: dict) -> str:
    lines = [
        "# Point, line and area glyphs as GRASS symbols",
        "",
        "GRASS has no SVG support: a point sign is a text symbol file read by `d.vect icon=`, with the",
        "grammar `lib/symbol/read.c` parses - `VERSION 1.0`, `BOX x y x2 y2` (which sets the scale), then",
        "`STRING`/`POLYGON` parts holding `COLOR r g b`/`FCOLOR` and the elements `RING`, `LINE` and `ARC`.",
        "There is no text primitive and no runtime colour: the ink is baked into the file. These glyphs",
        "were drawn from the public description of each sign, one file per palette variant so the ink",
        "matches that standard, and they ship already converted onto that grammar (as the report wrote",
        "them - `COLOR r:g:b`, coordinates loose inside `RING` - the reader refused every one of them).",
        "",
        "Installing them (verified on this build): `icon=` is a **closed option**, validated against the",
        "list `d.vect`'s `icon_files()` builds by scanning one directory:",
        "",
        "```",
        "$GISBASE/etc/symbol/<group>/<name>     # the only place icon= will accept a name from",
        "<mapset>/symbol/<group>/<name>         # S_read() would find it, but the option parser has",
        "                                       # already refused the value by then",
        "```",
        "",
        "So the per-mapset copy that works for other symbol readers is refused here",
        "(`Value <mapstyle_x/glyph> out of range for parameter <icon>`), and `GIS_DATA_PATH` does not",
        "help either. The generated render scripts link their glyph directory into `$GISBASE/etc/symbol`",
        "(user-writable on this machine) at the top of the script, and unlink their own links again on",
        "exit (`trap`) so nothing accumulates in the shared install:",
        "",
        "```bash",
        'ln -sfn "$PWD/corpus/cartography/assets/symbols/mapstyle_ign_classique" "$GISBASE/etc/symbol/mapstyle"',
        "d.vect map=pois icon=mapstyle/church size=20       # size in device pixels",
        "```",
        "",
        "`size` is a double (default 5, and a scale factor when `size_column=` is used) in **device",
        "pixels**: measured identical on-frame size at 600, 1200 and 2400 px wide frames, and `size=0`",
        "hides the glyph (1 ink pixel vs 33). The report's own scripts carry paper-mm numbers",
        "(0.21-0.28) for signs, which are not those pixels, so the scripts convert with `px_cm`/`px_pt`",
        "at a stated `DPI`. `cartography/grass-styling` has the grammar's failure modes.",
        "",
        "To convert an SVG icon of your own instead: `~/dev/svg2grass.symbol` (`svg2grasssymbol`, pure",
        "Python, no dependencies).",
        "",
    ]
    if glyphs.get("point"):
        lines += [f"## Point glyphs ({len(glyphs['point'])})", "", ", ".join(f"`{g}`" for g in glyphs["point"]), ""]
    if glyphs.get("line_symbols"):
        lines += [
            f"## Line decorations used ({len(glyphs['line_symbols'])})",
            "",
            ", ".join(f"`{g}`" for g in glyphs["line_symbols"]),
            "",
        ]
    if glyphs.get("patterns"):
        lines += [
            f"## Area patterns named by the standards ({len(glyphs['patterns'])})",
            "",
            "GRASS has no fill pattern: the generated rules emit the tint and a comment naming the",
            "engraving the standard prescribes (`marsh`, `scree`, `sand`, ...). Draw them yourself with",
            "`d.vect icon=` along a grid, or accept the tint and say so in the legend.",
            "",
            ", ".join(f"`{g}`" for g in glyphs["patterns"]),
            "",
        ]
    return "\n".join(lines) + "\n"


RENDER_FIXES = (
    # the report's GRASS backend was written against another GRASS build; each pair here was
    # checked against d.vect in this build (an unknown option makes d.vect print usage and fail)
    ("icon_size=", "size="),
    ("label_column=", "attribute_column="),
    ("labl_size=", "label_size="),
    ("labl_color=", "label_color="),
    ("labl_font=", "font="),
    # "boundary+centroid" is not one of this d.vect's types (point, line, boundary, centroid,
    # area, face) and aborts with "Value <boundary+centroid> out of range for parameter <type>".
    # The report used it to mean "this polygon, filled and outlined", which here is type=area:
    # verified - type=area paints fill_color and strokes with color, color=none leaves the fill
    # unstroked, and type=boundary,centroid strokes and draws centroid symbols but fills nothing.
    ("type=boundary+centroid", "type=area"),
)
TYPE_VALUE_RE = re.compile(r"type=boundary\+centroid")
PX_PREAMBLE_TPL = """
# --- how to render this file (added by scripts/build_cartography.py) -------------------------
# Point these at a raster device before running, or only the LAST call of this file survives:
#   export GRASS_RENDER_IMMEDIATE=cairo GRASS_RENDER_FILE=plate.png \\
#          GRASS_RENDER_WIDTH=3508 GRASS_RENDER_HEIGHT=2480      # A4 landscape at 300 dpi
#   export GRASS_RENDER_FILE_READ=TRUE                           # stack onto what is already there
#   DPI=300 bash <this file>
# GRASS_RENDER_FILE_READ must be exactly TRUE: lib/cairodriver/graph.c:180-181 and
# lib/pngdriver/graph_set.c:118-119 both do `do_read = p && strcmp(p, "TRUE") == 0`, so unset or
# any other value means "start from a blank page" for every single call. Measured on a 400x400
# cairo surface (d.rast of a coloured ramp, then d.vect type=line width=10 color=0:0:0): unset
# leaves 1 colour in the file (only the 57 600 px of lines); TRUE keeps the raster's 196 colours
# and adds the lines on top (188 distinct colours left after overdraw, 5 374 B).
# It cannot be made to work on a vector surface at all: cairodriver/graph.c:185 forces
# do_read = 0 for .pdf/.ps/.svg, so compose the plate as a raster and wrap it if a PDF is asked
# for: python3 -c "from PIL import Image; Image.open('plate.png').save('plate.pdf', resolution=300.0)"
# (the page comes out at px * 72 / resolution points: 400 px at 96 -> 300 x 300 pts, and
# 1754x1240 px at 150 -> 842 x 595.2 pts, i.e. A4 landscape).
#
# --- attribute columns this file reads (added by scripts/build_cartography.py) ---------------
#   columns: {cols}
# A column missing from where= makes every class call match nothing (an empty plate, rc 0).
# Label calls (attribute_column=) are type=point, so an areas-only specimen never reaches them:
# measured identical plates with and without the label column filled. On points it is a hard
# error, once per labelled call:
#   ERROR: Unable to open select cursor: 'select name from <spec> where cat = N'   (rc 1)
# A quick specimen: v.mkgrid grid=25,25 type=area, then
#   v.db.addcolumn map=spec columns="cls varchar(60)" and, to reach the labels and icons, a
#   point specimen too (v.random n=500 out=spec_pt, then v.db.addtable BEFORE v.db.addcolumn -
#   v.random writes no attribute table) with cls and name filled. Fill value= verbatim:
#   v.db.update has map/layer/column/value/query_column/where/sqliteextra and nothing else.
#
# --- paper units -> device pixels (added by scripts/build_cartography.py) --------------------
# This GRASS's d.vect takes width=, label_size= and d.legend fontsize= as *device* units: width
# and label_size are TYPE_INTEGER pixels and the cairo driver clamps the line width to >=1 px,
# while the standards state pt at print scale. Symbol size= is also device pixels (verified: the
# same size draws the same pixel width in 600, 1200 and 2400 px frames; size=0 hides the symbol),
# and the report's glyph sizes are cm. Set DPI to the resolution you render at (GRASS_RENDER_FILE
# or d.mon width/height), then every number below converts itself: DPI=300 bash <this file>.
DPI=${{DPI:-{dpi}}}
px_pt() {{ awk -v v="$1" -v d="$DPI" 'BEGIN{{w=v/72*d; printf "%d", (w<1 && w>0) ? 1 : int(w+0.5)}}'; }}
px_cm() {{ awk -v v="$1" -v d="$DPI" 'BEGIN{{w=v/2.54*d; printf "%d", (w<1 && w>0) ? 1 : int(w+0.5)}}'; }}

# --- themed layer names -> category layer numbers --------------------------------------------
# d.vect's layer= is numeric in this build: layer=hydro aborts with
# "ERROR: Option <layer> must be > 0". The report's specimen separated themes into named layers;
# here every theme defaults to layer 1 (one category layer, classes separated by the where=
# filter, which is what actually selects the sign). Set L_<theme>=<n> to match a specimen that
# really does number its themes.
{layers}
"""
DEFAULT_DPI = 150
CONVERT = {
    "width": ("px_pt", None),
    "label_size": ("px_pt", None),
    "fontsize": ("px_pt", None),
    "symbol_size": ("px_cm", None),
    "size": ("px_cm", 0.05),  # below this the report means "no glyph"; in d.vect that is size=0
}
LAYER_RE = re.compile(r"(?<![\w-])layer=([a-z][a-z0-9_]*)")


def port_layer_names(text: str) -> tuple[str, dict]:
    """Replace ``layer=<theme>`` with ``layer=$L_<theme>`` and declare the variables.

    :param text: render script text
    :returns: ``(new_text, {"layers": [...], "layer_calls": n})``
    """
    themes = sorted(set(LAYER_RE.findall(text)))
    if not themes:
        return text, {"layers": [], "layer_calls": 0}
    n_calls = len(LAYER_RE.findall(text))
    decl = "\n".join(
        f"L_{t}=${{L_{t}:-1}}   # {n_calls} themed call(s) in this file" if i == 0 else f"L_{t}=${{L_{t}:-1}}"
        for i, t in enumerate(themes)
    )
    text = LAYER_RE.sub(lambda m: f"layer=$L_{m.group(1)}", text)
    return text, {"layers": themes, "layer_calls": n_calls, "decl": decl}


def convert_paper_units(text: str) -> tuple[str, dict]:
    """Rewrite paper-unit option values as ``$(px_pt v)`` / ``$(px_cm v)`` calls.

    :param text: the render script's text
    :returns: ``(new_text, {"converted": n, "glyphs_hidden": n})``
    """
    stats = {"units_converted": 0, "glyphs_hidden": 0}

    def sub_option(match: re.Match) -> str:
        key, raw = match.group(1), match.group(2)
        func, hide_below = CONVERT[key]
        try:
            value = float(raw)
        except ValueError:
            return match.group(0)
        if value <= 0:
            return match.group(0)
        if hide_below is not None and value < hide_below:
            stats["glyphs_hidden"] += 1
            return f"{key}=0"
        stats["units_converted"] += 1
        return f"{key}=$({func} {raw})"

    pattern = re.compile(rf"(?<![\w-])({'|'.join(CONVERT)})=([0-9]+(?:\.[0-9]+)?)(?![\w.])")
    return pattern.sub(sub_option, text), stats


RENDER_CLAIM_FIXES = (
    # the report states GRASS takes no hex colour; that is wrong for this build - both
    # d.vect color=#RRGGBB and hex inside `r.colors rules=` were applied successfully here
    (
        "#   * colour is R:G:B or a colour-table name, never hex;",
        "#   * colour is R:G:B, #RRGGBB or a colour-table name (hex accepted: checked on 8.6);",
    ),
    # the report keeps symbol dirs next to the scripts and points GIS_DATA_PATH at them; this
    # d.vect ignores that for icon= (its value list is built by scanning $GISBASE/etc/symbol), so
    # the ingest drops the line and installs the glyphs with symlinks instead - see SYMBOL_LINK_TPL
    (
        'export GIS_DATA_PATH="${GIS_DATA_PATH:-$(cd "$(dirname "$0")" && pwd)/symbol:$GISBASE/etc/symbol}"',
        "# (ingest: GIS_DATA_PATH dropped - this d.vect resolves icon= only under $GISBASE/etc/symbol)",
    ),
)
SYMBOL_DIR_RE = re.compile(r"(?<![\w-])(?:icon|icon_area|icon_line)=([a-z][\w-]*)/")
# Columns the generated scripts read from the specimen's attribute table.
WHERE_COL_RE = re.compile(r'where="(\w+) *=')
ATTR_COL_RE = re.compile(r"attribute_column=(\w+)")


def needed_columns(text: str) -> str:
    """Name the attribute columns a generated render script reads from ``$SPEC``.

    ``where=`` filters and ``attribute_column=`` labels are the only two places a style
    reaches into the specimen's table; a filter column that is missing makes every class call
    match nothing, while a missing label column is a hard ``d.vect`` error.
    """
    filtered = sorted(set(WHERE_COL_RE.findall(text)) - {"cat"})
    labelled = sorted(set(ATTR_COL_RE.findall(text)) - set(filtered) - {"cat"})
    parts = [f"{c} (filtered by where=)" for c in filtered] + [f"{c} (labelled by attribute_column=)" for c in labelled]
    return ", ".join(parts) or "cat only"


SYMBOL_LINK_TPL = """
# --- glyph directories this build can actually see -------------------------------------------
# d.vect builds the value list for icon= (and icon_area=/icon_line=) by scanning $GISBASE/etc/symbol
# once, at parse time (icon_files() in display/d.vect/main.c), so a symbol shipped in any other
# folder is refused with "Value <mapstyle_x/glyph> out of range for parameter <icon>" - pointing
# GIS_DATA_PATH at it does not help (verified on 8.6). Link the palette's glyph directories into the
# install (idempotent; this build's etc/symbol is user-writable) and remove this run's own links
# again on exit: a leftover link is shared global state, and any run (or g.extension) deleting it
# mid-sheet silently drops every symbol from the plate (measured: 556 -> 64 colours). The trap only
# touches links that still point at this $GLYPHS, so concurrent sheets keep theirs. Undo by hand
# with: rm {links}
_mapstyle_unlink() {{
    for _d in {dirs}; do
        if [ -L "$GISBASE/etc/symbol/$_d" ] && [ "$(readlink "$GISBASE/etc/symbol/$_d")" = "$GLYPHS/$_d" ]; then
            rm -f "$GISBASE/etc/symbol/$_d"
        fi
    done
}}
trap _mapstyle_unlink EXIT
for _d in {dirs}; do
    if [ ! -d "$GLYPHS/$_d" ]; then
        echo "warn: no glyph directory $GLYPHS/$_d" >&2
    elif [ -e "$GISBASE/etc/symbol/$_d" ] && [ ! -L "$GISBASE/etc/symbol/$_d" ]; then
        echo "warn: $GISBASE/etc/symbol/$_d exists and is not a link - leaving it alone" >&2
    else
        ln -sfn "$GLYPHS/$_d" "$GISBASE/etc/symbol/$_d" ||
            echo "warn: cannot link $_d into $GISBASE/etc/symbol - those classes draw nothing" >&2
    fi
done
"""
GLYPHS_LINE = 'GLYPHS=${GLYPHS:-"$(cd "$(dirname "$0")/../symbols" && pwd)"}  # ingest: where the shipped glyphs live\n'
# icon_area/icon_line are *legend* symbol options in this d.vect ("Area/boundary symbol for
# legend"), not display switches: a bare 0 aborts with "Value <0> out of range for parameter
# <icon_area>", and the report's "no symbol in the legend" intent is served by the -s flag.
DROPPED_VALUE_RE = re.compile(r"\s+(?:icon_area|icon_line)=0(?![\w.])")

# The report's label passes say d.vect has no halo. On this build it does: label_bgcolor= and
# label_bcolor= draw one (verified - label_bcolor=0:0:0 around white glyphs adds a dark outline),
# and d.text -b is bold rather than a background. The comment is corrected rather than shipped.
HALO_COMMENT = (
    "no haloes in d.vect labels: use d.text with -b or a second pass",
    "halo: label_bgcolor= and label_bcolor= do work in this d.vect (d.text -b is bold, not a halo)",
)
ALPHA_RE = re.compile(r"\s+alpha=\d+(\.\d+)?")
TRANSPARENT_RE = re.compile(r"\s+alpha=(\d{1,3}(\.\d+)?)")


def grassify_render(path: Path, class_names: dict[str, str] | None = None) -> dict:
    """Rewrite one generated ``d.vect`` script onto what this GRASS build actually accepts.

    The report's GRASS backend was written against a different build, so as generated the scripts
    do not run here. Each repair is counted and reported in the script's own header notes:

    * legacy option names renamed (``RENDER_FIXES``), including ``type=boundary+centroid``, which
      this ``d.vect`` refuses and which means ``type=area`` here;
    * paper units wrapped in ``px_pt()``/``px_cm()`` - ``width``, ``label_size`` and ``fontsize``
      are device pixels, the standards state pt at print scale;
    * themed ``layer=<name>`` turned into ``layer=$L_<name>`` (numeric, default 1: a name parses as
      0 and dies inside the category code);
    * ``alpha=`` dropped outright - this build's ``d.vect`` has no transparency option at all, so a
      translucent class must be drawn with an ink lightened toward paper instead;
    * ``icon_area=0``/``icon_line=0`` dropped (legend symbol names, ``0`` aborts the call);
    * glyph directories symlinked into ``$GISBASE/etc/symbol``, the one place ``icon=`` resolves;
    * a ``.legend`` file written next to the script and passed to ``d.legend.vect input=``, without
      which that module stops with "No legend file defined".

    :param path: the copied ``render_*.sh`` to rewrite in place
    :param class_names: ``{cls: name}`` used to label the legend file readably
    :returns: counts of everything changed
    """
    text = path.read_text(encoding="utf-8", errors="replace")
    counts = {
        "renamed": 0,
        "alpha_dropped": 0,
        "alpha_translucent": 0,
        "legend_symbol_dropped": 0,
        "units_converted": 0,
        "glyphs_hidden": 0,
        "layer_calls": 0,
        "layers": [],
        "type_ported": 0,
        "glyph_dirs": [],
        "legend_rows": 0,
        "comments_corrected": 0,
    }
    counts["type_ported"] = len(TYPE_VALUE_RE.findall(text))
    for old, new in RENDER_FIXES:
        n = text.count(old)
        if n:
            text = text.replace(old, new)
            counts["renamed"] += n
    for old, new in RENDER_CLAIM_FIXES:
        text = text.replace(old, new)
    text, layer_stats = port_layer_names(text)
    counts["layer_calls"] = layer_stats["layer_calls"]
    counts["layers"] = layer_stats["layers"]
    text, unit_stats = convert_paper_units(text)
    counts.update(unit_stats)
    glyph_dirs = sorted(d for d in set(SYMBOL_DIR_RE.findall(text)) if (path.parent.parent / "symbols" / d).is_dir())
    counts["glyph_dirs"] = glyph_dirs
    if glyph_dirs and "$GISBASE/etc/symbol/$_d" not in text:
        block = SYMBOL_LINK_TPL.format(
            dirs=" ".join(glyph_dirs),
            links=" ".join(f"$GISBASE/etc/symbol/{d}" for d in glyph_dirs),
        )
        anchor = "set -euo pipefail\n"
        block = "\n" + GLYPHS_LINE + block
        text = text.replace(anchor, anchor + block, 1) if anchor in text else text + "\n" + block
    counts["alpha_translucent"] = sum(1 for m in TRANSPARENT_RE.finditer(text) if float(m.group(1)) < 100)
    counts["alpha_dropped"] = len(ALPHA_RE.findall(text))
    counts["legend_symbol_dropped"] = len(DROPPED_VALUE_RE.findall(text))
    notes = []
    if counts["units_converted"] or counts["layer_calls"]:
        if "px_pt()" not in text:  # idempotent: a converted script already has the helpers
            preamble = PX_PREAMBLE_TPL.format(
                dpi=DEFAULT_DPI,
                layers=layer_stats.get("decl", ""),
                cols=needed_columns(text),
            )
            anchor = "set -euo pipefail\n"
            text = text.replace(anchor, anchor + preamble, 1) if anchor in text else text + "\n" + preamble
        if counts["units_converted"]:
            notes.append(
                f"{counts['units_converted']} paper-unit value(s) wrapped in px_pt()/px_cm(): this d.vect takes"
                f" device pixels, so run the script with DPI=<the resolution you render at> (default {DEFAULT_DPI})"
            )
        if counts["layer_calls"]:
            notes.append(
                f"{counts['layer_calls']} themed layer=<name> value(s) turned into layer=$L_<name> (default 1):"
                " this d.vect parses a layer name as 0 and refuses it"
            )
    if counts["glyphs_hidden"]:
        notes.append(f"{counts['glyphs_hidden']} size=0.01.. turned into size=0 (this d.vect hides the glyph at 0)")
    if counts["type_ported"]:
        notes.append(
            f"{counts['type_ported']} type=boundary+centroid turned into type=area: 'boundary+centroid' is not"
            " one of this d.vect's types and aborts, while type=area fills with fill_color and outlines with color"
        )
    if counts["glyph_dirs"]:
        notes.append(
            f"icon= glyph dirs {', '.join(counts['glyph_dirs'])} linked into $GISBASE/etc/symbol at the top of"
            " this script: this d.vect only accepts symbols it finds there, GIS_DATA_PATH does not help"
        )
    if counts["alpha_dropped"]:
        text = ALPHA_RE.sub("", text)
        notes.append(
            f"{counts['alpha_dropped']} alpha= option(s) removed ({counts['alpha_translucent']} were sub-opaque)"
            " - d.vect in this build has no transparency; lighten the ink toward paper instead"
        )
    if counts["legend_symbol_dropped"]:
        text = DROPPED_VALUE_RE.sub("", text)
        notes.append(
            f"{counts['legend_symbol_dropped']} icon_area=0/icon_line=0 removed - in this d.vect those are"
            " legend symbol names, and 0 aborts the call; use -s to keep a layer out of the legend"
        )
    n_halo = text.count(HALO_COMMENT[0])
    if n_halo:
        text = text.replace(HALO_COMMENT[0], HALO_COMMENT[1])
        counts["comments_corrected"] = n_halo
        notes.append(
            f"{n_halo} comment(s) corrected: this d.vect does have a label halo (label_bgcolor=,"
            " label_bcolor= - verified, label_bcolor draws an outline around the glyphs) and d.text -b"
            " is bold, not a background"
        )
    unmatched: list[str] = []
    if MS_CALL_RE.search(text):
        rows, unmatched = helper_legend_rows(text, class_names or {})
    else:
        rows = legend_rows(text, class_names)
    counts["legend_rows"] = len(rows)
    legend = path.with_suffix(".legend")
    if rows:
        # no comments, no blank lines: d.legend.vect splits every line on '|' and trusts the field
        # count, so a '#' header or an empty line takes the module down with SIGSEGV (verified)
        legend.write_text("\n".join(rows) + "\n", encoding="utf-8")
        counts["legend_fields_ok"] = all(row.count("|") == _LEGEND_COLS - 1 for row in rows)
        counts["legend_labels"] = sum(1 for row in rows if "|" in row and not row.startswith("#"))

        def _add_input(match: re.Match) -> str:
            code, sep, note = match.group(0).partition("   #")
            if re.search(r"(?<![\w-])input=", code):
                return match.group(0)
            return f'{code} input="$(dirname "$0")/{legend.name}"{sep}{note}'

        text = re.sub(r"^d\.legend\.vect .*$", _add_input, text, flags=re.MULTILINE)
        notes.append(
            f"{legend.name} written with {len(rows)} legend row(s): draw it with d.legend.vect input=<that file>,"
            " which stops with 'No legend file defined' without one. The file holds only"
            f" {_LEGEND_COLS}-field rows - a comment line, a blank line or a short row segfaults"
            " d.legend.vect, so never add one"
        )
    if unmatched:
        notes.append(f"layers left out of the legend, being no class of the scheme: {', '.join(unmatched)}")
    if notes:
        text = text.replace("\n", "".join(f"\n# ingest note: {n}\n" for n in notes), 1)
    path.write_text(text, encoding="utf-8")
    return counts


_OPT_RE = re.compile(r"(?<![\w.#-])([a-z][a-z0-9_]*)=")
_FLAG_RE = re.compile(r"(?<![\w-])(-{1,2}[A-Za-z][\w-]*)")
_NUMERIC = {"integer": int, "float": float}
# options whose value must be a symbol name (dir/name under a symbol directory). The interface
# XML's option lists parse to whitespace here, so this short list is explicit rather than derived.
SYMBOL_OPTIONS = {"icon", "icon_area", "icon_line"}


def _symbol_exists(value: str, render_dir: Path) -> bool:
    """True when ``dir/name`` resolves in the shipped symbol tree or in this GRASS's own.

    The render scripts link their glyph directories into ``$GISBASE/etc/symbol`` (that is the one
    place d.vect looks), and the shipped tree is ``corpus/cartography/assets/symbols``; core
    symbols like ``basic/circle`` resolve in ``$GISBASE`` without any link.
    """
    if (render_dir.parent / "symbols" / value).is_file():
        return True
    gisbase = os.environ.get("GISBASE", "")
    return bool(gisbase and (Path(gisbase) / "etc" / "symbol" / value).is_file())


def _manual_option_sets(module: str, manuals_dir: Path, cache: dict) -> dict[str, set[str]]:
    """``{param: allowed values}`` from a manual page's ``Options: *a, b, c*`` lines.

    Used to catch values the parser refuses ("Value <boundary+centroid> out of range for
    parameter <type>"). Only word-like option lists are kept, so a numeric range ("0-100") or a
    colour list never rejects a legitimate value. Free-text options have no such line at all.

    :param module: module name, e.g. ``d.vect``
    :param manuals_dir: ``corpus/manuals``
    :param cache: memo across calls, keyed by module name
    :returns: ``{param: {values}}``, empty when the page is missing
    """
    if module in cache:
        return cache[module]
    page = manuals_dir / f"{module}.md"
    found: dict[str, set[str]] = {}
    if page.is_file():
        current = ""
        for line in page.read_text(encoding="utf-8", errors="replace").splitlines():
            param = re.match(r"^\*\*([a-z][a-z0-9_]*)\*\*=", line.strip())
            if param:
                current = param.group(1)
                continue
            opts = re.match(r"^Options: \*(.+)\*\s*$", line.strip())
            if opts and current:
                values = {v.strip() for v in opts.group(1).split(",")}
                if values and all(re.fullmatch(r"[a-z][a-z0-9_.]*", v) for v in values):
                    found[current] = values
                current = ""
    cache[module] = found
    return found


_GEOM_BY_TYPE = {"area": "area", "face": "area", "line": "line", "boundary": "line", "point": "point", "centroid": "point"}
_LEGEND_COLS = 9
LEGEND_NOTE = (
    "d.legend.vect in this build reads a pipe-separated legend file",
    "(label|symbol|size|colour type|feature colour|fill colour|line width|geometry|count) named by",
    "input= or by the GRASS_LEGEND_FILE environment variable; without one it stops with",
    '"No legend file defined". d.vect appends a line to $GRASS_LEGEND_FILE on every run, so pass',
    "this file with input= and never export it. The count column is metadata: d.legend.vect does",
    "not draw it (verified, ink identical for 0 and 12345). Geometry and symbol names are this",
    "build's (legend/area, legend/line, or the class's own point symbol). Written by",
    "scripts/build_cartography.py from the class calls below: label = legend_label, else the cls",
    "in where=, else the map name; a cased class takes its colours from the topmost pass.",
)


def _unquote(value: str) -> str:
    """Drop one matching pair of surrounding quotes (``'hydro.area'`` -> ``hydro.area``)."""
    if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def _call_opts(code: str) -> dict[str, str]:
    """``{option: value}`` for one ``d.*`` call, quotes stripped, first value wins."""
    found = re.findall(r"(?<![\w-])([a-z][a-z0-9_]*)=(\$\([^)]*\)|\"[^\"]*\"|'[^']*'|[^\s;]+)", code)
    opts: dict[str, str] = {}
    for key, value in found:
        opts.setdefault(key, _unquote(value))
    return opts


def script_calls(text: str):
    """Yield ``(module, code)`` for every ``d.*`` command a render script would run.

    Continuations are joined and comments dropped - a trailing two-space note and whole comment
    lines - so what comes out is what the shell would execute.

    :param text: the script's text
    :returns: iterator of ``(module name, command)``
    """
    pending = ""
    for raw in text.splitlines():
        if raw.lstrip().startswith("#"):
            continue
        line = (pending + " " + raw.strip()).strip() if pending else raw.strip()
        if line.endswith("\\"):
            pending = line[:-1]
            continue
        pending = ""
        if not line.startswith("d."):
            continue
        code = re.split(r"\s{2,}#", line, maxsplit=1)[0]
        found = re.match(r"(d\.[\w.]+)", code)
        if found:
            yield found.group(1), code


def _px_points(value: str) -> int:
    """Resolve a call's ``width=`` into device pixels at ``DEFAULT_DPI``.

    The ingest leaves two shapes: a ``$(px_pt 0.4)`` call, whose argument is still a paper point,
    or a literal, which after porting is already pixels (or 0). Anything unparseable is 1, the
    narrowest line this build can draw.
    """
    value = (value or "").strip()
    if not value:
        return 1
    call = re.search(r"px_pt\s+([0-9.]+)", value)
    if call:
        try:
            width = float(call.group(1)) / 72 * DEFAULT_DPI
        except ValueError:
            return 1
        return 1 if 0 < width < 1 else max(1, int(width + 0.5))
    try:
        return max(1, int(float(value)))
    except ValueError:
        return 1


def legend_rows(text: str, names: dict[str, str] | None = None) -> list[str]:
    """Legend file lines for the ``d.vect`` calls in a render script, in draw order.

    Labels come from ``legend_label``, else from the ``cls`` in the call's ``where``, else the map
    name; with the class matrix available, the standard's name for the class is put in front of the
    code so a printed plate reads. A cased class is drawn twice, so its last (topmost) pass supplies
    the colours while the first pass keeps its place in the order. A subtitle line is inserted
    whenever the class group (the part before the first dot) changes.

    :param text: render script text (already ported onto this build)
    :param names: ``{cls: name}`` from the class matrix, used when non-empty
    :returns: legend file lines, empty when the script draws no labelled class
    """
    order: list[str] = []
    rows: dict[str, list[str]] = {}
    groups: dict[str, str] = {}
    for module, code in script_calls(text):
        if module != "d.vect":
            continue
        opts = _call_opts(code)
        cls = ""
        where = re.search(r"cls\s*=\s*'([^']+)'", opts.get("where", ""))
        if where:
            cls = where.group(1)
        code_label = opts.get("legend_label") or cls or opts.get("map", "")
        if not code_label:
            continue
        named = (names or {}).get(cls, "")
        label = f"{named} [{cls}]" if named and named != cls else code_label
        types = (opts.get("type", "area") or "area").split(",")
        geom = _GEOM_BY_TYPE.get(types[0], "area")
        symbol = opts.get("icon") or ("legend/line" if geom == "line" else "legend/area")
        row = [
            label,
            symbol,
            "5",
            "lf",
            opts.get("color") or "none",
            opts.get("fill_color") or "none",
            str(_px_points(opts.get("width", ""))),
            geom,
            "0",  # the count is metadata: verified, d.legend.vect does not draw it
        ]
        if label not in rows:
            order.append(label)
            groups[label] = cls.split(".")[0].replace("_", " ") if "." in cls else ""
        rows[label] = row
    lines: list[str] = []
    group = None
    for label in order:
        first = groups[label]
        if first != group:
            group = first
            if first:
                lines.append(first.capitalize() + "|" * (_LEGEND_COLS - 1))
        lines.append("|".join(rows[label]))
    return lines


# One class and pass of a current render script: ``ms_area cover_crop 255:255:255 1``.
MS_CALL_RE = re.compile(r"^(ms_area|ms_line|ms_point) ([a-z]\w*) (.+?)(?:\s+#.*)?$", re.MULTILINE)
_MS_FIELDS = {"ms_area": 2, "ms_line": 3, "ms_point": 4}
_WHITE = 235  # an ink with every channel above this vanishes on a white legend


def helper_calls(text: str) -> list[tuple[str, str, str, list[str]]]:
    """``(helper, layer, derived suffix, arguments)`` for each class call of a render script.

    The map name is the class with its dots as underscores, plus ``__<suffix>`` on layers cut
    from it: ``d`` dashes, ``h`` hatches, ``p`` patterns, ``m`` repeated marks, ``f`` line fills.
    """
    calls = []
    for helper, name, args in MS_CALL_RE.findall(text):
        layer, _, suffix = name.partition("__")
        calls.append((helper, layer, suffix, args.split()))
    return calls


def _on_paper(ink: str, opacity: str, paper: str) -> str:
    """The opaque colour an ink gives over the paper: d.legend.vect has no transparency."""
    share = float(opacity)
    if share >= 1:
        return ink
    mixed = (round(int(i) * share + int(p) * (1 - share)) for i, p in zip(ink.split(":"), paper.split(":"), strict=True))
    return ":".join(str(v) for v in mixed)


def _is_white(ink: str) -> bool:
    return min(int(v) for v in ink.split(":")) > _WHITE


def helper_legend_rows(text: str, names: dict[str, str]) -> tuple[list[str], list[str]]:
    """Legend file lines for a script made of ``ms_area``/``ms_line``/``ms_point`` calls.

    One row per class, grouped by the part before the first dot:

    * a sign keeps its glyph, ink and size;
    * an area shows its fill inside its own outline, or the ink of its pattern without either;
    * a cased line is a swatch, casing around ink, because one legend line has one colour. A white
      under-pass is a halo, not a casing, and is left out;
    * any other line is a line, dashed ones included: the module has no dash.

    :param text: render script text
    :param names: ``{cls: name}`` of the whole scheme, which also turns map names back into classes
    :returns: ``(rows, layers that belong to no class)``
    """
    classes = {cls.replace(".", "_"): cls for cls in names}
    found = re.search(r"^MS_PAPER=(\d+:\d+:\d+)", text, re.MULTILINE)
    paper = found.group(1) if found else "255:255:255"
    found = re.search(r"^MS_SYMBOLS=(\S+)", text, re.MULTILINE)
    glyphs = found.group(1) if found else ""
    passes: dict[str, list[tuple[str, str, list[str]]]] = {}
    unmatched: set[str] = set()
    for helper, layer, suffix, args in helper_calls(text):
        if layer in classes:
            passes.setdefault(classes[layer], []).append((helper, suffix, args))
        else:
            unmatched.add(layer)

    groups: dict[str, list[str]] = {}
    for cls, drawn in passes.items():
        own = [(h, a) for h, s, a in drawn if not s or s[0] == "d"]
        fills = [_on_paper(a[0], a[1], paper) for h, a in own if h == "ms_area"]
        lines = [(_on_paper(a[0], a[2], paper), float(a[1])) for h, a in own if h == "ms_line"]
        signs = [a for h, a in own if h == "ms_point"]
        marks = [_on_paper(a[0], a[-1], paper) for h, s, a in drawn if s and s[0] != "d" and h != "ms_point"]
        symbol, size, ink, fill, width, geom = "legend/area", "5", "none", "none", "1", "area"
        if fills:
            fill = fills[-1]
            if lines:
                ink, width = lines[-1][0], str(_px_points(f"px_pt {lines[-1][1]}"))
            elif marks:
                ink = marks[0]
        elif lines:
            (under, wide), (top, narrow) = lines[0], lines[-1]
            if wide > narrow and under != top and not _is_white(under):
                ink, fill, width = under, top, str(_px_points(f"px_pt {(wide - narrow) / 2}"))
            else:
                symbol, ink, width, geom = "legend/line", top, str(_px_points(f"px_pt {narrow}")), "line"
        elif signs:
            glyph, points, colour, opacity = signs[-1]
            ink = fill = _on_paper(colour, opacity, paper)
            symbol, size, geom = f"{glyphs}/{glyph}", str(_px_points(f"px_pt {points}")), "point"
        elif marks:
            ink = marks[0]
        named = names.get(cls, "")
        label = (f"{named} [{cls}]" if named and named != cls else cls).replace("|", "/")
        row = "|".join([label, symbol, size, "lf", ink, fill, width, geom, "0"])
        groups.setdefault(cls.split(".")[0].replace("_", " ").capitalize(), []).append(row)
    rows = []
    for group, members in groups.items():
        rows += [group + "|" * (_LEGEND_COLS - 1), *members]
    return rows, sorted(unmatched)


def check_helper_calls(text: str, render_dir: Path) -> tuple[dict[str, int], list[str]]:
    """Count the class calls of a render script and list those that could not draw."""
    counts: dict[str, int] = {}
    faults: list[str] = []
    found = re.search(r"^MS_SYMBOLS=(\S+)", text, re.MULTILINE)
    glyphs = found.group(1) if found else ""
    for helper, layer, _, args in helper_calls(text):
        counts[helper] = counts.get(helper, 0) + 1
        where = f"{helper} {layer}"
        if len(args) != _MS_FIELDS[helper]:
            faults.append(f"{where} has {len(args)} arguments, not {_MS_FIELDS[helper]}")
            continue
        ink = args[2] if helper == "ms_point" else args[0]
        if not re.fullmatch(r"\d{1,3}:\d{1,3}:\d{1,3}", ink) or max(map(int, ink.split(":"))) > 255:
            faults.append(f"{where} colour {ink} is not R:G:B")
        numbers = args[1:] if helper != "ms_point" else [args[1], args[3]]
        if not all(re.fullmatch(r"\d*\.?\d+", n) for n in numbers) or float(args[-1]) > 1:
            faults.append(f"{where} has a size or opacity out of range: {' '.join(numbers)}")
        if helper == "ms_point" and not _symbol_exists(f"{glyphs}/{args[0]}", render_dir):
            faults.append(f"{where} glyph {glyphs}/{args[0]} has no symbol file")
    return counts, faults


def _blank_substitutions(code: str) -> str:
    """Empty every ``$(...)`` in a shell line, nested ones included.

    What stands inside belongs to another command: the ``s=`` of ``$(awk -v s=...)`` is not an
    option of the ``d.vect`` call around it. The ``$()`` left behind still marks a computed value.
    """
    out: list[str] = []
    depth = 0
    for i, char in enumerate(code):
        if depth == 0:
            out.append(char)
            if char == "(" and i and code[i - 1] == "$":
                depth = 1
        elif char == "(":
            depth += 1
        elif char == ")":
            depth -= 1
            if depth == 0:
                out.append(char)
    return "".join(out)


def check_render_scripts(render_dir: Path, modules_json: Path) -> dict:
    """Check every ``d.*`` call in the render scripts against this build's real interfaces.

    Option names, flags and numeric value types are compared with the
    ``--interface-description`` registries in ``src/grassgis/data/modules.json``, and closed
    option values with the manual pages, so what ships as a template is known to parse here.
    Trailing ``#`` notes are stripped first (a note telling the reader to use ``d.text -b`` is
    not a ``d.vect -b``).

    :param render_dir: directory holding ``render_*.sh``
    :param modules_json: the module registry produced by ``scripts/build_modules.py``
    :returns: ``{"calls": {...}, "unknown": {...}, "types": {...}, "skipped": bool}``
    """
    if not modules_json.is_file():
        return {"calls": {}, "unknown": {}, "types": {}, "skipped": True}
    modules = json.loads(modules_json.read_text(encoding="utf-8")).get("modules", {})
    manuals_dir = render_dir.parent.parent.parent / "manuals"
    option_cache: dict[str, dict[str, set[str]]] = {}
    calls: dict[str, int] = {}
    unknown: dict[str, list[str]] = {}
    types: dict[str, list[str]] = {}
    for script in sorted(render_dir.glob("render_*.sh")):
        body = script.read_text(encoding="utf-8", errors="replace")
        helped, faults = check_helper_calls(body, render_dir)
        for helper, n in helped.items():
            calls[helper] = calls.get(helper, 0) + n
        if faults:
            types.setdefault(script.name, []).extend(faults)
        pending = ""
        for raw in body.splitlines():
            if raw.lstrip().startswith("#"):
                continue
            line = (pending + " " + raw.strip()).strip() if pending else raw.strip()
            if line.endswith("\\"):
                pending = line[:-1]
                continue
            pending = ""
            if not line.startswith("d."):
                continue
            code = _blank_substitutions(re.split(r"\s{2,}#", line, maxsplit=1)[0])
            found = re.match(r"(d\.[\w.]+)", code)
            if not found or found.group(1) not in modules:
                unknown.setdefault(script.name, []).append(f"unknown module {found and found.group(1)}")
                continue
            name = found.group(1)
            calls[name] = calls.get(name, 0) + 1
            params = {p["name"]: p.get("type", "") for p in (modules[name].get("params") or [])}
            valid = set(params) | {f["name"] for f in (modules[name].get("flags") or [])}
            allowed = _manual_option_sets(name, manuals_dir, option_cache)
            for key in _OPT_RE.findall(code):
                if key not in valid:
                    unknown.setdefault(script.name, []).append(f"{name} {key}=")
                    continue
                value = re.search(rf"{key}=(\$\([^)]*\)|\"[^\"]*\"|[^\s;]+)", code)
                value = value.group(1).strip('"') if value else ""
                if key in SYMBOL_OPTIONS and value and "$" not in value:
                    if "/" not in value:
                        types.setdefault(script.name, []).append(f"{name} {key}={value} is not a dir/name symbol")
                    elif not _symbol_exists(value, render_dir):
                        types.setdefault(script.name, []).append(f"{name} {key}={value} has no symbol file")
                if key in allowed and value and "$" not in value:
                    for part in value.split(","):
                        if part not in allowed[key]:
                            types.setdefault(script.name, []).append(
                                f"{name} {key}={value}: '{part}' is not one of {sorted(allowed[key])}"
                            )
                kind = _NUMERIC.get(params[key])
                if kind and value and "$" not in value and "," not in value:
                    try:
                        kind(value)
                    except ValueError:
                        types.setdefault(script.name, []).append(f"{name} {key}={value} is not {params[key]}")
            for flag in _FLAG_RE.findall(code):
                if flag.startswith("--"):
                    continue
                for char in flag[1:]:
                    if char not in valid:
                        unknown.setdefault(script.name, []).append(f"{name} -{char}")
    return {
        "calls": calls,
        "unknown": {k: sorted(set(v)) for k, v in unknown.items()},
        "types": {k: sorted(set(v)) for k, v in types.items()},
        "skipped": False,
    }


_PAIR_RE = re.compile(r"-?[0-9.]+(?:\s+-?[0-9.]+)+$")


def grassify_symbols(symbols_dir: Path) -> dict:
    """Rewrite every shipped glyph onto the grammar this GRASS parses; returns the counts.

    See :func:`grassify_symbol` for the two shapes ``lib/symbol/read.c`` refuses. Glyphs are the
    least replaceable part of a compiled style - a missing glyph means the class has no sign at
    all - so this runs over the synced tree on every build, and the totals land in the corpus
    payload next to the render-script verdicts.

    :param symbols_dir: ``corpus/cartography/assets/symbols``
    :returns: ``{"files": n, "changed": n, "colours": n, "lines": n, "stray_colours": n}``
    """
    totals = {"files": 0, "changed": 0, "colours": 0, "lines": 0, "stray_colours": 0}
    for f in sorted(symbols_dir.glob("*/*")):
        if not f.is_file():
            continue
        totals["files"] += 1
        counts = grassify_symbol(f)
        totals["changed"] += 1 if counts["changed"] else 0
        totals["colours"] += counts["colours"]
        totals["lines"] += counts["lines"]
        totals["stray_colours"] += counts["stray_colours"]
    return totals


def grassify_symbol(path: Path) -> dict:
    """Rewrite one glyph file onto the grammar ``lib/symbol/read.c`` actually parses.

    The report's compiler writes two shapes this build's reader rejects:

    * ``COLOR 26:26:26`` - the colour is read with ``sscanf(data, "%d %d %d")``, so a colon list
      warns ``Incorrect symbol color`` and the part silently falls back to the default ink;
    * a coordinate list written straight inside ``RING`` - ``RING`` holds elements, and the only
      element that carries a coordinate list is ``LINE``, which runs to its own ``END``. Bare pairs
      abort the whole file with ``Unknown keyword in symbol: '0.180 0.050'``, so the glyph does not
      load at all and ``d.vect`` draws nothing for that class;
    * a ``COLOR``/``FCOLOR`` outside any ``STRING``/``POLYGON`` part - the reader writes it into the
      *current part*, which is still null there, and ``d.vect`` dies with ``munmap_chunk(): invalid
      pointer``. The report writes the part colour at top level *and* inside each part, so dropping
      the loose one loses nothing.

    ``VERSION``, ``BOX``, ``STRING``, ``ARC`` and well-formed ``LINE`` blocks are already correct
    and are left alone, which also makes the rewrite idempotent.

    :param path: the glyph file to rewrite in place
    :returns: ``{"colours": n, "lines": n, "stray_colours": n, "changed": bool}``
    """
    text = path.read_text(encoding="utf-8", errors="replace")
    out: list[str] = []
    run: list[str] = []
    counts = {"colours": 0, "lines": 0, "stray_colours": 0}

    def flush() -> None:
        nonlocal run
        if run:
            out.append("LINE")
            out.extend(run)
            out.append("END")
            counts["lines"] += 1
            run = []

    in_ring = False
    in_line = False
    depth = 0  # 0 outside any part, 1 inside STRING/POLYGON, 2 inside its RING
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.lstrip().startswith("#"):
            out.append(line)
            continue
        stripped = line.strip()
        key = stripped.split(" ")[0]
        if in_line:  # inside a LINE block the coordinates are already correctly placed
            out.append(line)
            if key == "END":
                in_line = False
            continue
        if key == "LINE":
            flush()
            in_line = True
            out.append(line)
            continue
        if key in ("STRING", "POLYGON"):
            flush()
            depth = 1
            out.append(line)
            continue
        if key == "RING":
            flush()
            in_ring = True
            depth = 2
            out.append("RING")
            continue
        if in_ring and _PAIR_RE.match(stripped):
            run.append(stripped)
            continue
        flush()
        if key == "END":
            if in_ring:
                in_ring = False
            depth = max(0, depth - 1)
        if key in ("COLOR", "FCOLOR"):
            if depth == 0:
                counts["stray_colours"] += 1
                continue
            if ":" in stripped:
                head, _, rest = stripped.partition(" ")
                out.append(f"{head} {rest.replace(':', ' ')}")
                counts["colours"] += 1
                continue
        out.append(line)
    flush()
    new = "\n".join(out) + "\n"
    counts["changed"] = new != text
    if counts["changed"]:
        path.write_text(new, encoding="utf-8")
    return counts


def class_details(colors_dir: Path) -> dict[str, dict[str, dict]]:
    """``{palette: {cls: style}}`` from the per-class CSVs (ink, width, dash, casing, glyph)."""
    out: dict[str, dict[str, dict]] = {}
    for f in sorted(colors_dir.glob("*_class.csv")):
        palette = f.name[: -len("_class.csv")]
        rows = {}
        for row in read_csv(f):
            cls = (row.get("cls") or "").strip()
            if cls:
                rows[cls] = {k: (row.get(k) or "").strip() for k in _CLASS_COLS if (row.get(k) or "").strip()}
        out[palette] = rows
    return out


_CLASS_COLS = (
    "ink_rgb",
    "fill_rgb",
    "width_pt",
    "dash",
    "casing_rgb",
    "casing_pt",
    "glyph",
    "symbol_line",
    "opacity",
    "named_in_standard",
)


def main() -> int:
    t0 = time.time()
    src = Path(sys.argv[1] if len(sys.argv) > 1 else DEFAULT_SOURCE).expanduser()
    if not src.is_dir():
        print(f"cartography: source report not found at {src} - section left as-is")
        return 0

    ASSETS.mkdir(parents=True, exist_ok=True)
    written = {
        "colors": sync(src / "templates/grass/colors", ASSETS / "colors"),
        "symbols": sync(src / "templates/grass/symbol", ASSETS / "symbols"),
        "scheme": sync(src / "scheme", ASSETS / "scheme"),
    }
    # the render scripts sit loose in templates/grass/: take only those
    written["render"] = 0
    (ASSETS / "render").mkdir(exist_ok=True)
    for f in sorted((src / "templates/grass").glob("render_*.sh")):
        if copy_one(f, ASSETS / "render" / f.name):
            written["render"] += 1
    # GRASS-side fixes, applied after every copy so a re-sync cannot undo them
    bands = sum(grassify_hypsometry(f) for f in sorted((ASSETS / "colors").glob("*_hypsometry.rules")))
    glyphs_fixed = grassify_symbols(ASSETS / "symbols")
    written["glyphs_repaired"] = glyphs_fixed["changed"]
    matrix = read_csv(src / "registry/class_matrix.csv")
    class_names = {
        row.get("cls", ""): (row.get("name_fr") or row.get("name_en") or "").strip() for row in matrix if row.get("cls")
    }
    render_files = sorted((ASSETS / "render").glob("render_*.sh"))
    render_fixes = [grassify_render(f, class_names) for f in render_files]
    fixes_by_script = {f.stem: c for f, c in zip(render_files, render_fixes, strict=True)}
    written["hypsometry_converted"] = bands
    written["render_options_fixed"] = sum(c["renamed"] for c in render_fixes)
    written["alpha_dropped"] = sum(c["alpha_dropped"] for c in render_fixes)
    written["legend_symbol_dropped"] = sum(c["legend_symbol_dropped"] for c in render_fixes)
    written["units_ported"] = sum(c["units_converted"] for c in render_fixes)
    written["glyphs_hidden"] = sum(c["glyphs_hidden"] for c in render_fixes)
    written["layer_names_ported"] = sum(c["layer_calls"] for c in render_fixes)
    written["types_ported"] = sum(c["type_ported"] for c in render_fixes)
    written["glyph_dir_links"] = len({d for c in render_fixes for d in c["glyph_dirs"]})
    written["legend_rows"] = sum(c["legend_rows"] for c in render_fixes)
    written["registry"] = 0
    for name in ("palettes.csv", "class_matrix.csv", "substitutions.csv", "ign_style_audit.csv", "dangling_refs.csv"):
        if copy_one(src / "registry" / name, ASSETS / "registry" / name):
            written["registry"] += 1
    index_csv = src / "standards/index.csv"
    if copy_one(index_csv, ASSETS / "registry" / "standards-index.csv"):
        written["registry"] += 1

    # ---- palettes ------------------------------------------------------- #
    palettes: dict[str, dict] = {}
    for row in read_csv(src / "registry/palettes.csv"):
        name = row.get("palette", "").strip()
        if not name:
            continue
        render = ASSETS / "render" / f"render_{name}.sh"
        palettes[name] = {
            **row,
            "ink_model_short": (row.get("ink_model", "") or "")[:60],
            "provenance_short": (row.get("provenance", "") or "")[:420],
            "rules": f"assets/colors/{name}.rules" if (ASSETS / "colors" / f"{name}.rules").is_file() else "",
            "hypsometry": f"assets/colors/{name}_hypsometry.rules"
            if (ASSETS / "colors" / f"{name}_hypsometry.rules").is_file()
            else "",
            "class_csv": f"assets/colors/{name}_class.csv" if (ASSETS / "colors" / f"{name}_class.csv").is_file() else "",
            "render": f"assets/render/render_{name}.sh" if render.is_file() else "",
            "layers": fixes_by_script.get(f"render_{name}", {}).get("layers", []),
            "usage": header_comment(render),
        }

    # ---- classes -------------------------------------------------------- #
    palette_names = sorted(palettes)
    details = class_details(ASSETS / "colors")
    classes = []
    for row in matrix:
        cls = row.get("cls", "").strip()
        if not cls:
            continue
        per = {}
        for p in palette_names:
            hexv, width, status = row.get(p, ""), row.get(f"{p}:width", ""), row.get(f"{p}:source", "")
            extra = details.get(p, {}).get(cls, {})
            if hexv or width or status or extra:
                per[p] = {
                    "hex": hexv or extra.get("ink_rgb", ""),
                    "width_pt": width or extra.get("width_pt", ""),
                    "status": status,
                    **extra,
                }
        classes.append(
            {
                "cls": cls,
                "geom": row.get("geom", ""),
                "group": row.get("group", ""),
                "name_fr": row.get("name_fr", ""),
                "name_en": row.get("name_en", ""),
                "refs": (row.get("refs", "") or "").split(),
                "ign_symbo": (row.get("ign_symbo_codes", "") or "").split(),
                "qty_rule": row.get("qty_rule", ""),
                "palettes": per,
            }
        )

    # ---- standards ------------------------------------------------------ #
    standards: dict[str, dict] = {}
    for row in read_csv(index_csv):
        code = row.get("code", "").strip()
        if not code:
            continue
        entry = {
            "code": code,
            "title": row.get("title", ""),
            "issuer": row.get("issuer", ""),
            "jurisdiction": row.get("jurisdiction", ""),
            "type": row.get("type", ""),
            "year": row.get("year", ""),
            "status": row.get("status", ""),
            "n_colours": row.get("n_colours", ""),
            "draw": row.get("draw", ""),
            "dossier": row.get("dossier", ""),
            "urls": [],
        }
        meta_dir = src / row.get("entry_dir", "")
        sources = meta_dir / "sources.json"
        if sources.is_file():
            try:
                entry["urls"] = json.loads(sources.read_text(encoding="utf-8")).get("urls", [])
            except (json.JSONDecodeError, OSError):
                pass
        entry["issuer_short"] = (entry["issuer"].split("(")[0].strip() or "")[:60]
        entry["type_short"] = (entry["type"] or "")[:40]
        entry["year_or_status"] = (entry.get("year") or entry.get("status") or "")[:48]
        entry["accessed"] = row.get("accessed", "")
        standards[code] = entry

    # ---- glyphs --------------------------------------------------------- #
    first_palette = min(palettes) if palettes else ""
    symbol_dir = ASSETS / "symbols" / f"mapstyle_{first_palette}"
    point_glyphs = sorted(f.name for f in symbol_dir.iterdir() if f.is_file()) if symbol_dir.is_dir() else []
    line_symbols = set()
    for f in (ASSETS / "colors").glob("*_class.csv"):
        for row in read_csv(f):
            if row.get("symbol_line"):
                line_symbols.add(row["symbol_line"].strip())
    sections = yaml_top_sections(ASSETS / "scheme" / "glyphs.yaml")
    glyphs = {
        "point": point_glyphs or sections.get("glyphs", []),
        "line_symbols": sorted(line_symbols) or sections.get("line_symbols", []),
        "patterns": sections.get("area_symbols", []),
        "yaml_sections": {k: v for k, v in sections.items()},
        "symbol_root": "assets/symbols",
    }

    # ---- r.colors validation ------------------------------------------------ #
    # nothing here should ship a rules file that r.colors refuses; when grass is on PATH every
    # .rules asset is applied to a scratch raster and the verdict is recorded per palette
    verdicts = validate_rules(sorted((ASSETS / "colors").glob("*.rules")))
    for p in palettes.values():
        for key in ("rules", "hypsometry"):
            if p.get(key):
                p[f"{key}_ok"] = verdicts.get(Path(p[key]).name, "unverified")
    if verdicts:
        written["rules_ok"] = sum(1 for v in verdicts.values() if v == "ok")
        written["rules_failed"] = {k: v for k, v in verdicts.items() if v != "ok"}
    render_check = check_render_scripts(ASSETS / "render", DATA / "modules.json")
    render_check["rules_failed"] = {k: v for k, v in verdicts.items() if v != "ok"}
    render_check["ingest"] = {
        "renamed": written["render_options_fixed"],
        "alpha_dropped": written["alpha_dropped"],
        "legend_symbol_dropped": written["legend_symbol_dropped"],
        "hypsometry_bands_converted": written["hypsometry_converted"],
        "units_ported": written["units_ported"],
        "glyphs_hidden": written["glyphs_hidden"],
        "layer_names_ported": written["layer_names_ported"],
        "types_ported": written["types_ported"],
        "glyph_dir_links": written["glyph_dir_links"],
        "legend_rows": written["legend_rows"],
        "comments_corrected": sum(c.get("comments_corrected", 0) for c in render_fixes),
        "glyph_files_repaired": written["glyphs_repaired"],
        "glyph_shapes": glyphs_fixed,
    }

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "palettes.md").write_text(build_palettes_md(palettes, render_check), encoding="utf-8")
    (OUT / "classes.md").write_text(build_classes_md(classes), encoding="utf-8")
    (OUT / "standards.md").write_text(build_standards_md(standards), encoding="utf-8")
    (OUT / "glyphs.md").write_text(build_glyphs_md(glyphs), encoding="utf-8")

    payload = {
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "source_report": str(src),
        "counts": {
            "palettes": len(palettes),
            "classes": len(classes),
            "standards": len(standards),
            "point_glyphs": len(point_glyphs),
        },
        "palettes": palettes,
        "classes": classes,
        "standards": standards,
        "glyphs": glyphs,
        "render_check": render_check,
        "synced": written,
    }
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "cartography.json").write_text(json.dumps(payload, indent=1), encoding="utf-8")
    print(
        f"cartography: {len(palettes)} palettes, {len(classes)} classes, {len(standards)} standards, "
        f"{len(point_glyphs)} glyphs -> {OUT} ({written}) in {time.time() - t0:.1f}s"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
