"""MCP server exposing the GRASS GIS knowledge corpus and toolbox index.

Read-only: nothing is executed, installed or changed. Tools return compact
Markdown cards so a caller never has to load a whole manual page or code base
to answer a GRASS question.

SPDX-License-Identifier: Unlicense
"""

from __future__ import annotations

from typing import Annotated

from mcp.server.mcpserver import MCPServer
from mcp.types import ToolAnnotations
from pydantic import Field

from . import __version__, api

INSTRUCTIONS = """\
GRASS GIS (8.x) knowledge and toolbox: modules and manuals, Python and C APIs,
languages, low-level architecture, local addons (including unpublished ones on
this machine), workflow recipes and cartographic style standards. Read-only:
nothing is run or changed.

Use this order, cheapest first:
1. grass_modules(query...) - find a module by what it does.
2. grass_manual(module, mode="card") - one module's interface; "usage",
   "examples", or "full" when needed.
3. grass_addons(query)/grass_addon(name) - local addon projects under ~/dev
   (top-level repos and nested ones like the Planetary toolbox), many
   unpublished; their provenance and source map.
4. grass_api(symbol) - python API (grass.script, pygrass, temporal, jupyter) or
   C API functions with header and source location.
5. grass_topic(name)/grass_topics() - curated notes: languages per API,
   architecture (raster/vector/temporal engines, module system, build system),
   recipe workflows, and cartography practice (grass-styling, colour-tables,
   type-labels, legends-layout, output-composition, psmap-print).
6. grass_mapstyle(palette=|cls=|standard=|query=) - published map styles: the ink,
   fill, width, casing and glyph one class takes in each compiled palette, the
   standard behind it, and d.vect/r.colors calls that run on this build.
7. grass_search(query) - full-text over every corpus page (manuals, addons,
   notes); use section="manuals" for manual pages only.
8. grass_env() - what is installed where.
Prefer module names and flags verified by grass_manual before writing code.
"""

READ_ONLY = ToolAnnotations(
    readOnlyHint=True,
    destructiveHint=False,
    idempotentHint=True,
    openWorldHint=False,
)

DESCRIPTION = (
    "GRASS GIS knowledge and toolbox: modules, local addons, manuals, Python/C APIs, architecture, "
    "recipes and cartographic style standards from this machine - read-only."
)

server = MCPServer(
    name="grassgis",
    title="GRASS GIS knowledge and toolbox",
    description=DESCRIPTION,
    version=__version__,
    instructions=INSTRUCTIONS,
)


@server.tool(annotations=READ_ONLY)
def grass_search(
    query: Annotated[str, Field(description="Words to find, e.g. 'zonal statistics raster', 'segmentation imagery'.")],
    section: Annotated[
        str,
        Field(description="Optional section: manuals, addons, modules, api, languages, architecture, recipes."),
    ] = "",
    limit: Annotated[int, Field(description="Maximum hits (1-25).")] = 10,
) -> str:
    """Full-text search over the whole corpus (manuals, addons, API, recipes)."""
    return api.search(query, section=section, limit=limit)


@server.tool(annotations=READ_ONLY)
def grass_manual(
    module: Annotated[str, Field(description="Module name, e.g. r.univar, v.clean, t.rast.aggregate.")],
    mode: Annotated[
        str,
        Field(description="card (default: interface + notes), usage, examples, fields (flags/params table only) or full."),
    ] = "card",
) -> str:
    """Reference for one GRASS module: flags, parameters, notes, examples."""
    return api.manual(module, mode=mode)


@server.tool(annotations=READ_ONLY)
def grass_modules(
    query: Annotated[str, Field(description="Words matching name or label; empty lists by family/keyword.")] = "",
    family: Annotated[
        str, Field(description="Filter by family: raster, raster3d, vector, imagery, general, display, temporal, database, ...")
    ] = "",
    keyword: Annotated[str, Field(description="Filter by interface keyword, e.g. statistics, hydrology.")] = "",
    kind: Annotated[str, Field(description="core, addon or empty for both.")] = "",
    limit: Annotated[int, Field(description="Maximum rows (1-200).")] = 40,
) -> str:
    """Find modules by purpose, family or keyword; compact name + label list."""
    return api.modules_match(query, family=family, keyword=keyword, kind=kind, limit=limit)


@server.tool(annotations=READ_ONLY)
def grass_addons(
    query: Annotated[str, Field(description="Words matching addon name or summary.")] = "",
    local_only: Annotated[
        bool, Field(description="Only addons with no grass-addons mirror on this machine (unpublished).")
    ] = False,
    limit: Annotated[int, Field(description="Maximum rows (1-300).")] = 80,
) -> str:
    """Local addon projects harvested from ~/dev (many are not online)."""
    return api.addons_list(query, local_only=local_only, limit=limit)


@server.tool(annotations=READ_ONLY)
def grass_addon(
    name: Annotated[str, Field(description="Addon module name, e.g. i.hyper.indices or r.hydro.hbv.")],
) -> str:
    """One local addon: provenance path, interface, source map, bundled docs."""
    return api.addon(name)


@server.tool(annotations=READ_ONLY)
def grass_api(
    symbol: Annotated[
        str, Field(description="Function/class name or fragment, e.g. run_command, Rast_open_old, SpaceTimeRasterDataset.")
    ],
) -> str:
    """Python (grass.script, pygrass, temporal, jupyter) or C API symbol lookup."""
    return api.api_lookup(symbol)


@server.tool(annotations=READ_ONLY)
def grass_topics(
    section: Annotated[str, Field(description="languages, architecture, recipes, modules, api, addons (empty: all).")] = "",
) -> str:
    """List curated corpus pages with one-line summaries."""
    return api.topics(section=section)


@server.tool(annotations=READ_ONLY)
def grass_topic(
    name: Annotated[str, Field(description="Page path or bare name, e.g. architecture/raster-engine.md or python-scripting.")],
) -> str:
    """Read one curated corpus page (language guide, architecture note, recipe)."""
    return api.topic(name)


@server.tool(annotations=READ_ONLY)
def grass_mapstyle(
    query: Annotated[
        str, Field(description="Free text over styles, classes and standards: 'IGN hazard', 'forest', 'NF EN'.")
    ] = "",
    palette: Annotated[
        str, Field(description="Compiled style name (ign_classique, ppr_hazard, usgs_tm, ...) or a standard code.")
    ] = "",
    cls: Annotated[
        str,
        Field(
            description="Class code from the scheme (road.motorway, hydro.area): its ink, fill, width, casing and glyph in every palette that styles it."
        ),
    ] = "",
    standard: Annotated[str, Field(description="Standard code or words of its title (IGN, NF EN ISO, USDA, CLC).")] = "",
) -> str:
    """Cartographic styles: palettes, per-class inks, standards, ready-to-run GRASS rendering."""
    return api.mapstyle(query=query, palette=palette, cls=cls, standard=standard)


@server.tool(annotations=READ_ONLY)
def grass_env() -> str:
    """Installed GRASS trees, corpus and registry provenance."""
    return api.env_info()


@server.prompt()
def solve_task_in_grass(task: str) -> str:
    """Guided workflow: turn a GIS task into a GRASS workflow or script."""
    return (
        f"Task: {task}\n\n"
        "Use the grassgis tools:\n"
        "1. grass_modules(query=...) to find modules; grass_manual(module) to verify flags.\n"
        "2. grass_topic('...') for the matching recipe or language page (python-scripting, "
        "make-and-cmake, module-system) before writing code.\n"
        "3. grass_api(...) for grass.script or C calls; grass_addon(name) for local extensions "
        "that may already implement the task.\n"
        "4. Present the workflow as runnable commands or a script: correct region handling, "
        "map names, and error checks. Verify claims against the corpus, never from memory alone."
    )


@server.prompt(title="Write a GRASS addon module")
def write_addon(language: str) -> str:
    """Guided workflow: scaffold a new GRASS module (python, shell or C)."""
    return (
        f"Write a new GRASS addon in {language}.\n"
        "1. grass_topic(language chosen from: python-scripting, c-modules, shell-script-modules, "
        "make-and-cmake): the structure of a module (g.parser/interface directives vs G_define_module).\n"
        "2. grass_manual(mode='fields') of the closest core module for standardized option names.\n"
        "3. grass_addons(query=...) for a local addon to copy layout from (Makefile + CMakeLists.txt "
        "are both used here).\n"
        "4. Produce the module file, Makefile (MODULE_TOPDIR), optional CMakeLists.txt and a manual "
        "page; describe installation with g.extension."
    )


def main() -> None:
    server.run("stdio")


if __name__ == "__main__":
    main()
