"""Where the corpus and the GRASS installations live.

Everything is resolved at import time but can be overridden with environment
variables, so the package keeps working when the repo is moved.

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import os
from pathlib import Path

#: The corpus that the Debian package installs, read-only.
SYSTEM_TREE = Path("/usr/share/grassgis-mcp")
#: The corpus that an installed ``grassgis build`` makes. It may be a link to a checkout.
USER_TREE = Path(os.environ.get("XDG_DATA_HOME") or Path.home() / ".local" / "share") / "grassgis"


def find_tree(checkout: Path) -> Path:
    """The folder that holds corpus/, scripts/ and src/grassgis/data/."""
    for tree in (checkout, USER_TREE):
        if (tree / "corpus").is_dir():
            return tree
    return SYSTEM_TREE


# In a checkout: src/grassgis/config.py -> src/grassgis -> src -> repo.
REPO = find_tree(Path(__file__).resolve().parents[2])

CORPUS = Path(os.environ.get("GRASSGIS_CORPUS", REPO / "corpus"))
DATA = Path(os.environ.get("GRASSGIS_DATA", REPO / "src" / "grassgis" / "data"))
CACHE = Path(os.environ.get("GRASSGIS_CACHE", Path.home() / ".cache" / "grassgis"))

#: Sub-folders of the corpus, in the order an agent should read them.
SECTIONS = ("languages", "architecture", "api", "recipes", "cartography", "addons", "modules", "manuals")

#: Roots scanned by scripts/harvest_addons.py, for provenance answers.
DEV_ROOT = Path(os.environ.get("GRASSGIS_DEV_ROOT", Path.home() / "dev"))
ADDON_MIRRORS = sorted(p for p in DEV_ROOT.glob("grass-addons*") if p.is_dir())
LOCAL_ADDON_CANDIDATES = DEV_ROOT


def grass_installations() -> list[dict]:
    """Installed GRASS trees: prefix, version, whether it is the `grass` on PATH."""
    import shutil
    import subprocess

    out = []
    which = shutil.which("grass")
    for prefix in sorted(Path("/usr/local").glob("grass*")) + sorted(Path("/usr/lib").glob("grass*")):
        if not (prefix / "include" / "grass").is_dir() and not (prefix / "docs" / "html").is_dir():
            continue
        version = ""
        launcher = prefix / "bin" / "grass"
        try:
            r = subprocess.run(
                [str(launcher) if launcher.exists() else "grass", "--config", "version"],
                capture_output=True,
                text=True,
                timeout=30,
                check=False,
            )
            # a bare `grass --config version` reports the main installation only
            if launcher.exists() or (which and Path(which).resolve().is_relative_to(prefix)):
                version = r.stdout.strip()
        except (OSError, subprocess.TimeoutExpired):
            pass
        if not version:
            vh = prefix / "include" / "grass" / "version.h"
            if vh.is_file():
                import re

                m = re.search(r'GRASS_VERSION_STRING\s+"([^"]+)"', vh.read_text(errors="replace"))
                version = m.group(1) if m else ""
        if not version:
            for f in (prefix / "etc" / "VERSION", prefix / "VERSION"):
                if f.is_file():
                    version = f.read_text(errors="replace").strip()
                    break
        out.append(
            {
                "prefix": str(prefix),
                "version": version,
                "manuals": (prefix / "docs" / "html"),
                "headers": (prefix / "include" / "grass"),
                "addons": (prefix / "addons") if (prefix / "addons").is_dir() else None,
            }
        )
    return out


def env_summary() -> str:
    """Human-readable summary of everything the corpus was built from."""
    lines = ["GRASS GIS knowledge corpus", f"repo: {REPO}", f"corpus: {CORPUS}", "installations:"]
    for inst in grass_installations():
        lines.append(f"  - {inst['prefix']} (version {inst['version'] or 'unknown'})")
    lines.append(f"local addon roots: {DEV_ROOT} (grass-addons mirrors: {', '.join(p.name for p in ADDON_MIRRORS) or 'none'})")
    return "\n".join(lines)
