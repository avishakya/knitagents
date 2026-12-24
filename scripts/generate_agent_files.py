#!/usr/bin/env python3
"""Render KnitAgents packs. Python 3.11+, no third-party dependencies."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if not __package__:
    sys.path.insert(0, str(ROOT / "scripts"))
    from knit.output import generate
    from knit.validation import CLIS, MANIFEST, OUTPUT_DIR, PackError, skill_header
else:
    from .knit.output import generate
    from .knit.validation import CLIS, MANIFEST, OUTPUT_DIR, PackError, skill_header


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", choices=CLIS)
    parser.add_argument("--project-type")
    parser.add_argument("--agent", help="Rebuild packs containing this agent or depending on its owned skills")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Exit 1 for missing/stale output, without writing")
    mode.add_argument("--dry-run", action="store_true", help="Report planned changes without writing")
    parser.add_argument("--force", action="store_true", help="Replace modified generated files; never targets an installed application")
    args = parser.parse_args()
    try:
        return generate(ROOT, **vars(args))
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
