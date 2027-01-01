"""``grassgis`` - command-line face of the GRASS GIS knowledge corpus.

Same operations as the MCP server, so the corpus can be used from a shell,
in tests or by agents without MCP.

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

import argparse
import sys

from . import api


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="grassgis", description=__doc__)
    sub = p.add_subparsers(dest="cmd")

    s = sub.add_parser("search", help="full-text search over the corpus")
    s.add_argument("query")
    s.add_argument("--section", default="")
    s.add_argument("--limit", type=int, default=10)

    s = sub.add_parser("manual", help="one module's interface and manual")
    s.add_argument("module")
    s.add_argument("--mode", default="card", choices=["card", "usage", "examples", "fields", "full"])

    s = sub.add_parser("modules", help="find modules by words, family or keyword")
    s.add_argument("query", nargs="?", default="")
    s.add_argument("--family", default="")
    s.add_argument("--keyword", default="")
    s.add_argument("--kind", default="", choices=["", "core", "addon"])
    s.add_argument("--limit", type=int, default=40)

    s = sub.add_parser("addons", help="list harvested addon projects")
    s.add_argument("query", nargs="?", default="")
    s.add_argument("--local-only", action="store_true")
    s.add_argument("--limit", type=int, default=80)

    s = sub.add_parser("addon", help="one harvested addon")
    s.add_argument("name")

    s = sub.add_parser("api", help="Python or C API symbol lookup")
    s.add_argument("symbol")

    s = sub.add_parser("topics", help="list curated corpus pages")
    s.add_argument("--section", default="")

    s = sub.add_parser("topic", help="read one corpus page")
    s.add_argument("name")

    s = sub.add_parser("mapstyle", help="compiled map styles: palettes, class inks, standards")
    s.add_argument("query", nargs="?", default="")
    s.add_argument("--palette", default="", help="compiled style name or standard code")
    s.add_argument("--cls", default="", dest="cls", help="class code, e.g. road.motorway")
    s.add_argument("--standard", default="", help="standard code or words from its title")

    sub.add_parser("env", help="installations and corpus provenance")

    s = sub.add_parser("build", help="rebuild the corpus from the scripts/ generators")
    s.add_argument(
        "what",
        nargs="?",
        default="all",
        choices=["all", "manuals", "modules", "api", "addons", "cartography"],
        help="which generator to run (default: all)",
    )

    sub.add_parser("reindex", help="rebuild the full-text index")

    s = sub.add_parser("register", help="add the MCP server to the installed LLM clients")
    s.add_argument("--uninstall", action="store_true")
    s.add_argument("--dry-run", action="store_true")
    s.add_argument("--only", nargs="*", default=None, help="client name filters, e.g. opencode vibe claude")

    args = p.parse_args(argv)
    if not args.cmd:
        p.print_help()
        return 0

    if args.cmd == "search":
        print(api.search(args.query, section=args.section, limit=args.limit))
    elif args.cmd == "manual":
        print(api.manual(args.module, mode=args.mode))
    elif args.cmd == "modules":
        print(api.modules_match(args.query, family=args.family, keyword=args.keyword, kind=args.kind, limit=args.limit))
    elif args.cmd == "addons":
        print(api.addons_list(args.query, local_only=args.local_only, limit=args.limit))
    elif args.cmd == "addon":
        print(api.addon(args.name))
    elif args.cmd == "api":
        print(api.api_lookup(args.symbol))
    elif args.cmd == "topics":
        print(api.topics(section=args.section))
    elif args.cmd == "topic":
        print(api.topic(args.name))
    elif args.cmd == "mapstyle":
        print(api.mapstyle(args.query, palette=args.palette, cls=args.cls, standard=args.standard))
    elif args.cmd == "env":
        print(api.env_info())
    elif args.cmd == "reindex":
        from . import corpus

        print(corpus.ensure_index(force=True))
    elif args.cmd == "build":
        return _build(args.what)
    elif args.cmd == "register":
        from .clients import format_rows, register

        rows = register(
            "grassgis",
            remove=args.uninstall,
            dry_run=args.dry_run,
            only=args.only,
        )
        print(format_rows(rows, args.dry_run))
    return 0


def _build(what: str) -> int:
    """Run the corpus generators in order (slow ones first)."""
    import os
    import shutil
    import subprocess

    from . import config

    repo = config.REPO
    if repo == config.SYSTEM_TREE:
        # The installed corpus is read-only: work on a copy, which the server then prefers.
        repo = config.USER_TREE
        print(f"Copying {config.SYSTEM_TREE} to {repo}")
        part = repo.with_name(repo.name + ".part")
        shutil.rmtree(part, ignore_errors=True)
        shutil.copytree(config.SYSTEM_TREE, part)
        part.rename(repo)
    scripts = os.path.join(repo, "scripts")

    def run(cmd: list[str]) -> int:
        print("+", " ".join(cmd))
        return subprocess.call(cmd, cwd=repo)

    rc = 0
    if what in ("all", "modules"):
        rc |= run(["grass", "--tmp-project", "XY", "--exec", "python3", os.path.join(scripts, "build_modules.py")])
    if what in ("all", "api"):
        rc |= run(["grass", "--tmp-project", "XY", "--exec", "python3", os.path.join(scripts, "dump_python_api.py")])
        rc |= run(["python3", os.path.join(scripts, "index_c_api.py")])
    if what in ("all", "addons"):
        rc |= run(["python3", os.path.join(scripts, "harvest_addons.py")])
    if what in ("all", "cartography"):
        # the map-style report lives outside this repo (and outside GRASS): the generator skips
        # quietly, rc 0, when the folder is not there, so this is safe in `all` on any machine
        rc |= run(["python3", os.path.join(scripts, "build_cartography.py")])
    if what in ("all", "manuals"):
        rc |= run(["sh", os.path.join(scripts, "build_manuals.sh")])
    from . import registry

    registry.reload()
    return rc


if __name__ == "__main__":
    sys.exit(main())
