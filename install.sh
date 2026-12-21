#!/usr/bin/env bash
# MODULE:     install.sh
# PURPOSE:    Install the grassgis MCP server in a virtual environment, then
#             register it in every LLM client found on this machine
#             (OpenCode, Mistral Vibe, Claude Code, ...).
# SPDX-License-Identifier: Unlicense
#
# Usage: ./install.sh [--no-register] [--dry-run] [--rebuild]
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"

register=1
rebuild=0
dry=()
for a in "$@"; do
    case $a in
    --no-register) register=0 ;;
    --rebuild) rebuild=1 ;;
    --dry-run) dry=(--dry-run) ;;
    *) echo "Unknown option: $a" >&2 && exit 2 ;;
    esac
done

if ! command -v uv >/dev/null; then
    echo "uv is required (https://docs.astral.sh/uv/)." >&2
    exit 1
fi
[[ -d .venv ]] || uv venv .venv
uv pip install --python .venv/bin/python -e .

if ((rebuild)); then
    .venv/bin/grassgis build all
fi

if ((register)); then
    .venv/bin/grassgis register "${dry[@]}"
fi

.venv/bin/grassgis env | head -12
