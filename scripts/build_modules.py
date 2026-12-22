#!/usr/bin/env python3
"""Dump the interface of every GRASS module to ``src/grassgis/data/modules.json``.

Run it inside a GRASS session (any project, even empty) so that the module
wrappers resolve their libraries::

    grass --tmp-project XY --exec python3 scripts/build_modules.py

Every executable in ``$GISBASE/bin``, ``$GISBASE/scripts`` and the installed
addon folders is asked for its ``--interface-description`` XML; the XML carries
the name, label, description, keywords, flags and parameters exactly as the
manual generator sees them. A module that does not answer is skipped.

Outputs:
  * ``src/grassgis/data/modules.json``  - machine-readable registry
  * ``corpus/modules/overview.md``      - compact per-family listing for agents

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "src" / "grassgis" / "data"


def candidates() -> dict[str, Path]:
    """Executable path per module name, from GISBASE and the addon folders."""
    gisbase = Path(os.environ["GISBASE"])
    out: dict[str, Path] = {}
    dirs = [gisbase / "bin", gisbase / "scripts"]
    for addon_base in ("/usr/lib/grass/addons", gisbase / "addons"):
        base = Path(addon_base)
        if base.is_dir():
            dirs += [base / "bin", base / "scripts", base]
    for d in dirs:
        if not d.is_dir():
            continue
        for f in d.iterdir():
            if f.is_file() and os.access(f, os.X_OK):
                out.setdefault(f.name, f)
    return out


def parse_xml(xml: str) -> dict | None:
    """One ``--interface-description`` answer into a flat dictionary."""
    try:
        root = ElementTree.fromstring(xml)
    except ElementTree.ParseError:
        return None
    if root.tag != "task":
        return None

    def text(node, tag):
        n = node.find(tag)
        return " ".join((n.text or "").split()) if n is not None and n.text else ""

    label, description = text(root, "label"), text(root, "description")
    if not label:  # some modules only carry <description>; the manual splits it later
        label = description.split(". ")[0].rstrip(".") if description else ""
    info = {
        "name": root.get("name", ""),
        "label": label,
        "description": description,
        "keywords": [k.strip() for k in text(root, "keywords").split(",") if k.strip()],
        "flags": [],
        "params": [],
    }
    for flag in root.iter("flag"):
        info["flags"].append(
            {
                "name": flag.get("name", ""),
                "label": text(flag, "label"),
                "description": text(flag, "description"),
                "guisection": text(flag, "guisection"),
            }
        )
    for param in root.iter("parameter"):
        keydesc = [k.text or "" for k in param.iter("item")]
        opt = param.find("default")
        opts = param.find("values")
        info["params"].append(
            {
                "name": param.get("name", ""),
                "type": param.get("type", ""),
                "required": param.get("required") == "yes",
                "multiple": param.get("multiple") == "yes",
                "keydesc": keydesc,
                "default": (opt.text or "").strip() if opt is not None else "",
                "options": [v.text or "" for v in opts.iter("value")] if opts is not None else [],
                "description": text(param, "description"),
                "prompt": (param.find("gisprompt").get("prompt") if param.find("gisprompt") is not None else ""),
                "guisection": text(param, "guisection"),
            }
        )
    return info


def family(name: str) -> str:
    """r.univar -> raster; db.login -> db; t.rast.what -> temporal."""
    head = name.split(".", 1)[0]
    return {
        "r": "raster",
        "r3": "raster3d",
        "v": "vector",
        "i": "imagery",
        "g": "general",
        "d": "display",
        "r.li": "raster",
        "t": "temporal",
        "db": "database",
        "ps": "postscript",
        "m": "miscellaneous",
        "wxgui": "gui",
        "x": "gui",
    }.get(head, head)


def main() -> int:
    t0 = time.time()
    mods = {}
    skipped = {}
    for name, path in sorted(candidates().items()):
        xml, why = "", ""
        for attempt in (1, 2):  # one retry: a module can fail transiently under load
            try:
                r = subprocess.run(
                    [str(path), "--interface-description"],
                    capture_output=True,
                    text=True,
                    timeout=30,
                    env={**os.environ, "GRASS_OVERWRITE": "1"},
                    check=False,
                )
            except (subprocess.TimeoutExpired, OSError) as exc:
                why = f"{type(exc).__name__}"
                continue
            xml = (r.stdout or "").strip()
            if r.returncode == 0 and xml.startswith("<?xml"):
                why = ""
                break
            why = f"rc={r.returncode} {(r.stderr or r.stdout or '')[:120]!r}"
            xml = ""
        if not xml:
            skipped[name] = why
            continue
        info = parse_xml(xml)
        if not info or not (info["label"] or info["description"]):
            skipped[name] = "no <label>/<description> in XML (task without interface description)"
            continue
        info["family"] = family(name)
        info["kind"] = "addon" if "addons" in str(path) else "core"
        info["manual"] = f"manuals/{name}.md" if (HERE / "corpus" / f"manuals/{name}.md").exists() else ""
        mods[name] = info

    DATA.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "grass_version": subprocess.run(
            ["grass", "--config", "version"], capture_output=True, text=True, check=False
        ).stdout.strip(),
        "count": len(mods),
        "skipped": dict(sorted(skipped.items())),
        "modules": mods,
    }
    (DATA / "modules.json").write_text(json.dumps(payload, indent=1, sort_keys=False), encoding="utf-8")

    # Compact human/agent-readable overview grouped by family.
    by_family: dict[str, list[str]] = {}
    for name, info in sorted(mods.items()):
        by_family.setdefault(info["family"], []).append(name)
    lines = [
        "# GRASS module overview",
        "",
        "Generated by scripts/build_modules.py from `--interface-description`",
        (
            f"of GRASS {payload['grass_version']}: {len(mods)} modules "
            f"({sum(1 for m in mods.values() if m['kind'] == 'addon')} addons installed)."
        ),
        "Full manuals: `corpus/manuals/<module>.md`. Structured data: `src/grassgis/data/modules.json`.",
        "",
    ]
    for fam in sorted(by_family):
        lines += [f"## {fam}", ""]
        for name in by_family[fam]:
            lines.append(f"- **{name}** - {mods[name]['label']}")
        lines.append("")
    out = HERE / "corpus" / "modules" / "overview.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"{len(mods)} modules -> {DATA / 'modules.json'} and {out} in {time.time() - t0:.1f}s")
    print(f"skipped {len(skipped)} non-module executables")
    for name, why in sorted(skipped.items())[:10]:
        print(f"  skipped {name}: {why}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
