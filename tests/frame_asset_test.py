# SPDX-License-Identifier: Unlicense
"""Checks on the map frame helper in corpus/cartography/assets/frame.

The syntax and content checks run everywhere. The render check needs GRASS
and Pillow, takes about a minute, and runs only with GRASSGIS_RENDER_TESTS=1.
"""

import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest

FRAME = Path(__file__).resolve().parents[1] / "corpus" / "cartography" / "assets" / "frame"
SCRIPTS = [FRAME / "plate.sh", FRAME / "check_plate.sh"]


@pytest.mark.parametrize("script", SCRIPTS, ids=lambda p: p.name)
def test_shell_syntax(script):
    """Each script parses with bash -n."""
    subprocess.run(["bash", "-n", str(script)], check=True)


@pytest.mark.parametrize("path", [*SCRIPTS, FRAME / "README.md"], ids=lambda p: p.name)
def test_licence_and_no_local_paths(path):
    """Scripts carry the Unlicense header; nothing names a home directory."""
    text = path.read_text()
    if path.suffix == ".sh":
        assert "SPDX-License-Identifier: Unlicense" in text
        assert "COPYRIGHT" not in text
    assert not re.search(r"/home/\w+", text)


def test_readme_lists_every_function():
    """Every plate_* function defined in plate.sh is documented."""
    defined = set(re.findall(r"^(plate_\w+)\s*\(\)", (FRAME / "plate.sh").read_text(), re.M))
    readme = (FRAME / "README.md").read_text()
    public = {
        f
        for f in defined
        if f
        not in {
            "plate_fmt",
            "plate_x",
            "plate_y",
            "plate_text_px",
            "plate_bar_length",
            "plate_scale_row",
            "plate_coord_px",
            "plate_graph_px",
            "plate_convergence",
        }
    }
    missing = sorted(f for f in public if f"`{f}" not in readme)
    assert not missing, missing


@pytest.mark.skipif(
    os.environ.get("GRASSGIS_RENDER_TESTS") != "1" or shutil.which("grass") is None,
    reason="render check: set GRASSGIS_RENDER_TESTS=1 with GRASS installed",
)
def test_render_check():
    """check_plate.sh renders the test plates and every ink check passes."""
    out = subprocess.run(["bash", str(FRAME / "check_plate.sh")], capture_output=True, text=True, timeout=600)
    assert out.returncode == 0, out.stdout + out.stderr
