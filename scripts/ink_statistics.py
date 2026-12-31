#!/usr/bin/env python3
"""Print the two legibility tables of ``corpus/cartography/colour-tables.md``.

Run it after ``grassgis build cartography`` and paste the tables when the styles have changed.
The first is the registry's own count per style. The second pools the inks, fills and casings of
every class table by theme: distinct colours, HSV hue and value, WCAG contrast to white paper.

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import colorsys
import csv
import json
import statistics
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
COLORS = REPO / "corpus" / "cartography" / "assets" / "colors"


def rgb(text: str | None) -> tuple[int, ...] | None:
    parts = (text or "").split(":")
    return tuple(map(int, parts)) if len(parts) == 3 and all(p.isdigit() for p in parts) else None


def contrast(ink: tuple[int, ...]) -> float:
    """WCAG contrast ratio to white paper."""
    linear = [v / 3294.6 if v <= 10 else ((v / 255 + 0.055) / 1.055) ** 2.4 for v in ink]
    return 1.05 / (0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2] + 0.05)


def main() -> None:
    registry = json.loads((REPO / "src/grassgis/data/cartography.json").read_text(encoding="utf-8"))
    styles = sorted(registry["palettes"].items())
    print("| palette | distinct inks | coverage % | bands | contrast range | inks < 3:1 |\n|---|---|---|---|---|---|")
    for name, s in styles:
        print(
            f"| `{name}` | {s['distinct_inks']} | {s['coverage_pct']} | {s['hypsometric_bands']} "
            f"| {s['min_contrast']}-{s['max_contrast']} | {s['inks_below_3:1']} |"
        )
    themes: dict[str, set[tuple[int, ...]]] = {}
    near = {}
    for name, _ in styles:
        inks = set()
        with (COLORS / f"{name}_class.csv").open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                found = {rgb(row.get(k)) for k in ("ink_rgb", "fill_rgb", "casing_rgb")} - {None}
                themes.setdefault(row["group"], set()).update(found)
                inks |= found
        ordered = sorted(inks)
        pairs = [(a, b) for i, a in enumerate(ordered) for b in ordered[:i]]
        near[name] = (sum(all(abs(x - y) < 30 for x, y in zip(a, b, strict=True)) for a, b in pairs), len(pairs))
    print(
        "\n| theme | distinct inks | median hue (range) | median value | median contrast | share < 3:1 |\n|---|---|---|---|---|---|"
    )
    for theme, inks in sorted(themes.items(), key=lambda t: -len(t[1])):
        hsv = [colorsys.rgb_to_hsv(*(v / 255 for v in ink)) for ink in inks]
        hues = [round(h * 360) for h, _, _ in hsv]
        ratios = [contrast(ink) for ink in inks]
        print(
            f"| `{theme}` | {len(inks)} | {statistics.median(hues):.0f} ({min(hues)}-{max(hues)}) "
            f"| {statistics.median(v for _, _, v in hsv):.2f} | {statistics.median(ratios):.2f} "
            f"| {100 * sum(r < 3 for r in ratios) / len(ratios):.0f} % |"
        )
    print("\nPairs of inks whose channels all differ by less than 30:")
    for name, (close, total) in sorted(near.items(), key=lambda n: -n[1][0] / n[1][1]):
        print(f"  {name}: {close} of {total} ({100 * close / total:.0f} %)")


if __name__ == "__main__":
    main()
