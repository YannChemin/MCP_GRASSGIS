#!/usr/bin/env python3
"""Dump the GRASS Python API to Markdown pages and a JSON registry.

Run it inside a GRASS session so that ``import grass`` works::

    grass --tmp-project XY --exec python3 scripts/dump_python_api.py

Walks grass.script, grass.pygrass, grass.temporal, grass.jupyter, grass.grassdb,
grass.imaging, grass.semantic_label, grass.benchmark, grass.tools, grass.utils
and grass.exceptions, and records each public function, class, method and
constant with its signature, summary line and (shortened) docstring.

Outputs:
  * ``corpus/api/python/<package>.md``    - readable reference pages
  * ``src/grassgis/data/api_python.json`` - symbol -> signature/summary/file

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import importlib
import inspect
import json
import os
import sys
import time
import types
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "src" / "grassgis" / "data"

# dotted root -> page name
PACKAGES = {
    "grass.script": "grass.script",
    "grass.script.core": "grass.script.core",
    "grass.script.raster": "grass.script.raster",
    "grass.script.raster3d": "grass.script.raster3d",
    "grass.script.vector": "grass.script.vector",
    "grass.script.db": "grass.script.db",
    "grass.script.temporal": "grass.script.temporal",
    "grass.script.transformation": "grass.script.transformation",
    "grass.script.task": "grass.script.task",
    "grass.script.utils": "grass.script.utils",
    "grass.exceptions": "grass.exceptions",
    "grass.grassdb": "grass.grassdb",
    "grass.imaging": "grass.imaging",
    "grass.jupyter": "grass.jupyter",
    "grass.semantic_label": "grass.semantic_label",
    "grass.benchmark": "grass.benchmark",
    "grass.tools": "grass.tools",
    "grass.utils": "grass.utils",
    "grass.pygrass": "grass.pygrass",
    "grass.pygrass.modules": "grass.pygrass.modules",
    "grass.pygrass.raster": "grass.pygrass.raster",
    "grass.pygrass.raster3d": "grass.pygrass.raster3d",
    "grass.pygrass.vector": "grass.pygrass.vector",
    "grass.pygrass.db": "grass.pygrass.db",
    "grass.pygrass.gis": "grass.pygrass.gis",
    "grass.pygrass.utils": "grass.pygrass.utils",
    "grass.temporal": "grass.temporal",
    "grass.temporal.abstract_space_time_dataset": "grass.temporal.abstract_space_time_dataset",
    "grass.temporal.core": "grass.temporal.core",
    "grass.temporal.register": "grass.temporal.register",
    "grass.temporal.space_time_datasets": "grass.temporal.space_time_datasets",
    "grass.temporal.temporal_algebra": "grass.temporal.temporal_algebra",
    "grass.temporal.temporal_raster_algebra": "grass.temporal.temporal_raster_algebra",
    "grass.temporal.datetime_math": "grass.temporal.datetime_math",
}

DOC_LIMIT = 1200


def _origin(obj) -> str:
    try:
        f = inspect.getsourcefile(obj)
        if not f:
            return ""
        line = inspect.getsourcelines(obj)[1]
        home = os.path.expanduser("~")
        rel = os.path.relpath(f, home)
        base = f"~/{rel}" if not rel.startswith("..") else f
        return f"{base}:{line}"
    except (TypeError, OSError):
        return ""


def _doc(obj) -> str:
    doc = inspect.getdoc(obj) or ""
    doc = doc.strip()
    if len(doc) > DOC_LIMIT:
        doc = doc[:DOC_LIMIT].rsplit("\n", 1)[0] + "\n..."
    return doc


def _summary(obj) -> str:
    doc = inspect.getdoc(obj) or ""
    return doc.strip().splitlines()[0] if doc.strip() else ""


def _signature(obj) -> str:
    try:
        return str(inspect.signature(obj))
    except (ValueError, TypeError):
        return "(...)"


def collect(dotted: str) -> dict:
    """Public symbols of one module, keyed by symbol name."""
    try:
        mod = importlib.import_module(dotted)
    except Exception as exc:  # noqa: BLE001 - a missing module must not stop the dump (importing runs arbitrary module code)
        return {"__error__": f"{type(exc).__name__}: {exc}"}
    out: dict[str, dict] = {}
    for name, obj in vars(mod).items():
        if name.startswith("_"):
            continue
        owner = getattr(obj, "__module__", None)
        if owner and owner != dotted and dotted not in owner:
            continue  # re-export: skip, it is documented on its own page
        if inspect.isfunction(obj) or inspect.isbuiltin(obj):
            out[name] = {
                "kind": "function",
                "signature": _signature(obj),
                "summary": _summary(obj),
                "doc": _doc(obj),
                "origin": _origin(obj),
            }
        elif inspect.isclass(obj):
            csig = _signature(obj.__init__).replace("(self, ", "(").replace("(self)", "()")
            cls = {
                "kind": "class",
                "signature": csig,
                "summary": _summary(obj),
                "doc": _doc(obj),
                "origin": _origin(obj),
                "attrs": [],
                "methods": {},
            }
            for aname, aobj in vars(obj).items():
                if aname.startswith("__"):
                    continue
                if inspect.isfunction(aobj) or isinstance(aobj, property):
                    cls["methods"][aname] = {
                        "signature": _signature(aobj) if not isinstance(aobj, property) else "(property)",
                        "summary": _summary(aobj) if not isinstance(aobj, property) else "property",
                    }
            out[name] = cls
        elif isinstance(obj, types.ModuleType):
            continue
        elif inspect.isdatadescriptor(obj) or isinstance(obj, (int, float, str, tuple)):
            out[name] = {"kind": "constant", "value": repr(obj)[:120], "summary": "", "doc": ""}
    return out


def main() -> int:
    t0 = time.time()
    registry: dict[str, dict] = {}
    pages = HERE / "corpus" / "api" / "python"
    pages.mkdir(parents=True, exist_ok=True)
    for dotted, page in PACKAGES.items():
        syms = collect(dotted)
        registry[dotted] = syms
        lines = [
            f"# {dotted}",
            "",
            f"See the source under the GRASS Python prefix (`etc/python/{dotted.replace('.', '/')}/`).",
            "",
        ]
        for name in sorted(k for k in syms if k != "__error__"):
            s = syms[name]
            if s["kind"] == "function":
                lines += [f"## {name}{s['signature']}", "", s["summary"] or "(no docstring)", ""]
                if s.get("origin"):
                    lines += [f"Source: `{s['origin']}`", ""]
            elif s["kind"] == "class":
                lines += [f"class **{name}**{s['signature']}", "", s["summary"] or "(no docstring)", ""]
                if s.get("origin"):
                    lines += [f"Source: `{s['origin']}`", ""]
                for mname, m in sorted(s["methods"].items()):
                    lines.append(f"- **{mname}**{m['signature']} - {m['summary']}")
                lines.append("")
            else:
                lines += [f"- **{name}** = `{s.get('value', '')}` {s['summary']}", ""]
        if "__error__" in syms:
            lines += [f"Import failed: {syms['__error__']}", ""]
        (pages / f"{page}.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "api_python.json").write_text(json.dumps(registry, indent=1), encoding="utf-8")
    nsym = sum(len([k for k in v if k != "__error__"]) for v in registry.values())
    print(f"{nsym} symbols in {len(PACKAGES)} packages -> {pages} and {DATA / 'api_python.json'} in {time.time() - t0:.1f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
