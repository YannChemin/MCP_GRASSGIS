#!/usr/bin/env python3
"""Harvest every GRASS addon project found on this machine into the corpus.

Scans, in order:

1. ``$HOME/dev`` top-level folders whose name looks like a GRASS module
   (``i.hyper.import``, ``r3.to.mem``, ``t.crop.yield``, ...) - these are the
   user's own addon repositories, many of which are *not* published anywhere;
2. ``$HOME/dev/grass-addons/src`` - the OSGeo grass-addons mirror (online);
3. ``$HOME/dev/grass-addons-emit-radiance`` and ``$HOME/dev/grass-addons-*``
   siblings;
4. the installed addon folders (``/usr/lib/grass/addons``, ``$GISBASE/addons``);
5. **nested addon folders** inside any repo on ``$HOME/dev`` (and inside any root in
   ``$GRASSGIS_ADDON_ROOTS``, ``os.pathsep``-separated): a folder whose Makefile carries
   a ``PGM = <module.name>`` line is that module's addon folder however deep it sits
   (``Planetary/planetary/p.caminfo``, ``grassAddonsIHyperDev/src/vector/v.civil``),
   up to 4 path parts below its repo root. The GRASS source tree (``$HOME/dev/grass``)
   and the ``grass-addons*`` mirrors are left to the rules above.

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
# Vendored or generated trees inside an addon folder: never a module source, and
# big enough to swallow the corpus (one local addon bundles a whole ANUGA venv).
SKIP_DIR_NAMES = {
    "site-packages",
    "node_modules",
    "bower_components",
    "__pycache__",
    ".git",
    ".hg",
    ".svn",
    ".cache",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    "htmlcov",
    "build",
    "dist",
}
SKIP_DIR_PREFIXES = (".venv", "venv", ".tox", ".virtualenv")
# the GRASS source trees on this machine: core modules, covered by corpus/manuals instead
SKIP_TOP_LEVEL = {"grass", "grass_latest_branch"}
CORE_TREE_MARKERS = (("lib", "gis"), ("raster",), ("display",), ("include",))
# a module folder may sit this many path parts below its repo root
# (grassAddonsIHyperDev/src/vector/v.civil is 3, Planetary/planetary/p.caminfo is 2)
NEST_MAX_PARTS = 4


def _skip_name(name: str) -> bool:
    """Vendored, generated or version-control directories: never module sources."""
    return name in SKIP_DIR_NAMES or name.startswith(SKIP_DIR_PREFIXES) or name.endswith(".egg-info")


def _is_grass_source_tree(root: Path) -> bool:
    """A GRASS core checkout (any name, any build system): its PGM Makefiles are core modules."""
    return all((root / Path(*parts)).is_dir() for parts in CORE_TREE_MARKERS)


def network_mounts() -> set[str]:
    """Mount points of network file systems, idle automounts included."""
    try:
        table = Path("/proc/self/mounts").read_text(encoding="utf-8")
    except OSError:
        return set()
    kinds = ("nfs", "cifs", "smb", "autofs", "fuse.sshfs")
    return {f[1] for f in (line.split() for line in table.splitlines()) if f[2].startswith(kinds)}


def leads_to_network(path: str, mounts: set[str]) -> bool:
    """True when ``path`` ends up on a network mount, found without touching that mount.

    Links are followed by hand: any ``stat`` through them waits for ever on a server that is off.
    """
    parts = os.path.abspath(path).split(os.sep)[:0:-1]
    here = os.sep
    for _ in range(400):  # a loop of links ends here
        if not parts:
            return False
        here = os.path.normpath(os.path.join(here, parts.pop()))
        if here in mounts:
            return True
        try:
            target = os.readlink(here)
        except OSError:
            continue
        parts += [p for p in target.split(os.sep)[::-1] if p]
        here = os.sep if os.path.isabs(target) else os.path.dirname(here)
    return True


def walk(root: Path):
    """``os.walk`` without the links that lead to a network mount, which it would ``stat``."""
    mounts = network_mounts()
    pending = [str(root)]
    while pending:
        here = pending.pop()
        dirnames, filenames = [], []
        try:
            entries = list(os.scandir(here))
        except OSError:
            continue
        for entry in entries:
            if entry.is_symlink() and leads_to_network(entry.path, mounts):
                continue
            (dirnames if entry.is_dir() else filenames).append(entry.name)
        yield here, dirnames, filenames
        pending += [p for p in (os.path.join(here, d) for d in reversed(dirnames)) if not os.path.islink(p)]


def iter_files(root: Path):
    """Files under ``root``, pruning vendored/build/venv trees instead of walking them."""

    for dirpath, dirnames, filenames in walk(root):
        dirnames[:] = sorted(d for d in dirnames if not _skip_name(d))
        for name in sorted(filenames):
            yield Path(dirpath) / name


def read_text(f: Path) -> str:
    """File contents, empty when unreadable (permissions, broken symlink)."""
    try:
        return f.read_text(errors="replace")
    except OSError:
        return ""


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

    # 1b. nested addon folders: a repo may hold whole module trees deeper down, named
    # by the PGM line of the folder's Makefile (Planetary's 68 p.* modules,
    # grassAddonsIHyperDev's src/<family>/<module>, ...). The repo roots the rules below
    # already own are skipped, as is anything deeper than NEST_MAX_PARTS.
    roots = [
        (p, f"{p.name}: nested folder (local repo (not necessarily online))", False)
        for p in sorted(DEV.iterdir())
        if p.is_dir()
        and p.name not in SKIP_TOP_LEVEL
        and not p.name.startswith("grass-addons")
        and not p.name.startswith("backup")
        and not _is_grass_source_tree(p)
    ]
    roots += [
        (
            Path(e).expanduser(),
            f"{Path(e).expanduser().name} via GRASSGIS_ADDON_ROOTS (local repo (not necessarily online))",
            True,
        )
        for e in os.environ.get("GRASSGIS_ADDON_ROOTS", "").split(os.pathsep)
        if e
    ]
    for root, origin, allow_root in roots:
        if not root.is_dir():
            continue
        for dirpath, dirnames, filenames in walk(root):
            here = Path(dirpath)
            depth = len(here.relative_to(root).parts)
            dirnames[:] = sorted(d for d in dirnames if not _skip_name(d)) if depth < NEST_MAX_PARTS else []
            if depth == 0 and not allow_root:
                continue
            if "Makefile" not in filenames:
                continue
            pgm = pgm_from_makefile(here)
            if pgm and MODULE_NAME.match(pgm) and is_addon_dir(here):
                add(here, origin)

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
    for f in iter_files(p):
        try:
            if f.stat().st_size > 2_000_000:
                continue
        except OSError:
            continue
        if f.suffix in SCRIPT_EXT or f.name in {p.name, p.name + ".py", p.name + ".sh"}:
            head = read_text(f)[:200_000]
            if DIRECTIVE.search(head) or "grass.script" in head and "g.parser" in head or "gs.parser" in head:
                return True
        elif f.suffix == ".c" and "G_define_module" in read_text(f)[:200_000]:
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
            check=False,  # returncode is inspected below; a missing manpage is normal
        )
        return r.stdout if r.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def source_map(path: Path) -> tuple[list[str], dict[str, list[str]]]:
    """(languages, {file: [function@line]}) for the addon sources."""
    langs: set[str] = set()
    funcs: dict[str, list[str]] = {}
    for f in sorted(iter_files(path)):
        if f.suffix in {".png", ".jpg", ".pdf", ".zip", ".gz", ".tar", ".o", ".so"}:
            continue
        try:
            if f.stat().st_size > 2_000_000:
                continue
        except OSError:
            continue
        rel = f.relative_to(path)
        if f.suffix in SCRIPT_EXT:
            langs.add({".py": "python", ".sh": "shell", ".pl": "perl"}[f.suffix])
            text = read_text(f)
            for i, line in enumerate(text.splitlines(), 1):
                m = PY_DEF.match(line)
                if m:
                    funcs.setdefault(str(rel), []).append(f"{m.group(1)}@{i}")
        elif f.suffix in {".c", ".h", ".cpp"}:
            langs.add("c" if f.suffix != ".cpp" else "c++")
            text = read_text(f)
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


GENERIC_STEMS = {"main", "module", "script", "run", "app", "cli", "entrypoint"}


def pgm_from_makefile(directory: Path) -> str:
    """The ``PGM`` of a GRASS Makefile: the authoritative module name of that folder."""
    mk = directory / "Makefile"
    if not mk.is_file():
        return ""
    m = re.search(r"^\s*PGM\s*[:?]?=\s*([\w.-]+)", read_text(mk), re.MULTILINE)
    return m.group(1) if m else ""


def module_name(f: Path, folder: Path) -> str:
    """Module name for a source file: its stem, or the folder/``PGM`` name when the stem is generic.

    C addons are usually one module per folder with the source called ``main.c``, so naming
    pages by file stem collapses every such addon into one page called ``main``.
    """
    stem = f.name
    for ext in (".py", ".sh", ".pl", ".c"):
        stem = stem.removesuffix(ext)
    if stem not in GENERIC_STEMS:
        return stem
    return pgm_from_makefile(f.parent) or (folder.name if MODULE_NAME.match(folder.name) else stem)


def analyze(path: Path, origin: str) -> list[dict]:
    """One entry per module found in an addon folder."""
    entries = []
    for f in iter_files(path):
        try:
            if f.stat().st_size >= 2_000_000:
                continue
        except OSError:
            continue
        meta = None
        lang = None
        if f.suffix in SCRIPT_EXT:
            text = read_text(f)
            if DIRECTIVE.search(text):
                meta = parse_parser(text)
                lang = {".py": "python", ".sh": "shell", ".pl": "perl"}[f.suffix]
        elif f.suffix == ".c":
            text = read_text(f)
            if "G_define_module" in text:
                meta = parse_c_module(text)
                lang = "c"
        if not meta:
            continue
        name = module_name(f, path)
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

    # prune pages the harvest no longer produces (renamed or dropped modules), so the
    # section cannot accumulate stale pages between runs
    keep = {f"{name}.md" for name in registry} | {"_overview.md"}
    stale = [f for f in sorted(pages.glob("*.md")) if f.name not in keep]
    for f in stale:
        f.unlink()

    fam: dict[str, list[str]] = {}
    for name in sorted(registry):
        fam.setdefault(name.split(".")[0], []).append(name)
    lines = [
        "# Addon overview (local harvest)",
        "",
        (
            f"{len(registry)} addon modules harvested from `{DEV}` and installed folders; "
            f"{len(local_only)} of them are **local-only** (no grass-addons mirror on this machine, "
            "so treat their docs as the authoritative source)."
        ),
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

    print(
        f"{len(registry)} addon modules ({len(local_only)} local-only) -> {pages}"
        f"{f', pruned {len(stale)} stale pages' if stale else ''} in {time.time() - t0:.1f}s"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
