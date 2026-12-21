#!/usr/bin/env python3
"""Harvest every GRASS addon project found on this machine into the corpus.

Scans, in order:

1. ``$HOME/dev`` top-level folders whose name looks like a GRASS module
   (``i.hyper.import``, ``r3.to.mem``, ``t.crop.yield``, ...) - these are the
   user's own addon repositories, many of which are *not* published anywhere;
2. ``$HOME/dev/grass-addons/src`` - the OSGeo grass-addons mirror (online);
3. ``$HOME/dev/grass-addons-emit-radiance`` and ``$HOME/dev/grass-addons-*``
   siblings;
4. the installed addon folders (``/usr/lib/grass/addons``, ``$GISBASE/addons``).

A folder qualifies when it contains a GRASS module: a script carrying g.parser
directives (``# %module`` / legacy ``#%Module``) or a C source calling
``G_define_module``. For each module the description, keywords, flags and
options are parsed from the directives (or from the C struct assignments), the
converted manpage/README is included when present, and every source file is
mapped with file:line references to its ``def``/top-level functions.

Usage: python3 scripts/harvest_addons.py

Outputs:
  * ``corpus/addons/<module>.md``  - one page per module (docs + provenance)
  * ``corpus/addons/_overview.md`` - grouped by family, online vs local-only
  * ``src/grassgis/data/addons.json`` - machine-readable registry

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DATA = HERE / "src" / "grassgis" / "data"
DEV = Path(os.environ.get("GRASSGIS_DEV_ROOT", os.path.expanduser("~/dev")))

MODULE_NAME = re.compile(r"^[a-z][a-z0-9]*\.[a-z0-9][a-z0-9._-]*$")
SCRIPT_EXT = {".py", ".sh", ".pl"}
# g.parser directives: "# %module", "#%Module", "# % option G_OPT_R_MAP", ...
DIRECTIVE = re.compile(r"^#\s*%(\w+)?[ \t]*(.*)$", re.MULTILINE)
C_DEFINE = re.compile(r"\bG_define_(module|flag|option)\s*\(\s*\)")
C_ASSIGN = re.compile(r"->(\w+)\s*=\s*(?:_\()?\"([^\"]*)\"")
PY_DEF = re.compile(r"^def\s+(\w+)\s*\(", re.MULTILINE)


def dev_addon_dirs() -> list[tuple[Path, str]]:
    """(path, origin) for every addon-like project folder on this machine."""
    found: list[tuple[Path, str]] = []
    seen: set[Path] = set()

    def add(p: Path, origin: str) -> None:
        rp = p.resolve()
        if rp not in seen and p.is_dir():
            seen.add(rp)
            found.append((p, origin))

    # 1. the user's own repos: top level of ~/dev
    if DEV.is_dir():
        for p in sorted(DEV.iterdir()):
            if p.is_dir() and MODULE_NAME.match(p.name) and is_addon_dir(p):
                add(p, "local repo (not necessarily online)")

    # 2./3. grass-addons mirrors
    for mirror in sorted(DEV.glob("grass-addons*")):
        src = mirror / "src"
        for base in (src, mirror):
            if not base.is_dir():
                continue
            for fam in sorted(base.iterdir()):
                if not fam.is_dir() or fam.name in {"doc", "Fuzz", "include"}:
                    continue
                for mod in sorted(fam.iterdir()):
                    if mod.is_dir() and is_addon_dir(mod):
                        rel = f"{mirror.name}"
                        add(
                            mod,
                            f"{rel} mirror (online: github.com/OSGeo/grass-addons)"
                            if mirror.name == "grass-addons"
                            else f"{rel} (own GitHub repo)",
                        )

    # 4. installed addons
    for installed in (Path("/usr/lib/grass/addons"), Path(os.environ.get("GISBASE", "/usr/local/grass86")) / "addons"):
        if installed.is_dir():
            for p in sorted(installed.iterdir()):
                if p.is_dir() and MODULE_NAME.match(p.name):
                    add(p, f"installed here: {p}")
    return found


def is_addon_dir(p: Path) -> bool:
    """Folder holding at least one GRASS module (script directives or G_define_module)."""
    try:
        entries = list(p.rglob("*"))
    except OSError:
        return False
    for f in entries:
        if not f.is_file() or f.stat().st_size > 2_000_000:
            continue
        if f.suffix in SCRIPT_EXT or f.name in {p.name, p.name + ".py", p.name + ".sh"}:
            try:
                head = f.read_text(errors="replace")[:200_000]
            except OSError:
                continue
            if DIRECTIVE.search(head) or "grass.script" in head and "g.parser" in head or "gs.parser" in head:
                return True
        if f.suffix == ".c":
            try:
                head = f.read_text(errors="replace")[:200_000]
            except OSError:
                continue
            if "G_define_module" in head:
                return True
    return (p / "Makefile").exists() and ((p / (p.name + ".html")).exists() or (p / (p.name + ".md")).exists())


# --- g.parser directive parsing ------------------------------------------------


def parse_parser(text: str) -> dict:
    """Module metadata from `# %module / %flag / %option` blocks (any spacing)."""
    meta: dict = {"description": "", "label": "", "keywords": [], "flags": [], "options": []}
    cur: dict | None = None
    kind = ""
    for line in text.splitlines()[:4000]:
        m = DIRECTIVE.match(line)
        if not m:
            continue
        tag = (m.group(1) or "").lower()
        rest = m.group(2).strip()
        if tag in {"module", "description"} and not rest and not cur:
            kind, cur = "module", meta
            continue
        if tag == "end":
            kind, cur = "", None
            continue
        if tag == "flag":
            kind, cur = "flag", {}
            meta["flags"].append(cur)
            continue
        if tag in {"option", "standard", "gisprompt"} and tag == "option":
            kind, cur = "option", {}
            meta["options"].append(cur)
            continue
        if cur is None:
            continue
        key, _, val = rest.partition(":")
        key = key.strip().lower().replace(" ", "_")
        val = val.strip()
        if key in {"", "module"}:
            if not val:
                continue
            key = "description"
        if key in {"description", "desc"}:
            key = "description"
        if key == "label" and kind == "module":
            meta["label"] = val
        if key.startswith("key") and kind in {"flag", "option"}:
            cur["name"] = val
        elif key == "description" and kind == "module":
            meta["description"] = (meta["description"] + " " + val).strip()
        elif key == "keywords":
            meta["keywords"] = [k.strip() for k in val.split(",") if k.strip()]
        elif key == "letter" and kind == "flag":
            cur["name"] = val
        elif key == "type" and kind == "option":
            cur["type"] = val
        elif key == "required":
            cur["required"] = val
        elif key == "multiple":
            cur["multiple"] = val
        elif key == "options":
            cur["options"] = val
        elif key == "answer":
            cur["default"] = val
        elif key.startswith("gisprompt"):
            cur["prompt"] = val
        else:
            cur[key] = val
    meta["options"] = [o for o in meta["options"] if o.get("name")]
    meta["flags"] = [o for o in meta["flags"] if o.get("name")]
    return meta


def parse_c_module(text: str) -> dict:
    """Module metadata from C `G_define_module/flag/option` assignments."""
    meta: dict = {"description": "", "label": "", "keywords": [], "flags": [], "options": []}
    parts = re.split(r"\bG_define_(module|flag|option)\s*\(\s*\)", text)
    # parts: [preamble, kind, body, kind, body, ...]
    for i in range(1, len(parts) - 1, 2):
        kind, body = parts[i], parts[i + 1][:1500]
        fields = dict(C_ASSIGN.findall(body))
        if kind == "module":
            meta["label"] = fields.get("label", "")
            meta["description"] = fields.get("description", "")
            meta["keywords"] = [k.strip() for k in fields.get("keywords", "").split(",") if k.strip()]
        elif kind == "flag":
            meta["flags"].append(
                {k: fields[k] for k in ("key", "label", "description") if k in fields}
                | ({"name": fields["key"]} if "key" in fields else {})
            )
        else:
            opt = {
                k: fields[k]
                for k in ("key", "label", "description", "type", "required", "multiple", "options", "answer")
                if k in fields
            }
            if "key" in fields:
                opt["name"] = fields["key"]
            meta["options"].append(opt)
    meta["options"] = [o for o in meta["options"] if o.get("name")]
    meta["flags"] = [o for o in meta["flags"] if o.get("name")]
    return meta


def manpage_summary(text: str) -> tuple[str, list[str]]:
    """(one-line description, keywords) from NAME/KEYWORDS of a manpage (md or text)."""
    desc, keywords = "", []
    m = re.search(r"##\s*NAME\s*\n+(.{5,400}?)\n+#", text, re.DOTALL)
    if m:
        desc = " ".join(m.group(1).split()).lstrip("*").lstrip()
        desc = desc.split(" - ", 1)[-1] if " - " in desc[:40] else desc
    k = re.search(r"##\s*KEYWORDS\s*\n+(.{2,300}?)\n+#", text, re.DOTALL)
    if k:
        keywords = [w.strip(" .,[]*") for w in re.split(r",|\n", k.group(1)) if w.strip(" .,[]*")]
    return desc, keywords


def html_to_md(src: Path) -> str:
    try:
        r = subprocess.run(
            ["pandoc", "-f", "html", "-t", "gfm", "--wrap=none", str(src)],
            capture_output=True,
            text=True,
            timeout=60,
        )
        return r.stdout if r.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def source_map(path: Path) -> tuple[list[str], dict[str, list[str]]]:
    """(languages, {file: [function@line]}) for the addon sources."""
    langs: set[str] = set()
    funcs: dict[str, list[str]] = {}
    for f in sorted(path.rglob("*")):
        if not f.is_file() or f.stat().st_size > 2_000_000:
            continue
        if "__pycache__" in f.parts or f.suffix in {".png", ".jpg", ".pdf", ".zip", ".gz", ".tar", ".o", ".so"}:
            continue
        rel = f.relative_to(path)
        if f.suffix in SCRIPT_EXT:
            langs.add({".py": "python", ".sh": "shell", ".pl": "perl"}[f.suffix])
            text = f.read_text(errors="replace")
            for i, line in enumerate(text.splitlines(), 1):
                m = PY_DEF.match(line)
                if m:
                    funcs.setdefault(str(rel), []).append(f"{m.group(1)}@{i}")
        elif f.suffix in {".c", ".h", ".cpp"}:
            langs.add("c" if f.suffix != ".cpp" else "c++")
            text = f.read_text(errors="replace")
            for i, line in enumerate(text.splitlines(), 1):
                if re.match(r"^[A-Za-z_][\w\* \t]*\b\w+\s*\(.*\)\s*\{?\s*$", line) and ";" not in line.split("(", 1)[0]:
                    name = re.search(r"\b(\w+)\s*\(", line)
                    if name and name.group(1) not in {"if", "for", "while", "switch", "return"}:
                        funcs.setdefault(str(rel), []).append(f"{name.group(1)}@{i}")
        elif f.suffix == ".js":
            langs.add("javascript")
        elif f.name == "Makefile" or f.suffix == ".mk":
            langs.add("make")
    for k in funcs:
        funcs[k] = funcs[k][:40]
    return sorted(langs), funcs


def analyze(path: Path, origin: str) -> list[dict]:
    """One entry per module found in an addon folder."""
    entries = []
    try:
        files = [f for f in path.rglob("*") if f.is_file() and f.stat().st_size < 2_000_000]
    except OSError:
        return entries
    for f in files:
        if "__pycache__" in f.parts:
            continue
        meta = None
        lang = None
        if f.suffix in SCRIPT_EXT:
            text = f.read_text(errors="replace")
            if DIRECTIVE.search(text):
                meta = parse_parser(text)
                lang = {".py": "python", ".sh": "shell", ".pl": "perl"}[f.suffix]
        elif f.suffix == ".c":
            text = f.read_text(errors="replace")
            if "G_define_module" in text:
                meta = parse_c_module(text)
                lang = "c"
        if not meta:
            continue
        name = f.name
        for ext in (".py", ".sh", ".pl", ".c"):
            name = name[: -len(ext)] if name.endswith(ext) else name
        entries.append({"name": name or path.name, "meta": meta, "language": lang or "unknown", "main": str(f.relative_to(path))})
    # de-duplicate per module name, prefer richer metadata
    by_name: dict[str, dict] = {}
    for e in entries:
        cur = by_name.get(e["name"])
        if cur is None or len(e["meta"]["options"]) > len(cur["meta"]["options"]):
            by_name[e["name"]] = e
    return list(by_name.values())


def make_page(name: str, path: Path, origin: str, entry: dict, langs: list[str], funcs: dict[str, list[str]]) -> str:
    meta = entry["meta"]
    docs = [
        f
        for f in sorted(path.iterdir())
        if f.is_file() and f.name in {f"{name}.html", f"{name}.md", f"{name}.txt", "README.md", "README", "README.txt"}
    ]
    _, man_desc, man_kws = "", "", []
    body = ""
    for f in docs:
        if f.name.endswith(".html"):
            md = html_to_md(f)
        else:
            md = f.read_text(errors="replace")
        if not md:
            continue
        d, k = manpage_summary(md)
        if d and not man_desc:
            man_desc, man_kws = d, k
        if f.name in {f"{name}.html", f"{name}.md"}:
            body += f"\n<!-- source: {f.name} -->\n\n" + md.rstrip() + "\n"

    desc = meta["description"] or man_desc
    keywords = meta["keywords"] or man_kws
    lines = [
        f"# {name}",
        "",
        f"> **Provenance**: {origin} - `{path}`",
        f"> **Language**: {', '.join(langs) or entry['language']}. Entry point: `{entry['main']}`.",
        f"> **Status**: local source; {'also in grass-addons (online)' if 'grass-addons mirror' in origin else 'not necessarily published online'}.",
        "",
        desc or "(no description found in sources)",
        "",
    ]
    if keywords:
        lines += ["**Keywords**: " + ", ".join(keywords), ""]
    if meta.get("label") and meta["label"] != desc:
        lines += [f"**Label**: {meta['label']}", ""]
    std_opts = [o for o in meta["options"] if o.get("name")]
    std_flags = meta["flags"]
    if std_opts or std_flags:
        lines += ["## Interface (from parser directives / C definitions)", ""]
        if std_flags:
            lines += ["Flags:", ""]
            lines += [
                f"- `-{'-'.join([fl.get('name', '?')])}` {fl.get('description') or fl.get('label', '')}" for fl in std_flags
            ]
            lines.append("")
        if std_opts:
            lines += [
                "Options:",
                "",
                "| name | type | required | multiple | default | description |",
                "|---|---|---|---|---|---|",
            ]
            for o in std_opts:
                lines.append(
                    f"| {o.get('name', '')} | {o.get('type', '')} | {o.get('required', '')} | {o.get('multiple', '')} "
                    f"| {o.get('default') or o.get('answer', '')} | {(o.get('description') or o.get('label', '')).replace('|', '/')} |"
                )
            lines.append("")
    if funcs:
        lines += ["## Source map", ""]
        for fpath, fs in sorted(funcs.items()):
            lines.append(f"- `{fpath}`: " + ", ".join(f"`{s}`" for s in fs))
        lines.append("")
    if body:
        lines += ["## Documentation found in the project", body]
    return "\n".join(lines) + "\n"


def main() -> int:
    t0 = time.time()
    registry: dict[str, dict] = {}
    pages = HERE / "corpus" / "addons"
    pages.mkdir(parents=True, exist_ok=True)

    for path, origin in dev_addon_dirs():
        langs, funcs = source_map(path)
        for entry in analyze(path, origin):
            name = entry["name"]
            page = make_page(name, path, origin, entry, langs, funcs)
            (pages / f"{name}.md").write_text(page, encoding="utf-8")
            rec = registry.setdefault(name, {"name": name, "variants": []})
            rec["variants"].append(
                {
                    "path": str(path),
                    "origin": origin,
                    "language": entry["language"],
                    "languages": langs,
                    "main": entry["main"],
                    "summary": entry["meta"]["description"],
                    "keywords": entry["meta"]["keywords"],
                    "n_flags": len(entry["meta"]["flags"]),
                    "n_options": len(entry["meta"]["options"]),
                    "page": f"addons/{name}.md",
                }
            )

    local_only = {n for n, r in registry.items() if not any("grass-addons mirror" in v["origin"] for v in r["variants"])}
    payload = {
        "generated": time.strftime("%Y-%m-%d %H:%M:%S"),
        "dev_root": str(DEV),
        "count": len(registry),
        "local_only_count": len(local_only),
        "addons": dict(sorted(registry.items())),
    }
    DATA.mkdir(parents=True, exist_ok=True)
    (DATA / "addons.json").write_text(json.dumps(payload, indent=1), encoding="utf-8")

    fam: dict[str, list[str]] = {}
    for name in sorted(registry):
        fam.setdefault(name.split(".")[0], []).append(name)
    lines = [
        "# Addon overview (local harvest)",
        "",
        f"{len(registry)} addon modules harvested from `{DEV}` and installed folders; "
        f"{len(local_only)} of them are **local-only** (no grass-addons mirror on this machine, "
        "so treat their docs as the authoritative source).",
        "Details per module: `corpus/addons/<name>.md`; registry: `src/grassgis/data/addons.json`.",
        "",
    ]
    for head in sorted(fam):
        lines += [f"## family {head}", ""]
        for name in fam[head]:
            v = registry[name]["variants"][0]
            tag = "local-only" if name in local_only else "in grass-addons"
            summary = (v["summary"] or "").strip()[:120]
            lines.append(f"- **{name}** [{tag}] - {summary}")
        lines.append("")
    (pages / "_overview.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(f"{len(registry)} addon modules ({len(local_only)} local-only) -> {pages} in {time.time() - t0:.1f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
