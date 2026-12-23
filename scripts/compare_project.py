#!/usr/bin/env python3
"""Compare one in-memory KnitAgents pack with an existing directory, without writing."""
import argparse
import json
import sys
from pathlib import Path

from knit.render import render_pack
from knit.sources import load_sources
from knit.validation import CLIS, PackError, adapter_for, names, read_json, safe_path

ROOT = Path(__file__).resolve().parents[1]


def prior_pack(target, cli):
    for name in (f".agent-team/clis/{cli}/pack.json", ".agent-team/pack.json"):
        path = safe_path(target, name)
        if not path.exists():
            continue
        old = read_json(path)
        if old.get("cli") != cli and name == ".agent-team/pack.json" and old.get("cli") in CLIS:
            continue
        if old.get("schema_version") != 1 or old.get("cli") != cli:
            raise PackError(f"Invalid pack metadata: {path}")
        for field in ("agents", "skills"):
            names(path, field, old.get(field), allow_empty=True)
        return old
    return None


def compare(root, cli, project_type, target):
    target = target.absolute()
    if any(p.is_symlink() for p in (target, *target.parents)) or not target.is_dir():
        raise PackError(f"Expected an existing target directory without symlinks: {target}")
    agents, skills, domains, policy, public = load_sources(root)
    if project_type not in domains:
        raise PackError(f"Unknown project type: {project_type}")
    adapter = adapter_for(root, cli)
    files = render_pack(root, cli, domains[project_type], agents, skills, policy, public)
    expected = {k.removeprefix("project/"): v for k, v in files.items() if k.startswith("project/")}
    merge = {adapter["entry_file"], ".claude/settings.json", ".codex/config.toml"}
    result = {}
    for name, content in expected.items():
        try:
            path = safe_path(target, name)
            if not path.exists():
                status = "missing"
            elif not path.is_file():
                status = "conflict"
            elif path.read_bytes() == content:
                status = "identical"
            elif name.startswith("dev-docs/"):
                status = "protected"
            elif name in merge:
                status = "merge required"
            else:
                status = "modified"
        except (PackError, OSError):
            status = "conflict"
        result[name] = status

    metadata = f".agent-team/clis/{cli}/pack.json"
    if result[metadata] != "conflict":
        old = prior_pack(target, cli)
        if old:
            current = json.loads(expected[metadata])
            for field, folder, suffix in (("agents", adapter["agent_dir"], "." + adapter["extension"]),
                                          ("skills", adapter["skill_dir"], "")):
                for key in set(old[field]) - set(current[field]):
                    name = f"{folder}/{key}{suffix}"
                    try:
                        path = safe_path(target, name)
                        if path.exists():
                            result[name] = "obsolete candidate"
                    except (OSError, PackError):
                        result[name] = "conflict"
    return [{"path": k, "status": v} for k, v in sorted(result.items())]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", choices=CLIS, required=True)
    parser.add_argument("--project-type", required=True)
    parser.add_argument("--target", required=True, type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    try:
        entries = compare(ROOT, args.cli, args.project_type, args.target)
    except (ValueError, OSError) as exc:
        if args.json:
            print(json.dumps({"error": str(exc)}))
        else:
            print(f"error: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps({"cli": args.cli, "project_type": args.project_type, "files": entries}, indent=2))
    else:
        for item in entries:
            print(f"{item['status']:20} {item['path']}")
    states = {item["status"] for item in entries}
    if "conflict" in states:
        return 2
    return int(states != {"identical"})


if __name__ == "__main__":
    sys.exit(main())
