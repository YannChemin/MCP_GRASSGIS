"""Full-text index over the corpus (manuals, addons, API pages, recipes, notes).

The corpus is a tree of Markdown files under ``corpus/``; a SQLite FTS5 index of
it is built once into ``~/.cache/grassgis/`` and rebuilt when the tree changes.
All queries are read-only.

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import hashlib
import re
import sqlite3
from pathlib import Path

from . import config

SCHEMA = """
CREATE TABLE meta (k TEXT PRIMARY KEY, v TEXT);
CREATE VIRTUAL TABLE docs USING fts5(
    path UNINDEXED, section UNINDEXED, title, body,
    tokenize = "unicode61 remove_diacritics 2"
);
"""


def _files() -> list[tuple[str, str, str, str]]:
    """(path, section, title, body) for every Markdown page of the corpus."""
    from .util import abstract_of, title_of

    rows = []
    for f in sorted(config.CORPUS.rglob("*.md")):
        try:
            text = f.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        rel = f.relative_to(config.CORPUS)
        section = rel.parts[0] if len(rel.parts) > 1 else "(root)"
        rows.append((str(rel), section, title_of(text) or f.stem, text))
    return rows


def fingerprint(rows) -> str:
    h = hashlib.sha1()
    for path, _, _, body in rows:
        h.update(path.encode())
        h.update(str(len(body)).encode())
    return h.hexdigest()[:16]


def _index_path() -> Path:
    return config.CACHE / "corpus.db"


def ensure_index(force: bool = False) -> Path:
    """Build the FTS index when missing or when the corpus changed; idempotent."""
    config.CACHE.mkdir(parents=True, exist_ok=True)
    path = _index_path()
    rows = None
    if path.exists() and not force:
        try:
            con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
            want = con.execute("SELECT v FROM meta WHERE k='fingerprint'").fetchone()
            con.close()
            if want:
                if rows is None:
                    rows = _files()
                if want[0] == fingerprint(rows):
                    return path
        except sqlite3.Error:
            pass
    if rows is None:
        rows = _files()
    if path.exists():
        path.unlink()
    con = sqlite3.connect(path)
    con.executescript(SCHEMA)
    con.execute("INSERT INTO meta VALUES ('fingerprint', ?)", (fingerprint(rows),))
    con.executemany("INSERT INTO docs (path, section, title, body) VALUES (?, ?, ?, ?)", rows)
    con.commit()
    con.close()
    return path


_WORD = re.compile(r"\w[\w.-]*", re.UNICODE)  # a token must start with a word char: a bare "-" is not one


def _match_query(query: str) -> str:
    """FTS5 MATCH expression from free text: every word quoted, joined with AND.

    Quoting each word keeps dotted module names searchable (``r.horizon.opencl`` passed to FTS5
    raw raises a syntax error, which the caller reads as "no hit") and makes operator characters
    in user input inert. Dots are tokenizer separators, so a quoted name still matches the
    adjacent tokens of the page text.
    """
    return " AND ".join('"' + w.replace('"', '""') + '"' for w in _WORD.findall(query))


def search(query: str, section: str = "", limit: int = 10) -> list[dict]:
    """Ranked hits: [{path, section, title, snippet}]. Restrict with *section*."""
    con = sqlite3.connect(f"file:{ensure_index()}?mode=ro", uri=True)
    sql = "SELECT path, section, title, snippet(docs, 3, '**', '**', '…', 14) AS snip FROM docs "
    cond = "WHERE docs MATCH ?"
    args: list = [_match_query(query)]
    if section:
        cond += " AND section = ?"
        args.append(section)
    sql += cond + " ORDER BY rank LIMIT ?"
    args.append(limit)
    try:
        rows = con.execute(sql, args).fetchall()
    except sqlite3.OperationalError:
        rows = []
    con.close()
    return [{"path": p, "section": s, "title": t, "snippet": sn} for p, s, t, sn in rows]


def read(rel_path: str) -> str:
    """Corpus page by its path relative to ``corpus/`` ('' when absent)."""
    target = (config.CORPUS / rel_path).resolve()
    if not target.is_relative_to(config.CORPUS.resolve()):
        raise ValueError(f"outside the corpus: {rel_path}")
    try:
        return target.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def pages(section: str = "") -> list[str]:
    """Corpus paths (relative), optionally of one section."""
    out = []
    for f in sorted(config.CORPUS.rglob("*.md")):
        rel = f.relative_to(config.CORPUS)
        sec = rel.parts[0] if len(rel.parts) > 1 else "(root)"
        if not section or section in {sec, str(rel.parent)}:
            out.append(str(rel))
    return out
