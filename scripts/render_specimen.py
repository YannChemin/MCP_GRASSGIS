#!/usr/bin/env python3
"""Specimen maps for the shipped render scripts, and the check of the sheets they draw.

Every map a script may ask for has a cell of its own, and one map unit is one pixel, so the
colour a class leaves on the sheet can be read back and compared with the call that drew it.

Usage (from ``scripts/check_render_runtime.sh``)::

    render_specimen.py make FOLDER                 # v.in.ascii files, list.txt, size.txt
    render_specimen.py check SCRIPT SHEET FOLDER   # one line of results; rc 1 on a fault
    render_specimen.py measure IMAGE               # bytes, ink pixels, colours

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np
from build_cartography import ASSETS, helper_calls
from PIL import Image

CELL, MARGIN, COLUMNS = 44, 6, 21
LABEL_COLUMNS = 3
LABEL_RE = re.compile(r"^ms_label ([a-z]\w*) (\S+) (\S+) (\d+:\d+:\d+) (\S+)", re.MULTILINE)
TOLERANCE = 8  # colour levels, for the rounding of g.pnmcomp


def name_of(layer: str, suffix: str) -> str:
    """The map name a call uses, without the ``SPEC`` prefix."""
    return f"{layer}__{suffix}" if suffix else layer


def make(folder: Path) -> None:
    """Write one ``v.in.ascii`` file per map any shipped script draws, and where each one sits."""
    layers: set[str] = set()
    labels: set[str] = set()
    for script in sorted((ASSETS / "render").glob("render_*.sh")):
        text = script.read_text(encoding="utf-8")
        layers |= {name_of(layer, suffix) for _, layer, suffix, _ in helper_calls(text)}
        labels |= {found[0] for found in LABEL_RE.findall(text)}
    rows = -(-len(layers) // COLUMNS)
    label_rows = -(-len(labels) // LABEL_COLUMNS)
    width, height = COLUMNS * CELL, (rows + label_rows) * CELL
    cells: dict[str, list[int]] = {}
    for i, name in enumerate(sorted(layers)):
        left, top = i % COLUMNS * CELL, i // COLUMNS * CELL
        cells[name] = [left, top, CELL, CELL]
        # Half a unit puts the outline on the centre of a pixel, so that a thin line is not blurred.
        x0, x1 = left + MARGIN + 0.5, left + CELL - MARGIN - 0.5
        y0, y1 = height - top - MARGIN - 0.5, height - top - CELL + MARGIN + 0.5
        # So does a sign of one pixel, which would otherwise fade into four.
        x, y = left + CELL / 2 + 0.5, height - top - CELL / 2 - 0.5
        ring = "".join(f" {a} {b}\n" for a, b in ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)))
        (folder / f"{name}.txt").write_text(f"B 5\n{ring}C 1 1\n {x} {y}\n 1 1\nP 1 1\n {x} {y}\n 1 1\n")
    for i, kind in enumerate(sorted(labels)):
        wide = width // LABEL_COLUMNS
        left, top = i % LABEL_COLUMNS * wide, (rows + i // LABEL_COLUMNS) * CELL
        cells[f"label_{kind}"] = [left, top, wide, CELL]
        (folder / f"label_{kind}.txt").write_text(
            f"{left + wide / 2}|{height - top - CELL / 2}|{kind} name|{kind.upper()} NAME\n"
        )
    (folder / "list.txt").write_text("".join(f"{n}\n" for n in cells))
    (folder / "size.txt").write_text(f"{width} {height}\n")
    (folder / "cells.json").write_text(json.dumps(cells))


def colour(text: str) -> np.ndarray:
    return np.array([int(v) for v in text.split(":")], dtype=float)


def nearest(pixels: np.ndarray, targets: list[np.ndarray]) -> float:
    """Smallest distance between any of the pixels and any of the target colours."""
    flat = pixels.reshape(-1, 3)
    return min(float(np.sqrt(((flat - t) ** 2).sum(axis=1)).min()) for t in targets)


def check(script: Path, sheet: Path, folder: Path) -> int:
    """Compare every class cell of a sheet with the last calls that drew in it."""
    text = script.read_text(encoding="utf-8")
    cells = json.loads((folder / "cells.json").read_text())
    if not sheet.is_file():
        print("no sheet")
        return 1
    image = np.asarray(Image.open(sheet).convert("RGB"), dtype=float)
    paper = colour(re.search(r"^MS_PAPER=(\S+)", text, re.MULTILINE).group(1))
    drawn: dict[str, dict[str, list[tuple[np.ndarray, float]]]] = {}
    for helper, layer, suffix, args in helper_calls(text):
        ink = args[2] if helper == "ms_point" else args[0]
        drawn.setdefault(name_of(layer, suffix), {}).setdefault(helper, []).append((colour(ink), float(args[-1])))
    for kind, _, _, ink, _ in LABEL_RE.findall(text):
        drawn[f"label_{kind}"] = {"ms_label": [(colour(ink), 1.0)]}

    checked, pale, faults = 0, 0, []
    for name, helpers in drawn.items():
        left, top, wide, high = cells[name]
        cell = image[top : top + high, left : left + wide]
        middle = high // 2
        below = [paper]
        for helper in ("ms_area", "ms_line", "ms_point", "ms_label"):
            passes = helpers.get(helper)
            if not passes:
                continue
            results = below
            for ink, share in passes:
                # A pass may lie on the paper or on anything drawn before it.
                results = [ink * share + b * (1 - share) for b in below]
                below = [*below, *results]
            contrast = min(float(np.sqrt(((r - paper) ** 2).sum())) for r in results)
            if contrast <= TOLERANCE:
                pale += 1  # An ink of the paper's own colour cannot be seen, nor checked.
                continue
            if helper == "ms_area":
                found, limit = nearest(cell[middle, wide // 2 - 6 : wide // 2 - 5], results), TOLERANCE
            elif helper == "ms_line":
                found, limit = nearest(cell[middle, MARGIN - 1 : MARGIN + 2], results), TOLERANCE
            else:  # Fine strokes are smoothed: half way from the paper to the ink is a sign drawn.
                found, limit = nearest(cell, results), contrast / 2
            checked += 1
            if found > limit:
                faults.append(f"{helper} {name} (off by {found:.0f})")
    print(f"checked={checked} paper-coloured={pale} wrong={len(faults)} {measure(sheet)}")
    for fault in faults[:8]:
        print(f"      {fault}")
    return 1 if faults else 0


def measure(path: Path) -> str:
    """Bytes, pixels that are not the commonest corner colour, and distinct colours."""
    if not path.is_file():
        return "missing"
    pixels = np.asarray(Image.open(path).convert("RGB")).reshape(-1, 3)
    codes = pixels @ np.array([65536, 256, 1])
    values, counts = np.unique(codes, return_counts=True)
    ground = codes[0]
    return f"bytes={path.stat().st_size} ink={len(codes) - counts[values == ground][0]} colours={len(values) - 1}"


if __name__ == "__main__":
    command, *rest = sys.argv[1:]
    if command == "make":
        make(Path(rest[0]))
    elif command == "check":
        sys.exit(check(*(Path(p) for p in rest)))
    elif command == "measure":
        print(measure(Path(rest[0])))
    else:
        sys.exit(f"unknown command {command}")
