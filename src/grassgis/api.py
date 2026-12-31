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


# --------------------------------------------------------------------------- #


_MAPSTYLE_LIMIT = 20

_STYLE_LIMITS = (
    (
        "**dashes**: `d.vect` has no dash option - the script draws a map of dashes cut at paper size"
        " (`<class>__d...`), and nothing for a dashed class when that map is missing;"
    ),
    "**casings**: no line offset - draw the same geometry twice, wide+light first, narrow+dark on top;",
    "**fill patterns/hatching**: no fill patterns - the script draws them from maps too (`__p`, `__h`);",
    "**vector transparency**: `d.vect` has no alpha - the script blends images with `g.pnmcomp`;",
    (
        "**units**: `width=` and `label_size=` are device pixels while standards state pt at print scale"
        " (`px = pt x DPI / 72`) - see `cartography/grass-styling.md`."
    ),
)


def mapstyle(query: str = "", palette: str = "", cls: str = "", standard: str = "", max_chars: int = 16000) -> str:
    """Cartographic style lookup: palettes, per-class inks, standards, GRASS rendering.

    *palette*: compiled style name (``ign_classique``) or standard code -> the ink model,
    coverage, contrast, provenance and the exact paths of its ``r.colors`` rules, class table
    and ``d.vect`` render script, each with the build-time check verdict.
    *cls*: a class code from the 149-class scheme (``road.motorway``) -> ink, fill, width, dash,
    casing and glyph in every palette that styles it, plus the calls that draw it.
    *standard*: a standard code or words from its title -> issuer, year, status, sources.
    *query*: free text, searched across all three (falls back to a corpus search).
    """
    reg = registry.cartography()
    if not reg:
        return (
            "No cartography registry. Run `grassgis build cartography` (needs the map-styles "
            "report; set GRASSGIS_MAP_STYLES if it is not in ~/Documents/LaTex/Report)."
        )
    palettes = reg.get("palettes") or {}
    classes = reg.get("classes") or []
    standards = reg.get("standards") or {}
    if palette:
        return truncate(_mapstyle_palette(palette, palettes), max_chars)
    if cls:
        return truncate(_mapstyle_class(cls, classes, palettes), max_chars)
    if standard:
        return truncate(_mapstyle_standard(standard, standards), max_chars)
    if query:
        return truncate(_mapstyle_find(query, palettes, classes, standards), max_chars)

    lines = [
        f"# Compiled map styles ({len(palettes)} palettes, {len(classes)} classes, {len(standards)} standards)",
        "",
        f"From {reg.get('source_report', 'the map-styles report')}, ingested {reg.get('generated', '?')}.",
        "",
        "| palette | standard | coverage | inks | inks<3:1 | hypsometry | rules load |",
        "|---|---|---|---|---|---|---|",
    ]
    for name, p in sorted(palettes.items()):
        lines.append(
            f"| **{name}** | {p.get('standard', '')} | {p.get('coverage_pct', '')}% | {p.get('distinct_inks', '')} "
            f"| {p.get('inks_below_3:1', '')} | {p.get('lowest_hypsometric_band_m') or '-'} m "
            f"| {p.get('rules_ok') or p.get('hypsometry_ok') or 'unverified'} |"
        )
    check = reg.get("render_check") or {}
    if check.get("calls"):
        lines += [
            "",
            "Render scripts checked against this build: "
            + ", ".join(f"{n} `{m}` calls" for m, n in sorted(check["calls"].items()))
            + ("; no unknown options." if not check.get("unknown") else f"; unknown: {check['unknown']}"),
        ]
    lines += [
        "",
        "Ask for one palette (`grass_mapstyle(palette='ign_classique')`), a class",
        "(`grass_mapstyle(cls='road.motorway')`), a standard (`grass_mapstyle(standard='ATKIS')`)",
        "or words (`grass_mapstyle(query='hypsometric')`). How to express any of it in GRASS:",
        "`grass_topic('cartography/grass-styling')`.",
    ]
    return truncate("\n".join(lines), max_chars)


def _unnamed_classes(palette: dict) -> str:
    """Say what happens to the classes a standard does not name: a stand-in ink, or left off the map."""
    try:
        named, styled, total = (int(palette[f"classes_{k}"]) for k in ("named", "styled", "total"))
    except (KeyError, TypeError, ValueError):
        return "the others not counted"
    return f"{styled - named} given a group or neutral ink instead, {total - styled} not drawn"


def _mapstyle_palette(name: str, palettes: dict[str, dict]) -> str:
    key = name.strip().lower()
    hit = palettes.get(key) or next((p for k, p in palettes.items() if key in k), None)
    hit = hit or next((p for p in palettes.values() if key in (p.get("standard") or "").lower()), None)
    if not hit:
        near = sorted(palettes)[:_MAPSTYLE_LIMIT]
        return f"No compiled palette {name!r}. Available: {', '.join(near)}."
    lines = [f"# {hit.get('palette', key)} - {hit.get('title', '')}", ""]
    lines += [f"- **standard**: `{hit.get('standard', '')}` - **origin**: {hit.get('origin', '')}"]
    lines += [f"- **ink model**: {hit.get('ink_model', '')}"]
    lines += [
        (
            f"- **classes**: {hit.get('classes_named', '?')} of {hit.get('classes_total', '?')} named by the standard "
            f"({hit.get('coverage_pct', '?')}%), {_unnamed_classes(hit)}"
        )
    ]
    lines += [
        (
            f"- **contrast to paper**: min {hit.get('min_contrast', '?')}:1, max {hit.get('max_contrast', '?')}:1, "
            f"{hit.get('inks_below_3:1', '?')} inks below 3:1"
        )
    ]
    if hit.get("hypsometric_bands") not in (None, "", "0"):
        lines += [
            (
                f"- **hypsometry**: {hit['hypsometric_bands']} bands, lowest at {hit.get('lowest_hypsometric_band_m', '?')} m "
                "(below that the standard paints nothing, and so do these rules)"
            )
        ]
    if (hit.get("source") or "").startswith("http"):
        lines += [f"- **source**: {hit['source']}"]
    if hit.get("provenance_short"):
        lines += [f"- **provenance**: {hit['provenance_short']}"]
    lines += ["", "## Assets (paths relative to this repository)", ""]
    for key, label in (
        ("rules", "r.colors rules"),
        ("hypsometry", "hypsometric rules"),
        ("class_csv", "class table"),
        ("render", "d.vect render script"),
    ):
        if hit.get(key):
            verdict = hit.get(f"{key}_ok", "")
            note = f" - {label}; `r.colors` check: {verdict}" if verdict else f" - {label}"
            lines.append(f"- `corpus/cartography/{hit[key]}`{note}")
            if key == "render":
                lines.append(
                    f"- `corpus/cartography/{hit[key].replace('.sh', '.legend')}` - the 9-field legend file"
                    " for `d.legend.vect input=` (that module stops without one, and a comment or"
                    " blank line in it segfaults it); its signs are found only once"
                    " `assets/symbols/mapstyle_*` is where GRASS looks for symbols"
                )
    lines += ["", "## Apply it", "", "```bash", "# class-coded raster: cat values are the scheme class codes"]
    if hit.get("rules"):
        lines.append(f"r.colors map=landcover rules=$GRASSGIS/corpus/cartography/{hit['rules']}")
    if hit.get("hypsometry"):
        lines.append(f"r.colors map=dem rules=$GRASSGIS/corpus/cartography/{hit['hypsometry']}")
    if hit.get("render"):
        lines.append("# one vector map per class, named <SPEC>_<class with dots as _>")
        lines.append(f"SPEC=spec MS_DPI=300 MS_OUT=sheet.png bash $GRASSGIS/corpus/cartography/{hit['render']}")
    lines += [
        "```",
        "",
        "> The script draws one vector map per class and pass; dashes, hatches and patterns are maps",
        "> of their own, cut at paper size. To draw a class from a single map with a `cls` column",
        "> instead, filter it as below: `layer=` is a number, and `width=` is device pixels, so",
        "> `px_pt` stands for `pt x DPI / 72`:",
        "",
        "```bash",
    ]
    example = next((c for c in (registry.cartography().get("classes") or []) if hit.get("palette", "") in c["palettes"]), None)
    if example:
        style = example["palettes"][hit["palette"]]
        geom = example.get("geom") or "line"
        ink = style.get("ink_rgb") or style.get("hex") or "<ink>"
        width = style.get("width_pt") or "1"
        if style.get("casing_rgb"):
            lines.append(
                f"d.vect map=$SPEC layer=$L type={geom} where=\"cls = '{example['cls']}'\" "
                f"color={style['casing_rgb']} width=$(px_pt {style.get('casing_pt') or '3'})   # casing first,"
            )
            lines.append("# then the ink above it: this d.vect has no line offset")
        lines.append(
            f"d.vect map=$SPEC layer=$L type={geom} where=\"cls = '{example['cls']}'\" color={ink} width=$(px_pt {width})"
        )
    else:
        lines.append("d.vect map=$SPEC type=line where=\"cls = 'road.motorway'\" color=255:0:51 width=$(px_pt 2.6)")
    lines += ["```", "", "## What this GRASS cannot express from a standard", ""]
    lines += [f"- {line}" for line in _STYLE_LIMITS]
    lines += ["", "`grass_topic('cartography/grass-styling')` has the conversions and workarounds."]
    return "\n".join(lines)


def _mapstyle_class(name: str, classes: list[dict], palettes: dict[str, dict]) -> str:
    key = name.strip().lower()
    hits = [c for c in classes if c["cls"].lower() == key] or [c for c in classes if key in c["cls"].lower()]
    if not hits:
        near = [c["cls"] for c in classes if key.split(".")[0] in c["cls"]][:15]
        hint = f" Closest class codes: {', '.join(near)}." if near else ""
        return f"No class code {name!r} in the {len(classes)}-class scheme.{hint}"
    lines: list[str] = []
    for c in hits[:_MAPSTYLE_LIMIT]:
        lines += [f"# {c['cls']} - {c.get('name_en') or c.get('name_fr', '')}", ""]
        lines += [f"- **geometry**: {c.get('geom', '')} - **group**: {c.get('group', '')}"]
        if c.get("ign_symbo"):
            lines += [f"- **IGN symbol codes**: {', '.join(c['ign_symbo'][:8])}"]
        if c.get("refs"):
            lines += [f"- **named by**: {', '.join(c['refs'][:10])}"]
        if c.get("qty_rule"):
            lines += [f"- **quantitative rule**: {c['qty_rule']}"]
        lines += ["", "| palette | status | ink | fill | width pt | dash | casing | glyph |", "|---|---|---|---|---|---|---|---|"]
        for pname in sorted(palettes):
            st = c["palettes"].get(pname)
            if not st:
                continue
            casing = st.get("casing_rgb", "")
            if casing and st.get("casing_pt"):
                casing += f" {st['casing_pt']}"
            lines.append(
                f"| {pname} | {st.get('status', '')} | {st.get('ink_rgb') or st.get('hex', '')} | {st.get('fill_rgb', '')} "
                f"| {st.get('width_pt', '')} | {st.get('dash', '')} | {casing} | {st.get('glyph', '')} |"
            )
        styled = [p for p, s in c["palettes"].items() if (s.get("ink_rgb") or s.get("hex"))]
        lines += [
            "",
            "Draw it (one call per class, casing under the line). `width=` is device pixels here,",
            "so `px_pt` stands for `pt x DPI / 72`, and `layer=` has to be a number. The shipped scripts",
            "use one map per class instead of `where=`:",
            "",
            "```bash",
        ]
        geom = c.get("geom") or "line"
        for pname in sorted(styled)[:3]:
            st = c["palettes"][pname]
            ink = st.get("ink_rgb") or st.get("hex")
            width = st.get("width_pt") or "2"
            lines.append(f"# {pname}: ink {ink}, {width} pt")
            if st.get("casing_rgb"):
                lines.append(
                    f"d.vect map=$SPEC layer=$L type={geom} where=\"cls = '{c['cls']}'\" "
                    f"color={st['casing_rgb']} width=$(px_pt {st.get('casing_pt') or '3'})   # casing"
                )
            lines.append(
                f"d.vect map=$SPEC layer=$L type={geom} where=\"cls = '{c['cls']}'\" color={ink} "
                f"width=$(px_pt {width})" + (f" fill_color={st['fill_rgb']}" if st.get("fill_rgb") else "")
            )
        lines += ["```"]
        if any((c["palettes"].get(p) or {}).get("dash") for p in styled):
            lines += ["", "> The standard prescribes a dash pattern; this GRASS has no dash option for d.vect."]
        lines.append("")
    if len(hits) > _MAPSTYLE_LIMIT:
        lines.append(f"... {len(hits) - _MAPSTYLE_LIMIT} more matching classes (narrow the code)")
    return "\n".join(lines)


def _mapstyle_standard(name: str, standards: dict[str, dict]) -> str:
    key = name.strip().lower()
    hits = [s for code, s in standards.items() if code.lower() == key]
    if not hits:
        hits = [
            s
            for code, s in sorted(standards.items())
            if all(
                tok in f"{code} {s.get('title', '')} {s.get('issuer', '')} {s.get('jurisdiction', '')}".lower()
                for tok in key.split()
            )
        ]
    if not hits:
        return (
            f"No standard matching {name!r} among {len(standards)} surveyed. "
            "Codes look like FR-IGN-0004, DE-BKG-0001, CA-NRCAN-0001; try grass_mapstyle(query='...')."
        )
    lines = [f"# {len(hits)} standards matching {name!r}", ""]
    for s in hits[:_MAPSTYLE_LIMIT]:
        bits = [f"- **{s['code']}** - {s.get('title', '')}"]
        meta = [b for b in (s.get("issuer"), s.get("type"), s.get("year")) if b]
        if meta:
            bits.append(f"  - {' | '.join(meta)}")
        if s.get("status"):
            bits.append(f"  - status: {s['status']}")
        if s.get("n_colours") not in (None, "", "0"):
            bits.append(f"  - {s['n_colours']} inks specified")
        if s.get("draw"):
            bits.append(f"  - draws: {s['draw'][:200]}")
        for url in (s.get("urls") or [])[:3]:
            bits.append(f"  - {url}")
        if s.get("dossier"):
            bits.append(f"  - dossier: {s['dossier']}")
        if s.get("accessed"):
            bits.append(f"  - accessed: {s['accessed']}")
        lines += bits + [""]
    return "\n".join(lines)


def _mapstyle_find(query: str, palettes: dict[str, dict], classes: list[dict], standards: dict[str, dict]) -> str:
    toks = query.lower().split()
    lines = [f"# Cartography hits for {query!r}", ""]
    pal = [
        (k, p)
        for k, p in sorted(palettes.items())
        if all(t in f"{k} {p.get('title', '')} {p.get('standard', '')} {p.get('ink_model', '')}".lower() for t in toks)
    ]
    cls = [
        c
        for c in classes
        if all(
            t in f"{c['cls']} {c.get('name_en', '')} {c.get('name_fr', '')} {c.get('group', '')} {c.get('qty_rule', '')}".lower()
            for t in toks
        )
    ]
    std = [
        s
        for code, s in sorted(standards.items())
        if all(
            t in f"{code} {s.get('title', '')} {s.get('issuer', '')} {s.get('jurisdiction', '')} {s.get('type', '')}".lower()
            for t in toks
        )
    ]
    if pal:
        lines += ["**Palettes**:", ""] + [f"- `{k}` - {p.get('title', '')} ({p.get('standard', '')})" for k, p in pal[:10]] + [""]
    if cls:
        lines += (
            ["**Classes**:", ""]
            + [f"- `{c['cls']}` ({c.get('geom', '')}) - {c.get('name_en') or c.get('name_fr', '')}" for c in cls[:15]]
            + [""]
        )
    if std:
        lines += (
            ["**Standards**:", ""]
            + [f"- `{s['code']}` - {s.get('title', '')} _({s.get('issuer_short') or s.get('issuer', '')})_" for s in std[:15]]
            + [""]
        )
    if not (pal or cls or std):
        fallback = search(query, section="cartography", limit=6)
        return f"No cartography registry entry matching {query!r}.\n\n{fallback}"
    return "\n".join(lines)


def topics(section: str = "") -> str:
    """Index of curated pages (languages, architecture, recipes, cartography, modules overview)."""
    wanted = [section] if section else ["languages", "architecture", "recipes", "cartography", "modules", "api", "addons"]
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
