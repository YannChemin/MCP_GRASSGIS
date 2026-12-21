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
import shutil
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "src" / "grassgis" / "data"
OUT = HERE / "corpus" / "cartography"
ASSETS = OUT / "assets"

DEFAULT_SOURCE = os.environ.get(
    "GRASSGIS_MAP_STYLES", str(Path.home() / "Documents/LaTex/Report/20261220_PERSO_Map_Styles_Standards_Display")
)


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
        if target.exists() and target.stat().st_size == f.stat().st_size and target.stat().st_mtime >= f.stat().st_mtime:
            continue
        shutil.copy2(f, target)
        n += 1
    return n


def copy_one(src: Path, dst: Path) -> bool:
    if not src.is_file():
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists() and dst.stat().st_size == src.stat().st_size:
        return False
    shutil.copy2(src, dst)
    return True


def read_csv(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    with path.open(encoding="utf-8", errors="replace") as fh:
        return list(csv.DictReader(fh))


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


def build_palettes_md(palettes: dict[str, dict]) -> str:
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
        "#    filtered on the class column - exactly what the generated render scripts do:",
        "SPEC=commune_style bash $GRASSGIS/corpus/cartography/assets/render/render_ign_classique.sh",
        "",
        "# 3. relief: the hypsometric ramp of the standard itself (empty below its lowest band)",
        "r.colors map=dem rules=$GRASSGIS/corpus/cartography/assets/colors/ign_classique_hypsometry.rules",
        "```",
        "",
        "> `$GRASSGIS` is this repository (`~/dev/MCP_GRASSGIS`). Inks are `R:G:B` - GRASS takes no hex.",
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
                lines.append(f"- `corpus/cartography/{p[key]}` - {label}")
        if p.get("usage"):
            lines += ["", "From the generated script's own header:", "", "```", p["usage"], "```"]
        lines.append("")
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


def build_glyphs_md(glyphs: dict, symbol_root: str) -> str:
    lines = [
        "# Point, line and area glyphs as GRASS symbols",
        "",
        "GRASS has no SVG support: a point sign is a text symbol file read by `d.vect icon=`, with the",
        "grammar `VERSION/BOX/COLOR/FCOLOR/POLYGON/RING/LINE/ARC/POINT` (`POINT`/`LINE` primitives only,",
        "no text and no runtime colour - the ink is baked in the file). These glyphs were drawn from the",
        "public description of each sign, one file per palette variant so the ink matches that standard.",
        "",
        "Install (GRASS looks in these two places only):",
        "",
        "```",
        "$GISBASE/etc/symbol/<group>/<name>     # system-wide, needs root",
        "<mapset>/symbol/<group>/<name>         # per mapset: the right place for these",
        "```",
        "",
        "```bash",
        f'mkdir -p "$MAPSET/symbol" && cp -r corpus/cartography/{symbol_root}/mapstyle_ign_classique "$MAPSET/symbol/mapstyle"',
        "d.vect map=pois icon=mapstyle/church size=2000        # size is in map units",
        "```",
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
            "usage": header_comment(render),
        }

    # ---- classes -------------------------------------------------------- #
    matrix = read_csv(src / "registry/class_matrix.csv")
    palette_names = sorted(palettes)
    classes = []
    for row in matrix:
        cls = row.get("cls", "").strip()
        if not cls:
            continue
        per = {}
        for p in palette_names:
            hexv, width, status = row.get(p, ""), row.get(f"{p}:width", ""), row.get(f"{p}:source", "")
            if hexv or width or status:
                per[p] = {"hex": hexv, "width_pt": width, "status": status}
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

    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "palettes.md").write_text(build_palettes_md(palettes), encoding="utf-8")
    (OUT / "classes.md").write_text(build_classes_md(classes), encoding="utf-8")
    (OUT / "standards.md").write_text(build_standards_md(standards), encoding="utf-8")
    (OUT / "glyphs.md").write_text(build_glyphs_md(glyphs, "assets/symbols"), encoding="utf-8")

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
