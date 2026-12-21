"""Small shared helpers.

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations


def truncate(text: str, limit: int = 12000) -> str:
    """Cut text at the last full line below *limit* characters."""
    if len(text) <= limit:
        return text
    cut = text[:limit]
    if "\n" in cut:
        cut = cut.rsplit("\n", 1)[0]
    return cut + "\n... (truncated)"


def title_of(md: str) -> str:
    """First top-level heading, or the first non-empty line."""
    for line in md.splitlines():
        s = line.strip()
        if s.startswith("# "):
            return s[2:].strip()
        if s:
            return s.lstrip("#> *").strip()
    return ""


def abstract_of(md: str, limit: int = 200) -> str:
    """First paragraph-ish line of a corpus page after its title."""
    for line in md.splitlines()[1:]:
        s = line.strip()
        if not s or s.startswith("#") or s.startswith(">") or s.startswith("```"):
            continue
        return s[:limit]
    return ""
