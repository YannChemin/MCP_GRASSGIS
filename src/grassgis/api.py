"""High-level operations shared by the MCP server and the CLI.

Every function is read-only and returns compact Markdown (cards, tables,
excerpts) sized for LLM context windows; ``max_chars`` bounds each answer.

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import re

from . import config, corpus, registry
from .util import abstract_of, truncate


# --------------------------------------------------------------------------- #


def search(query: str, section: str = "", limit: int = 10, max_chars: int = 12000) -> str:
    """Full-text search over manuals, addons, API pages, recipes and notes."""
    limit = max(1, min(limit, 25))
    hits = corpus.search(query, section=section, limit=limit)
    if not hits:
        known = corpus.pages()
        return (
            f"No corpus hit for {query!r}"
            + (f" in section {section!r}." if section else ".")
            + (f" Sections: {', '.join(sorted({p.split('/')[0] for p in known if '/' in p}))}.")
        )
    lines = [f"# {len(hits)} hits for {query!r}" + (f" in {section}" if section else ""), ""]
    for h in hits:
        snippet = " ".join(h["snippet"].split())
        lines += [f"- **{h['path']}** ({h['section']})", f"  {snippet}"]
    return truncate("\n".join(lines), max_chars)


def manual(module: str, mode: str = "card", max_chars: int = 12000) -> str:
    """One module. mode: card (default), usage, examples, fields or full."""
    name = module.strip()
    mods = registry.modules()
    info = mods.get(name)
    page = ""
    for candidate in (f"manuals/{name}.md", f"addons/{name}.md"):
        page = corpus.read(candidate)
        if page:
            page_path = candidate
            break
    if not info and not page:
        near = [m for m in list(mods) + list(registry.addons()) if name in m][:8]
        hint = f" Did you mean: {', '.join(near)}?" if near else ""
        hint += f" Use grass_modules(query={name!r}) to search all modules."
        return f"No module {name!r} in the corpus.{hint}"

    if mode == "full":
        if not page:
            return f"{name}: no manual page in the corpus (built from {config.CORPUS})."
        return truncate("<!-- " + page_path + " -->\n" + page, max_chars)

    parts = [f"# {name}"]
    if info:
        if info.get("label"):
            parts += ["", info["label"]]
        if info.get("description") and info["description"] != info.get("label"):
            parts += ["", info["description"]]
        if info.get("keywords"):
            parts += ["", "**Keywords**: " + ", ".join(info["keywords"])]
    variants = registry.addons().get(name, {}).get("variants")
    if variants:
        v = variants[0]
        parts += ["", f"> addon from `{v['path']}` ({v['origin']})"]
    if mode == "usage":
        for line in page.splitlines() if page else []:
            if (
                line.strip().startswith("**")
                and "SYNOPSIS" not in line
                and not any(
                    s in line for s in ("NAME", "KEYWORDS", "DESCRIPTION", "NOTES", "EXAMPLES", "SEE ALSO", "AUTHORS", "SOURCE")
                )
            ):
                pass
        sec = _section(page, "SYNOPSIS")
        return truncate("\n".join(parts) + "\n\n" + (sec or "(no synopsis in corpus)"), max_chars)
    if mode == "examples":
        sec = _section(page, "EXAMPLES")
        return truncate("\n".join(parts) + "\n\n" + (sec or "(no examples in corpus page)"), max_chars)
    if mode == "fields" and not info:
        mode = "card"
    if info:
        rows = ["", "## Flags", ""]
        for fl in info["flags"]:
            if fl["name"] in {"help", "overwrite", "quiet", "verbose", "ui"}:
                continue
            label, desc = fl.get("label") or "", fl.get("description") or ""
            tail = f" ({desc})" if desc and desc != label else ""
            rows.append(f"- `-{fl['name']}` {label or desc}{tail}")
        rows += [
            "",
            "## Parameters",
            "",
            "| name | type | req | multi | default | options | description |",
            "|---|---|---|---|---|---|---|",
        ]
        for p in info["params"]:
            rows.append(
                f"| **{p['name']}** | {p['type']} | {'y' if p['required'] else ''} | {'y' if p['multiple'] else ''} "
                f"| {p['default'] or ''} | {','.join(p['options'][:8])} | {(p['description'] or '')[:160]} |"
            )
        parts += rows
    if page and mode == "card":
        sec = _section(page, "NOTES") or _section(page, "SEE ALSO")
        if sec:
            parts += ["", "## Notes", "", truncate(sec, 2000)]
        parts += ["", f"Full manual: `corpus/{page_path}` (mode='full')."]
    return truncate("\n".join(parts), max_chars)


def _section(md: str, name: str) -> str:
    """Text of an `## NAME` section (until the next `##`), or ''."""
    if not md:
        return ""
    pattern = re.compile(rf"^#{{1,4}}\s*{re.escape(name)}\s*$", re.MULTILINE | re.IGNORECASE)
    m = pattern.search(md)
    if not m:
        return ""
    rest = md[m.end() :]
    nxt = re.search(r"^#{1,4}\s+\S", rest, re.MULTILINE)
    return rest[: nxt.start()].strip("\n") if nxt else rest.strip("\n")


def modules_match(query: str = "", family: str = "", keyword: str = "", kind: str = "", limit: int = 40) -> str:
    """List modules matching name/label words, family and/or keyword."""
    limit = max(1, min(limit, 200))
    mods = registry.modules()
    addons = registry.addons()
    q = query.lower().strip()
    rows = []
    for name, info in sorted(mods.items()):
        if family and family.lower() not in (info.get("family", ""), name.split(".")[0]):
            continue
        if keyword and keyword.lower() not in [k.lower() for k in info.get("keywords", [])]:
            continue
        if kind and kind != info.get("kind"):
            continue
        hay = f"{name} {info.get('label', '')}".lower()
        if q and not all(tok in hay for tok in q.split()):
            continue
        rows.append((name, info.get("label", ""), info.get("kind", "")))
    out_addrs = [n for n in addons if q and q in n.lower() and n not in mods]
    lines = [f"# {len(rows)} modules" + (f" matching {query!r}" if query else ""), ""]
    for name, label, kind_ in rows[:limit]:
        tag = "" if kind_ == "core" else " (addon)"
        lines.append(f"- **{name}**{tag} - {label}")
    if len(rows) > limit:
        lines.append(f"... {len(rows) - limit} more (raise limit)")
    if out_addrs:
        lines += ["", "Local addons (harvested, see grass_addon): ", ""]
        lines += [f"- **{n}**" for n in out_addrs[:10]]
    if not rows and not out_addrs:
        lines.append(f"Nothing matches. Families: {', '.join(sorted({i.get('family', '') for i in mods.values()}))}")
    return truncate("\n".join(lines))


def addons_list(query: str = "", local_only: bool = False, limit: int = 80) -> str:
    """Harvested addon projects: GRASS extensions in ~/dev and mirrors."""
    limit = max(1, min(limit, 300))
    addons = registry.addons()
    q = query.lower().strip()
    rows = []
    for name, rec in sorted(addons.items()):
        v = rec["variants"][0]
        is_local_only = not any("grass-addons mirror" in x["origin"] for x in rec["variants"])
        if local_only and not is_local_only:
            continue
        hay = f"{name} {v.get('summary', '')} {' '.join(v.get('keywords', []))}".lower()
        if q and not all(tok in hay for tok in q.split()):
            continue
        rows.append((name, v, is_local_only, len(rec["variants"])))
    lines = [
        f"# {len(rows)} addons" + (f" matching {query!r}" if query else "") + (" (local-only)" if local_only else ""),
        "",
        f"Registry: {len(addons)} modules harvested from `{registry.addons_meta().get('dev_root', config.DEV_ROOT)}`.",
        "",
    ]
    for name, v, is_lo, nvar in rows[:limit]:
        tag = "local-only" if is_lo else "in grass-addons"
        vars_ = f", {nvar} copies" if nvar > 1 else ""
        lines.append(f"- **{name}** [{tag}{vars_}] {', '.join(v.get('languages', []))} - {(v.get('summary') or '')[:140]}")
    if len(rows) > limit:
        lines.append(f"... {len(rows) - limit} more (raise limit)")
    return truncate("\n".join(lines))


def addon(name: str, max_chars: int = 12000) -> str:
    """One harvested addon: provenance, interface, source map and local docs."""
    rec = registry.addons().get(name)
    page = corpus.read(f"addons/{name}.md")
    if not rec and not page:
        near = [n for n in registry.addons() if name.split(".")[0] == n.split(".")[0]][:12]
        hint = f" Related addons: {', '.join(near)}." if near else ""
        return f"No harvested addon {name!r}.{hint} See grass_addons() for the full list."
    out = []
    if rec:
        out.append(f"# {name}")
        for v in rec["variants"]:
            out += [
                "",
                f"- `{v['path']}` - {v['origin']}",
                f"  entry `{v['main']}` ({v['language']}), {v['n_flags']} flags, {v['n_options']} options",
            ]
        out += ["", f"Page: `corpus/addons/{name}.md`"]
    if page:
        out += ["", truncate(page, max_chars)]
    return truncate("\n".join(out), max_chars)


def api_lookup(symbol: str, limit: int = 15) -> str:
    """Python or C API symbol lookup (exact first, then substring)."""
    sym = symbol.strip()
    out = []
    # Python
    for pkg, syms in registry.api_python().items():
        for name, rec in syms.items():
            if name == "__error__":
                continue
            if name == sym or sym.lower() in f"{pkg}.{name}".lower():
                sig = rec.get("signature", "")
                summary = rec.get("summary", "")
                origin = rec.get("origin", "")
                if rec.get("kind") == "class":
                    head = f"class **{pkg}.{name}**{sig}"
                    out.append((0 if name == sym else 1, f"{head}\n{summary}\nSource: {origin}"))
                else:
                    head = f"`{pkg}.{name}{sig}`"
                    out.append((0 if name == sym else 1, f"{head}\n{summary}\nSource: {origin}"))
                if rec.get("doc"):
                    out[-1] = (out[-1][0], out[-1][1] + "\n" + truncate(rec["doc"], 800))
    # C
    for name, rec in registry.api_c().items():
        if name == sym or sym.lower() in name.lower():
            out.append((0 if name == sym else 1, f"```c\n{rec['sig']}\n```\n{rec['brief']}\n{rec['origin']}"))
    out.sort(key=lambda x: x[0])
    # drop a doc opening that only repeats the summary line (python entries:
    # head, summary, "Source: ...", doc...; C entries never match the test)
    cleaned = []
    for rank, text in out:
        lines = text.split("\n")
        if (
            len(lines) > 3
            and lines[1].strip()
            and not lines[1].startswith("```")
            and lines[3].lstrip().startswith(lines[1].strip()[:40])
        ):
            del lines[3]
        cleaned.append((rank, "\n".join(lines)))
    out = cleaned
    if not out:
        return f"No API symbol matching {symbol!r} (Python: {sum(len(v) for v in registry.api_python().values())} symbols, C: {len(registry.api_c())})."
    return truncate(f"# {symbol}\n\n" + "\n---\n".join(t for _, t in out[:limit]), 16000)


def topics(section: str = "") -> str:
    """Index of curated pages (languages, architecture, recipes, modules overview)."""
    wanted = [section] if section else ["languages", "architecture", "recipes", "modules", "api", "addons"]
    lines = ["# Corpus sections", ""]
    for sec in wanted:
        pages = corpus.pages(sec)
        lines += [f"## {sec} ({len(pages)} pages)", ""]
        for p in pages:
            md = corpus.read(p)
            lines.append(f"- **{p}** - {abstract_of(md) or '(index page)'}")
        lines.append("")
    return truncate("\n".join(lines))


def topic(name: str, max_chars: int = 24000) -> str:
    """A corpus page: curated note, recipe, API page or generated overview.

    *name* is the path relative to ``corpus/`` (see grass_topics) or a bare
    page title such as ``python-scripting`` or ``r.mapcalc``.
    """
    cands = [name]
    for sec in config.SECTIONS:
        cands += [f"{sec}/{name}", f"{sec}/{name}.md"]
    cands += [f"{name}.md"]
    for c in cands:
        md = corpus.read(c)
        if md:
            return truncate(f"<!-- corpus/{c} -->\n" + md, max_chars)
    return (
        f"No corpus page {name!r}. Use grass_topics() for the curated list or "
        "grass_search() to find content across all 3 000+ pages."
    )


def env_info() -> str:
    """What is installed and where the corpus comes from."""
    meta_m = registry.modules_meta()
    meta_a = registry.addons_meta()
    lines = [config.env_summary(), ""]
    if meta_m:
        lines += [
            f"modules registry: {meta_m.get('count', '?')} modules (GRASS {meta_m.get('grass_version', '?')}), generated {meta_m.get('generated', '?')}",
            f"addons registry: {meta_a.get('count', '?')} modules ({meta_a.get('local_only_count', '?')} local-only)",
            f"corpus pages: {len(corpus.pages())} (manuals: {len(corpus.pages('manuals'))})",
        ]
    return "\n".join(lines)
