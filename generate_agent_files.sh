#!/bin/sh
set -eu
scaffold_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
exec python3 "$scaffold_dir/scripts/generate_agent_files.py" "$@"
