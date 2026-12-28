#!/usr/bin/env python3
"""Check selected CLI resources in disposable projects without model requests."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from knit.render import render_pack
from knit.sources import load_sources
from knit.validation import PackError

ROOT = Path(__file__).resolve().parents[1]


def inspect_cli(project, cli, pack):
    if cli == "claude":
        # Bare folders can return success and no inventory. Only wrap the
        # generated agent and skill directories, never the user's configuration.
        folder = project / ".claude"
        manifest = folder / ".claude-plugin/plugin.json"
        manifest.parent.mkdir()
        manifest.write_text(json.dumps({
            "name": "knitagents-fixture", "version": "0.1.0",
            "description": "Temporary validation fixture", "author": {"name": "KnitAgents"}
        }), encoding="utf-8")
        command = ["claude", "plugin", "validate", str(folder), "--strict", "--json"]
    elif cli == "antigravity":
        command = ["agy", "agents"]
    elif cli == "opencode":
        command = ["opencode", "debug", "agents"]
    else:
        command = ["codex", "debug", "prompt-input", "Check startup"]
    # Startup context may contain private user settings. Report counts only.
    process = subprocess.run(command, cwd=project, capture_output=True, timeout=60)
    if process.returncode:
        raise PackError(f"{cli} inspection exited {process.returncode}")
    if cli == "antigravity":
        text = process.stdout.decode("utf-8", errors="replace")
        missing = [name for name in pack["agents"] if name not in text]
        if missing:
            raise PackError(f"Antigravity agent inventory missing: {', '.join(missing)}")
        return f"native agent inventory verified ({len(pack['agents'])} agents)"
    report = json.loads(process.stdout)
    if cli == "opencode":
        by_id = {item.get("id"): item for item in report if isinstance(item, dict)}
        missing = [name for name in pack["agents"] if name not in by_id]
        if missing:
            raise PackError(f"OpenCode agent inventory missing: {', '.join(missing)}")
        for name in pack["agents"]:
            expected_mode = "primary" if name == "project-manager" else ("all" if name == "release-manager" else "subagent")
            if by_id[name].get("mode") != expected_mode:
                raise PackError(f"OpenCode agent {name} mode mismatch: {by_id[name].get('mode')!r} != {expected_mode!r}")
        return f"native agent inventory verified ({len(pack['agents'])} agents)"
    if cli == "claude":
        provided = report.get("provides") or {}
        for key in ("agents", "skills"):
            expected = {"knitagents-fixture:" + name for name in pack[key]}
            if not report.get("success") or set(provided.get(key, [])) != expected:
                raise PackError(f"Claude plugin inventory mismatch for {key}")
        return f"plugin inventory verified ({len(pack['agents'])} agents, {len(pack['skills'])} skills)"

    context = json.dumps(report, ensure_ascii=False)
    entry = (project / "AGENTS.md").read_text(encoding="utf-8").strip()
    if json.dumps(entry, ensure_ascii=False)[1:-1] not in context:
        raise PackError("Codex startup context missing project entry")
    for name in pack["skills"]:
        if f"/{name}/SKILL.md" not in context:
            raise PackError(f"Codex startup context missing skill path: {name}")
    return f"startup entry and {len(pack['skills'])} skill paths present"


def verify(cli):
    agents, skills, domains, policy, public = load_sources(ROOT)
    for name, domain in domains.items():
        files = render_pack(ROOT, cli, domain, agents, skills, policy, public)
        with tempfile.TemporaryDirectory(prefix="knit-verify-") as temp:
            project = Path(temp) / "project"
            for filename, data in files.items():
                dest = Path(temp) / filename
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data)
            pack = json.loads(files[f"project/.agent-team/clis/{cli}/pack.json"])
            print(f"{cli}/{name}: {inspect_cli(project, cli, pack)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cli", choices=("claude", "codex", "antigravity", "opencode"), required=True)
    try:
        verify(parser.parse_args().cli)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        sys.exit(f"error: {exc}")
