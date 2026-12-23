#!/usr/bin/env python3
"""List, check, or explicitly install a KnitAgents pack's optional public skills.

Uses the pinned skills CLI; no model account or global package installation.
Python 3.11+ for this helper, Node.js >=22.20 and npx for installation only.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path, PurePosixPath

SKILLS_VERSION = "1.12.2"
AGENTS = {"claude": "claude-code", "codex": "codex", "grok": "grok"}
SKILL_ROOTS = {"claude": ".claude/skills", "codex": ".agents/skills", "grok": ".agents/skills"}
IDENTIFIER = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
REPOSITORY = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9][A-Za-z0-9_.-]*\Z")


class InstallError(ValueError):
    pass


def checked_path(root, name):
    if not isinstance(name, str) or "\\" in name or ":" in name:
        raise InstallError(f"Unsafe project path: {name!r}")
    relative = PurePosixPath(name)
    if relative.is_absolute() or any(part in ("", ".", "..") for part in name.split("/")):
        raise InstallError(f"Unsafe project path: {name!r}")
    path = root
    for part in relative.parts:
        if path.exists() and not path.is_dir():
            raise InstallError(f"Expected directory, found file: {path}")
        path /= part
        if path.is_symlink():
            raise InstallError(f"Refusing to install through a symlink: {path}")
    return path


def pending_path(project, cli, name):
    return checked_path(project, f".agent-team/public-skill-installs/{cli}/{name}.pending.json")


def load_manifest(project):
    path = checked_path(project, ".agent-team/public-skills.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema_version") != 1 or data.get("cli") not in AGENTS or not isinstance(data.get("skills"), list):
        raise InstallError("Invalid public-skills manifest")
    names = set()
    for item in data["skills"]:
        if not isinstance(item, dict):
            raise InstallError("Each public skill must be an object")
        name = item.get("name")
        if not isinstance(name, str) or not IDENTIFIER.fullmatch(name) or name in names:
            raise InstallError(f"Invalid/duplicate public skill name: {name!r}")
        names.add(name)
        if not isinstance(item.get("source"), str) or not REPOSITORY.fullmatch(item["source"]):
            raise InstallError(f"Invalid GitHub source for {name}")
        if not isinstance(item.get("revision"), str) or not re.fullmatch(r"[a-f0-9]{40}", item["revision"]):
            raise InstallError(f"{name} needs a full pinned Git commit")
        checked_path(project, item.get("license_path", "LICENSE"))
        if not isinstance(item.get("license"), str) or not item["license"].strip():
            raise InstallError(f"Missing license metadata for {name}")
    return data


def command_for(npx, cli, item, yes=False):
    command = [npx, "--yes", f"skills@{SKILLS_VERSION}", "add", f"{item['source']}@{item['revision']}",
               "--skill", item["name"], "--agent", AGENTS[cli], "--copy"]
    if yes:
        command.append("--yes")
    return command


def upstream_license(item):
    url = f"https://raw.githubusercontent.com/{item['source']}/{item['revision']}/{item.get('license_path', 'LICENSE')}"
    request = urllib.request.Request(url, headers={"User-Agent": "KnitAgentsPublicSkills/1.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        content = response.read(262145)
    if len(content) > 262144 or not content.strip():
        raise InstallError(f"Invalid or oversized upstream license for {item['name']}")
    content.decode("utf-8")
    return content


def run(project, mode="list", only=None, yes=False):
    project = Path(project).resolve()
    manifest = load_manifest(project)
    cli = manifest["cli"]
    items = manifest["skills"]
    if only:
        items = [item for item in items if item["name"] == only]
        if not items:
            raise InstallError(f"Unknown public skill: {only}")
    if not items:
        print("This pack has no optional public-skill dependencies.")
        return 0
    missing = []
    for item in items:
        target = checked_path(project, f"{SKILL_ROOTS[cli]}/{item['name']}")
        pending = pending_path(project, cli, item["name"])
        if pending.exists() and not pending.is_file():
            raise InstallError(f"Expected an installation record file: {pending}")
        if pending.exists() and target.exists():
            raise InstallError(
                f"Unfinished installation for {item['name']}: inspect and move aside "
                f"the partial skill folder {target}, then rerun --install. "
                f"Installation record: {pending}"
            )
        if target.exists():
            if not target.is_dir() or not (target / "SKILL.md").is_file():
                raise InstallError(f"Existing incomplete/conflicting skill preserved: {target}")
            print(f"{item['name']}: present; existing source/revision not verified, files preserved")
        else:
            missing.append((item, target))
            print(f"{item['name']}: missing (optional), {item['source']}@{item['revision']}")
    if mode == "list":
        return 0
    if mode == "check":
        return 1 if missing else 0
    if mode == "dry-run":
        for item, _ in missing:
            print(json.dumps(command_for("npx", cli, item, yes)))
            print(f"Retain the pinned upstream license as {SKILL_ROOTS[cli]}/{item['name']}/UPSTREAM-LICENSE")
        return 0
    if mode != "install":
        raise InstallError(f"Unknown mode: {mode}")
    if not missing:
        return 0
    node, npx = shutil.which("node"), shutil.which("npx")
    if not node or not npx:
        raise InstallError("Installation needs Node.js >=22.20 and npx. Install them yourself, then rerun; generation itself needs neither.")
    version = subprocess.run([node, "--version"], check=True, capture_output=True, text=True).stdout.strip()
    match = re.fullmatch(r"v?(\d+)\.(\d+)\.(\d+)(?:[-+].*)?", version)
    if not match or tuple(map(int, match.groups())) < (22, 20, 0):
        raise InstallError(f"Node.js >=22.20 required; found {version}")
    # Preflight every destination and fetch notices before invoking any installer.
    for item, _ in missing:
        checked_path(project, f".agents/skills/{item['name']}")
    licenses = [(item, target, upstream_license(item)) for item, target in missing]
    for item, target, license_text in licenses:
        # Keep this outside the installer's output so failures and interruptions
        # cannot turn a partial SKILL.md into an apparently pre-existing skill.
        pending = pending_path(project, cli, item["name"])
        pending.parent.mkdir(parents=True, exist_ok=True)
        pending.write_text(json.dumps({"cli": cli, "name": item["name"],
                                       "source": item["source"], "revision": item["revision"]},
                                      indent=2) + "\n", encoding="utf-8")
        print(f"Installing {item['name']} with skills@{SKILLS_VERSION} into {project}", flush=True)
        result = subprocess.run(command_for(npx, cli, item, yes), cwd=project)
        if result.returncode:
            raise InstallError(f"Public skill installer failed for {item['name']} (exit {result.returncode}); inspect partial output before retrying")
        checked_path(project, f"{SKILL_ROOTS[cli]}/{item['name']}/SKILL.md")
        if not (target / "SKILL.md").is_file():
            raise InstallError(f"Installer reported success but {target}/SKILL.md is missing")
        notice = checked_path(project, f"{SKILL_ROOTS[cli]}/{item['name']}/UPSTREAM-LICENSE")
        if notice.exists() and notice.read_bytes() != license_text:
            raise InstallError(f"Existing upstream notice differs; preserved {notice}")
        notice.write_bytes(license_text)
        pending.unlink()
        print(f"{item['name']}: installed; restart/reload the CLI and verify skill discovery")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_project = Path(__file__).resolve().parent.parent if Path(__file__).parent.name == ".agent-team" else Path.cwd()
    parser.add_argument("--project", type=Path, default=default_project, help="Target project with .agent-team/public-skills.json")
    parser.add_argument("--skill", dest="only", help="Limit to one declared public skill")
    modes = parser.add_mutually_exclusive_group()
    for mode in ("list", "check", "dry-run", "install"):
        modes.add_argument(f"--{mode}", dest="mode", action="store_const", const=mode, help=f"{mode} optional public skills")
    parser.set_defaults(mode="list")
    parser.add_argument("--yes", action="store_true", help="Also accept the upstream skills CLI's confirmation prompts")
    args = parser.parse_args()
    try:
        return run(**vars(args))
    except (InstallError, OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
