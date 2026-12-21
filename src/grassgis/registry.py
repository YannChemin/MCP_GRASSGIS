"""Lazy access to the generated registries (modules, addons, Python and C API).

Each ``data/*.json`` is produced by one ``scripts/`` generator; ``reload()``
clears the caches after a rebuild.

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import json
from pathlib import Path

from . import config

_cache: dict[str, dict] = {}

FILES = {
    "modules": "modules.json",
    "addons": "addons.json",
    "api_python": "api_python.json",
    "api_c": "api_c.json",
    "cartography": "cartography.json",
}


def load(kind: str) -> dict:
    if kind not in _cache:
        path: Path = config.DATA / FILES[kind]
        if not path.exists():
            return {}
        _cache[kind] = json.loads(path.read_text(encoding="utf-8"))
    return _cache[kind]


def reload() -> None:
    _cache.clear()


def modules() -> dict[str, dict]:
    """name -> interface record for every detected module (core + installed addons)."""
    return load("modules").get("modules", {})


def modules_meta() -> dict:
    return {k: v for k, v in load("modules").items() if k != "modules"}


def addons() -> dict[str, dict]:
    """name -> {variants: [...]} for every harvested addon project."""
    return load("addons").get("addons", {})


def addons_meta() -> dict:
    return {k: v for k, v in load("addons").items() if k != "addons"}


def api_python() -> dict[str, dict]:
    """dotted package -> symbol records."""
    return load("api_python")


def api_c() -> dict[str, dict]:
    """function name -> {sig, brief, header, origin}."""
    return load("api_c")


def cartography() -> dict:
    """Compiled map styles: palettes, class matrix, standards index, glyphs, checks."""
    return load("cartography")
