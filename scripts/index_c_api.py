#!/usr/bin/env python3
"""Index the GRASS C API from the installed headers into Markdown + JSON.

Reads ``$GISBASE/include/grass/**/*.h`` (for example ``gis.h``, ``raster.h``,
``vector.h``, ``dbmi.h``, ``segment.h``) and records every function prototype
together with its doxygen ``\\brief`` and the file:line of the matching source
in the local ``$HOME/dev/grass`` checkout when it exists.

Usage: python3 scripts/index_c_api.py [GISBASE] [SOURCE_TREE]

Outputs:
  * ``corpus/api/c/<header>.md``  - readable index per header/library
  * ``src/grassgis/data/api_c.json`` - name -> prototype/brief/origin

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "src" / "grassgis" / "data"

# A prototype: type(s) + name(args); spanning up to 4 lines.
PROTO = re.compile(
    r"^(?P<sig>(?:GRASS_[A-Z0-9_]+\s+)?[A-Za-z_][\w \t\*]*?\b(?P<name>[A-Za-z_]\w*)\s*\([^;{]*?\))\s*;\s*$",
    re.MULTILINE | re.DOTALL,
)
BRIEF = re.compile(r"\\brief\s+([^\n*]+)")
FUNCTION_DEF = re.compile(r"^[A-Za-z_][\w \t\*]*?\b(?P<name>[A-Za-z_]\w*)\s*\([^;{]*?\)\s*\{", re.MULTILINE | re.DOTALL)


def header_label(path: Path) -> str:
    """gis.h -> lib/gis; vect/vector.h -> lib/vector."""
    rel = path.relative_to(path.parents[1]) if path.parent.name in {"defs", "dgl", "iostream", "vect"} else path.name
    s = str(rel)
    if s.startswith("vect/"):
        return "lib/vector"
    if s.startswith("iostream/"):
        return "lib/iostream"
    stem = path.stem
    mapping = {
        "gis": "lib/gis",
        "raster": "lib/raster",
        "raster3d": "lib/raster3d",
        "vector": "lib/vector",
        "imagery": "lib/imagery",
        "dbmi": "lib/db",
        "datetime": "lib/datetime",
        "gmath": "lib/gmath",
        "segment": "lib/segment",
        "rowio": "lib/rowio",
        "linkm": "lib/linkm",
        "stats": "lib/stats",
        "arraystats": "lib/arraystats",
        "cluster": "lib/cluster",
        "cdhc": "lib/cdhc",
        "manage": "lib/manage",
        "symbol": "lib/symbol",
        "cairo": "lib/cairo",
        "pngdriver": "lib/pngdriver",
        "psdriver": "lib/psdriver",
        "htmldriver": "lib/htmldriver",
        "cairodriver": "lib/cairodriver",
        "display": "lib/display",
        "driver": "lib/driver",
        "ogsf": "lib/ogsf",
        "nviz": "lib/nviz",
        "rst": "lib/rst",
        "lidar": "lib/lidar",
        "bitmap": "lib/bitmap",
        "btree": "lib/btree",
        "btree2": "lib/btree2",
        "rbtree": "lib/btree",
        "rtree": "lib/rtree",
        "la": "lib/linalg (lib/la)",
        "temporal": "lib/temporal",
        "ortholib": "lib/imagery (ortholib)",
        "shapefil": "lib/external (shapelib)",
        "gprojects": "lib/proj",
        "calc": "raster (r.mapcalc engine)",
    }
    return mapping.get(stem, stem)


def source_index(src: Path) -> dict[str, list[str]]:
    """name -> list of `~dev/grass/...:line` definition sites, regex-based."""
    out: dict[str, list[str]] = {}
    if not src.is_dir():
        return out
    for f in src.rglob("*.c"):
        try:
            text = f.read_text(errors="replace")
        except OSError:
            continue
        for m in re.finditer(r"^[A-Za-z_][\w\* \t]*?\b(\w+)\s*\([^;{]*?\)\s*\n?\{", text, re.MULTILINE):
            name = m.group(1)
            if name in {"if", "for", "while", "switch"}:
                continue
            line = text.count("\n", 0, m.start()) + 1
            out.setdefault(name, []).append(f"~/dev/{f.relative_to(src)}:{line}")
    return out


def main() -> int:
    t0 = time.time()
    gisbase = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("GISBASE", "/usr/local/grass86"))
    src = Path(sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser("~/dev/grass"))
    inc = gisbase / "include" / "grass"
    if not inc.is_dir():
        print(f"no headers under {inc}", file=sys.stderr)
        return 1

    defs = source_index(src / "lib") | source_index(src / "general")
    registry: dict[str, dict] = {}
    pages = HERE / "corpus" / "api" / "c"
    pages.mkdir(parents=True, exist_ok=True)

    headers = sorted(p for p in inc.rglob("*.h") if p.parent == inc or p.parent.name in {"defs", "dgl", "iostream", "vect"})
    per_header: dict[str, list[str]] = {}
    for h in headers:
        text = h.read_text(errors="replace")
        found = []
        for m in PROTO.finditer(text):
            name = m.group("name")
            if name.startswith("_") or name in registry:
                continue
            sig = " ".join(m.group("sig").split())
            before = text[max(0, m.start() - 400) : m.start()]
            bm = list(BRIEF.finditer(before))
            brief = bm[-1].group(1).strip() if bm else ""
            line = text.count("\n", 0, m.start()) + 1
            origin = f"$GISBASE/include/grass/{h.relative_to(inc)}:{line}"
            if name in defs:
                origin += f"  def: {', '.join(defs[name][:2])}"
            registry[name] = {"sig": sig, "brief": brief, "header": str(h.relative_to(inc)), "origin": origin}
            found.append(name)
        per_header[str(h.relative_to(inc))] = found

    for header, names in sorted(per_header.items()):
        if not names:
            continue
        page = header.replace("/", "_").replace(".h", "") + ".md"
        lines = [
            f"# {header_label(inc / header)} - `{header}`",
            "",
            f"{len(names)} documented prototypes. Header: `$GISBASE/include/grass/{header}`.",
            "",
        ]
        for name in sorted(names):
            e = registry[name]
            lines += [f"## {name}", "", "```c", e["sig"], "```", ""]
            if e["brief"]:
                lines += [e["brief"], ""]
            lines += [e["origin"], ""]
        (pages / page).write_text("\n".join(lines) + "\n", encoding="utf-8")

    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "api_c.json").write_text(json.dumps(registry, indent=1), encoding="utf-8")
    print(
        f"{len(registry)} prototypes in {len(per_header)} headers -> {pages} and {DATA / 'api_c.json'} in {time.time() - t0:.1f}s"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
