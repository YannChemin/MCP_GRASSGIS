"""Smoke tests over the generated corpus and registries.

They assert structural facts (a real module manual, a local addon, an API
symbol) so a broken or half-generated corpus fails loudly. GRASS itself is not
executed: everything comes from the registries and the corpus tree.

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import json
from pathlib import Path

from grassgis import api, config, corpus, registry

REPO = Path(__file__).resolve().parents[1]


def test_registries_are_populated():
    assert len(registry.modules()) > 300, "run: grassgis build modules"
    assert len(registry.addons()) > 50, "run: grassgis build addons"
    assert registry.modules_meta()["count"] == len(registry.modules())
    json.loads((config.DATA / "api_c.json").read_text())


def test_module_registry_has_r_univar_interface():
    info = registry.modules()["r.univar"]
    params = {p["name"]: p for p in info["params"]}
    assert params["map"]["required"]
    assert "statistics" in info["keywords"]
    assert info["family"] == "raster"


def test_manual_modes():
    card = api.manual("r.univar", mode="fields")
    assert "**map**" in card and "Flags" in card
    full = api.manual("r.univar", mode="full")
    assert "EXAMPLES" in full or "SYNOPSIS" in full
    missing = api.manual("no.such.module")
    assert missing.startswith("No module")


def test_modules_match_finds_hydrology():
    out = api.modules_match("watershed")
    assert "r.water.outlet" in out or "r.watershed" in out
    fam = api.modules_match(family="temporal", limit=200)
    assert "t.rast" in fam


def test_local_addon_is_harvested():
    rec = registry.addons().get("i.hyper.indices")
    assert rec, "i.hyper.indices should be harvested from ~/dev"
    assert rec["variants"][0]["path"].startswith(str(config.DEV_ROOT))
    page = corpus.read("addons/i.hyper.indices.md")
    assert "Provenance" in page
    out = api.addons_list(local_only=True, limit=300)
    assert "local-only" in out


def test_api_lookup():
    py = api.api_lookup("run_command")
    assert "grass.script.run_command" in py
    c = api.api_lookup("Rast_open_old")
    assert "raster.h" in c and "```c" in c


def test_corpus_search_and_reading():
    hits = corpus.search("segmentation", limit=5)
    assert hits and hits[0]["path"].endswith(".md")
    assert corpus.search("qwertysmurf") == []
    assert corpus.search("r.univar", limit=3), "dotted module names must be searchable"
    assert corpus._match_query('r.univar OR "x" -') == '"r.univar" AND "OR" AND "x"', "FTS5 operators must stay inert"
    overview = corpus.read("modules/overview.md")
    assert "r.univar" in overview
    try:
        corpus.read("../README.md")
        raise AssertionError("path traversal must be refused")
    except ValueError:
        pass


def test_curated_sections_have_index_pages():
    for section in ("languages", "architecture", "recipes", "cartography"):
        pages = corpus.pages(section)
        assert pages, f"corpus/{section} is empty"
        assert any(p.endswith(("README.md", "index.md")) for p in pages), f"corpus/{section} needs an index page"


def test_cartography_is_served():
    """The map-style registry answers, and the practice pages resolve by bare name."""
    reg = registry.cartography()
    assert reg, "run: grassgis build cartography"
    assert len(reg["palettes"]) >= 11 and len(reg["classes"]) >= 149 and len(reg["standards"]) >= 300
    card = api.mapstyle(palette="ign_classique")
    assert "assets/render/render_ign_classique.sh" in card, "the palette card must point at runnable assets"
    assert "0 given a group or neutral ink instead, 137 not drawn" in api.mapstyle(palette="un_ocha")
    assert "119 given a group or neutral ink instead, 2 not drawn" in api.mapstyle(palette="eu_clc")
    cls = api.mapstyle(cls="road.motorway")
    assert "road.motorway" in cls
    assert api.mapstyle().count("|") > 20, "the overview lists every palette as a table row"
    for page, needles in (
        ("grass-styling", ("munmap",)),
        ("colour-tables", ("color_rules.c",)),
        ("type-labels", ("label_bcolor",)),
        ("legends-layout", ("SIGSEGV",)),
        # the facts the fifth page exists for: the stacking gate, why a monitor
        # escapes it, the only mechanism that places a panel headless, and the
        # only working translucency recipe (g.pnmcomp over per-class pairs)
        ("output-composition", ('strcmp(p, "TRUE")', "read_env_file", "GRASS_RENDER_FRAME", "g.pnmcomp")),
        # the print tier: ps.map instruction grammar, patterns, the unchecked symbol
        ("psmap-print", ("setpagedevice", "pwidth", "vlegend")),
    ):
        text = api.topic(page)
        assert text.startswith(f"<!-- corpus/cartography/{page}.md -->"), f"{page} must resolve bare"
        for needle in needles:
            assert needle in text, f"{page} lost the fact that made it worth writing: {needle}"
        assert len(text) > 1500, f"{page} looks truncated or empty"
    check = reg.get("render_check") or {}
    assert not check.get("unknown"), f"render scripts use options this build lacks: {check.get('unknown')}"


def test_legends_describe_the_classes():
    """Every style has a full legend: d.legend.vect crashes on a short row and says nothing of a poor one."""
    render = REPO / "corpus" / "cartography" / "assets" / "render"
    scripts = sorted(render.glob("render_*.sh"))
    assert len(scripts) >= 38
    for script in scripts:
        rows = [r.split("|") for r in script.with_suffix(".legend").read_text(encoding="utf-8").splitlines()]
        assert all(len(r) == 9 for r in rows), f"{script.stem}: a row without nine fields"
        classes = [r for r in rows if r[1]]
        # Some documents list every layer of their maps; the table has the classes that a style draws.
        table = render.parent / "colors" / f"{script.stem.removeprefix('render_')}_class.csv"
        drawn = len(table.read_text(encoding="utf-8").splitlines()) - 1
        assert drawn > 0 and len(classes) >= 0.9 * drawn, f"{script.stem}: {len(classes)} of {drawn} classes in the legend"
        assert not any("$" in "".join(r) for r in rows), f"{script.stem}: a shell variable reached the legend"
        assert all(r[4] != "none" or r[5] != "none" for r in classes), f"{script.stem}: a class without any ink"
    french = (render / "render_fr_ign25.legend").read_text(encoding="utf-8")
    assert "[road.motorway]|legend/area|5|lf|20:20:20|222:70:14|" in french, "a cased road shows both its inks"
    assert "[pub.church]|mapstyle_fr_ign25/church|" in french, "a sign keeps its glyph"


def test_network_links_are_recognised_without_following(tmp_path):
    """The addon scan must not wait for a server that is off."""
    import sys

    sys.path.insert(0, str(REPO / "scripts"))
    import harvest_addons

    share = str(tmp_path / "share")
    (tmp_path / "direct").symlink_to(share + "/data")
    (tmp_path / "chained").symlink_to("direct/image.tif")
    (tmp_path / "loop").symlink_to("loop")
    (tmp_path / "real").mkdir()
    (tmp_path / "local").symlink_to("real")
    leads = {n: harvest_addons.leads_to_network(str(tmp_path / n), {share}) for n in ("direct", "chained", "loop", "local")}
    assert leads == {"direct": True, "chained": True, "loop": True, "local": False}


def test_env_info():
    out = api.env_info()
    assert "installations" in out and str(config.CORPUS) in out


if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
            print(f"ok {name}")
    print("all tests passed")


def test_the_corpus_of_a_checkout_then_of_the_user_then_of_the_package(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "USER_TREE", tmp_path / "user")
    assert config.find_tree(tmp_path / "repo") == config.SYSTEM_TREE
    (tmp_path / "user" / "corpus").mkdir(parents=True)
    assert config.find_tree(tmp_path / "repo") == tmp_path / "user"
    (tmp_path / "repo" / "corpus").mkdir(parents=True)
    assert config.find_tree(tmp_path / "repo") == tmp_path / "repo"


def test_an_installed_build_works_on_a_copy(tmp_path, monkeypatch):
    import subprocess

    from grassgis import cli

    system, user = tmp_path / "system", tmp_path / "home" / "grassgis"
    (system / "corpus").mkdir(parents=True)
    (system / "corpus" / "INDEX.md").write_text("installed")
    for name, value in (("SYSTEM_TREE", system), ("USER_TREE", user), ("REPO", system)):
        monkeypatch.setattr(config, name, value)
    calls = []
    monkeypatch.setattr(subprocess, "call", lambda cmd, cwd: calls.append((cmd, cwd)) or 0)
    assert cli.main(["build", "addons"]) == 0
    assert (user / "corpus" / "INDEX.md").read_text() == "installed"
    assert calls == [(["python3", str(user / "scripts" / "harvest_addons.py")], user)]
