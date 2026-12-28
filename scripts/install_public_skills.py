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
AGENTS = {"claude": "claude-code", "codex": "codex", "grok": "grok", "antigravity": "antigravity", "opencode": "opencode"}
SKILL_ROOTS = {"claude": ".claude/skills", "codex": ".agents/skills", "grok": ".agents/skills", "antigravity": ".agents/skills", "opencode": ".agents/skills"}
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
    root = SKILL_ROOTS[cli]
    return checked_path(project, f".agent-team/public-skill-installs/{root}/{name}.pending.json")


def records_for(project, cli, name):
    # Claude's installer can touch both its native and universal directories.
    roots = {SKILL_ROOTS[cli], ".agents/skills"}
    for tool, root in SKILL_ROOTS.items():
        if root in roots:
            yield checked_path(project, f".agent-team/public-skill-installs/{tool}/{name}.pending.json")
    for root in sorted(roots):
        yield checked_path(project, f".agent-team/public-skill-installs/{root}/{name}.pending.json")


def load_manifest(project, cli=None):
    manifests = {}
    for tool in AGENTS:
        path = checked_path(project, f".agent-team/clis/{tool}/public-skills.json")
        if path.exists():
            manifests[tool] = path
    legacy = checked_path(project, ".agent-team/public-skills.json")
    if legacy.is_file():
        old = json.loads(legacy.read_text(encoding="utf-8"))
        if not isinstance(old, dict) or old.get("cli") not in AGENTS:
            raise InstallError(f"Invalid legacy manifest: {legacy}")
        manifests.setdefault(old["cli"], legacy)
    if not manifests:
        raise InstallError("No public-skills.json found in this project")
    if cli is None:
        if len(manifests) > 1:
            raise InstallError("Multiple CLI packs found. Specify --cli " + " or ".join(sorted(manifests)))
        cli = next(iter(manifests))
    if cli not in manifests:
        raise InstallError(f"No public-skills.json for {cli}")
    path = manifests[cli]
    data = json.loads(path.read_text(encoding="utf-8"))
    if (not isinstance(data, dict) or data.get("schema_version") != 1 or data.get("cli") != cli
            or data.get("skill_dir", SKILL_ROOTS[cli]) != SKILL_ROOTS[cli]
            or not isinstance(data.get("skills"), list)):
        raise InstallError(f"Invalid public-skills manifest: {path}")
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
        if not isinstance(item.get("required_files", []), list):
            raise InstallError(f"Invalid required_files for {name}")
        for resource in item.get("required_files", []):
            checked_path(project, resource)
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


def run(project, mode="list", only=None, yes=False, cli=None):
    project = Path(project).resolve()
    manifest = load_manifest(project, cli)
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
        shared = checked_path(project, f".agents/skills/{item['name']}")
        records = list(records_for(project, cli, item["name"]))
        for pending in records:
            if pending.exists() and not pending.is_file():
                raise InstallError(f"Expected an installation record file: {pending}")
            if pending.exists() and (target.exists() or shared.exists()):
                raise InstallError(
                    f"Unfinished installation for {item['name']}: inspect and move aside partial "
                    f"output at {target} and {shared} before retrying. Installation record: {pending}"
                )
        if target.exists():
            if not target.is_dir():
                raise InstallError(f"Existing conflicting skill preserved: {target}")
            skill = checked_path(target, "SKILL.md")
            if not skill.is_file() or not skill.stat().st_size:
                raise InstallError(f"Existing incomplete/conflicting skill preserved: {target}")
            print(f"{item['name']}: present; existing source/revision not verified, files preserved")
        else:
            if shared.exists():
                raise InstallError(f"Existing shared skill preserved: {shared}. Review it before installing {target}")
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
    licenses = [(item, target, upstream_license(item)) for item, target in missing]
    for item, target, license_text in licenses:
        # Keep this outside the installer's output so failures and interruptions
        # cannot turn a partial SKILL.md into an apparently pre-existing skill.
        pending = pending_path(project, cli, item["name"])
        records = list(records_for(project, cli, item["name"]))
        record = {"cli": cli, "name": item["name"], "source": item["source"], "revision": item["revision"]}
        markers = {pending, pending_path(project, "codex", item["name"])}
        for marker in sorted(markers):
            marker.parent.mkdir(parents=True, exist_ok=True)
            marker.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
        print(f"Installing {item['name']} with skills@{SKILLS_VERSION} into {project}", flush=True)
        result = subprocess.run(command_for(npx, cli, item, yes), cwd=project)
        if result.returncode:
            raise InstallError(f"Public skill installer failed for {item['name']} (exit {result.returncode}); inspect partial output before retrying")
        shared = checked_path(project, f".agents/skills/{item['name']}")
        for folder in {target, shared}:
            if folder != target and not folder.exists():
                continue
            root = folder.relative_to(project).as_posix()
            for resource in ["SKILL.md", *item.get("required_files", [])]:
                path = checked_path(project, f"{root}/{resource}")
                if not path.is_file() or not path.stat().st_size:
                    raise InstallError(f"Installer reported success but {path} is missing or empty")
            notice = checked_path(project, f"{root}/UPSTREAM-LICENSE")
            if notice.exists():
                if notice.read_bytes() != license_text:
                    raise InstallError(f"Existing upstream notice differs; preserved {notice}")
            else:
                notice.write_bytes(license_text)
        for marker in records:
            marker.unlink(missing_ok=True)
        print(f"{item['name']}: installed; restart/reload the CLI and verify skill discovery")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_project = Path(__file__).resolve().parent.parent if Path(__file__).parent.name == ".agent-team" else Path.cwd()
    parser.add_argument("--cli", choices=AGENTS, help="Required when more than one CLI pack is installed")
    parser.add_argument("--project", type=Path, default=default_project, help="Target project containing KnitAgents metadata")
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
