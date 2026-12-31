# AGENTS.md - rules for agents working in this repository

This repository (`~/dev/MCP_GRASSGIS`) is an MCP server + knowledge corpus that
teaches other agents GRASS GIS. The user is a GRASS GIS developer and
remote-sensing scientist; write for that level.

## Before you edit

- Read `README_for_LLM.md` first: goal, design rules, code map, open work.
- The corpus is mostly **generated** - `corpus/manuals/`, `corpus/addons/`,
  `corpus/api/`, `corpus/modules/overview.md`, `corpus/cartography/{palettes,
  classes,standards,glyphs}.md` and `src/grassgis/data/*.json` come from
  `scripts/`. Change the generator, then rebuild; never hand-edit generated
  pages. Hand-written: `corpus/languages/`, `corpus/architecture/`,
  `corpus/recipes/`, `corpus/cartography/assets/frame/`, `corpus/cartography/{README,grass-styling,colour-tables,
  type-labels,legends-layout,output-composition,psmap-print}.md`,
  `corpus/INDEX.md`.
- For GRASS internals, prefer the local sources over the web: `~/dev/grass`
  (core source), `~/dev/grass-addons`, and the many local addon repos in
  `~/dev`. XERJ indexes them (`xerj def "Rast_open_old" --prefix dev-grass`);
  narrow `dev` to one repo.

## Style

- Python: `ruff format` (line length 130), Sphinx-style docstrings
  (`:param x:`, `:returns:` or plain sections; one-line summary first),
  Unlicense headers (`SPDX-License-Identifier: Unlicense`) in module docstrings.
- Markdown corpus pages: `#` title, 2-4 sentence abstract, dense bullets and
  real code blocks; end unverified claims with `TODO verify` instead of
  guessing. Pitfalls sections are wanted.

## Testing

- `.venv/bin/pytest tests/` or `python3 tests/grassgis_test.py` (no GRASS
  session, no network required).
- The MCP tools are read-only by contract: a tool must never run a GRASS
  module, write outside `~/.cache/grassgis/`, or touch data.

## Git

- Never `git commit` or `git push` - the user commits, and the commit message
  is always the single word `update`.
