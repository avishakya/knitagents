#!/usr/bin/env python3
"""Render KnitAgents packs. Python 3.11+, no third-party dependencies."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import tomllib
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
CLIS = ("claude", "codex", "grok")
MANIFEST = ".generation-manifest.json"


class PackError(ValueError):
    """Invalid maintained source or unsafe generated destination."""


def json_text(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise PackError(f"Cannot read {path}: {exc}") from exc


def slug(value):
    if not isinstance(value, str) or not SLUG.fullmatch(value):
        raise PackError(f"Expected a lowercase identifier, got {value!r}")
    return value


def relative(value):
    if not isinstance(value, str) or "\\" in value:
        raise PackError(f"Unsafe relative path: {value!r}")
    path = PurePosixPath(value)
    if not value or path.is_absolute() or any(p in ("", ".", "..") for p in value.split("/")):
        raise PackError(f"Unsafe relative path: {value!r}")
    if ":" in value:
        raise PackError(f"Unsafe relative path: {value!r}")
    return path


def safe_path(base, name):
    result = base
    for part in relative(name).parts:
        if result.exists() and not result.is_dir():
            raise PackError(f"Expected directory, found file: {result}")
        result = result / part
        if result.is_symlink():
            raise PackError(f"Symlinks are not supported: {result}")
    return result


def tree(path):
    if not path.is_dir() or path.is_symlink():
        raise PackError(f"Missing directory or symlink source: {path}")
    result = {}
    for file in sorted(path.rglob("*")):
        if file.is_symlink():
            raise PackError(f"Symlink source: {file}")
        if file.is_file():
            result[file.relative_to(path).as_posix()] = file.read_bytes()
    return result


def skill_header(content, location):
    """Validate our portable frontmatter subset; JSON scalars are also valid YAML."""
    try:
        text = content.decode("utf-8").replace("\r\n", "\n")
        front, body = text.removeprefix("---\n").split("\n---\n", 1)
        if not text.startswith("---\n") or not body.strip():
            raise ValueError("missing frontmatter or body")
        fields = {}
        for line in front.splitlines():
            key, value = line.split(":", 1)
            if key in fields:
                raise ValueError("duplicate field")
            fields[key] = json.loads(value.strip())
        slug(fields["name"])
        if not isinstance(fields["description"], str) or not fields["description"].strip():
            raise ValueError("missing description")
        return fields
    except (ValueError, KeyError, UnicodeError) as exc:
        raise PackError(f"Invalid skill {location}: {exc}") from exc


def merge(base, changes):
    result = dict(base)
    for key, value in changes.items():
        result[key] = merge(result[key], value) if isinstance(value, dict) and isinstance(result.get(key), dict) else value
    return result


def load_sources(root):
    for name in ("global-agents", "project-types", "cli-adapters", "model-policies", "templates"):
        folder = safe_path(root, name)
        if not folder.is_dir():
            raise PackError(f"Missing source directory: {folder}")
        for path in folder.rglob("*"):
            if path.is_symlink():
                raise PackError(f"Symlink source: {path}")
    agents = {}
    for folder in sorted((root / "global-agents").iterdir()):
        if not folder.is_dir():
            continue
        name = slug(folder.name)
        data = read_json(safe_path(root, f"global-agents/{name}/agent.json"))
        if data.get("name") != name or not isinstance(data.get("description"), str) or not data["description"].strip():
            raise PackError(f"Invalid agent identity in {folder}")
        if not isinstance(data.get("skills"), list) or not data["skills"] or len(set(data["skills"])) != len(data["skills"]):
            raise PackError(f"Agent {name} needs unique skill dependencies")
        slug(data.get("policy"))
        files = tree(folder)
        if not files.get("instructions.md", b"").strip():
            raise PackError(f"Missing instructions for {name}")
        agents[name] = (data, files)
    if "project-manager" not in agents:
        raise PackError("The project-manager agent is required")
    skills = {}
    public_skills = {}
    for owner, (_, files) in agents.items():
        if "external-skills.json" in files:
            try:
                declared = json.loads(files["external-skills.json"])
            except (ValueError, UnicodeError) as exc:
                raise PackError(f"Invalid external-skills.json for {owner}: {exc}") from exc
            if not isinstance(declared, dict):
                raise PackError(f"External skill definitions for {owner} must be an object")
            for name, definition in declared.items():
                slug(name)
                required = {"source", "revision", "description", "license", "license_path"}
                if name in public_skills or not isinstance(definition, dict) or set(definition) != required:
                    raise PackError(f"Duplicate or invalid public skill definition: {name}")
                if any(not isinstance(value, str) or not value.strip() for value in definition.values()):
                    raise PackError(f"Public skill fields must be nonempty strings: {name}")
                if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9][A-Za-z0-9_.-]*", definition["source"]):
                    raise PackError(f"Invalid GitHub source for public skill {name}")
                if not re.fullmatch(r"[a-f0-9]{40}", definition["revision"]):
                    raise PackError(f"Public skill {name} needs a full pinned Git commit")
                relative(definition["license_path"])
                public_skills[name] = {"name": name, "owner": owner, **definition}
        for path, content in files.items():
            if not path.startswith("skills/") or not path.endswith("/SKILL.md"):
                continue
            parts = PurePosixPath(path).parts
            if len(parts) != 3:
                raise PackError(f"Skills must be direct children of {owner}/skills")
            name = slug(parts[1])
            header = skill_header(content, f"{owner}/{path}")
            if header["name"] != name or name in skills:
                raise PackError(f"Duplicate or mismatched skill name: {name}")
            prefix = f"skills/{name}/"
            skills[name] = (owner, {p.removeprefix(prefix): v for p, v in files.items() if p.startswith(prefix)})
    for name, (data, _) in agents.items():
        for skill in data["skills"]:
            if skill not in skills:
                raise PackError(f"Missing skill {skill!r}, required by {name}")
        dependencies = data.get("external_skills", [])
        if not isinstance(dependencies, list) or len(set(dependencies)) != len(dependencies):
            raise PackError(f"Invalid public skill references for {name}")
        for skill in dependencies:
            if skill not in public_skills:
                raise PackError(f"Unknown public skill {skill!r}, referenced by {name}")
    if set(public_skills) & set(skills):
        raise PackError("Public and bundled skill names must not collide")
    domains = {}
    for path in sorted((root / "project-types").glob("*/project.json")):
        name = slug(path.parent.name)
        data = read_json(safe_path(root, f"project-types/{name}/project.json"))
        if data.get("name") != name or not isinstance(data.get("agents"), list) or not data["agents"]:
            raise PackError(f"Invalid project type: {name}")
        if len(set(data["agents"])) != len(data["agents"]):
            raise PackError(f"Duplicate agents in {name}")
        for agent in data["agents"]:
            if agent not in agents:
                raise PackError(f"Unknown agent {agent!r} in {name}")
        if "project-manager" not in data["agents"]:
            raise PackError(f"Project type {name} needs a PM")
        data["instructions"] = safe_path(root, f"project-types/{name}/instructions.md").read_text(encoding="utf-8")
        domains[name] = data
    if not domains:
        raise PackError("No project types found")
    policy = read_json(root / "model-policies/default.json")
    local = root / "model-policies/local.json"
    if local.exists():
        if local.is_symlink():
            raise PackError("Model policy cannot be a symlink")
        policy = merge(policy, read_json(local))
    if not isinstance(policy, dict) or set(policy) != {"account_mode", "clis"}:
        raise PackError("Policy requires account_mode and clis; unknown fields are rejected")
    if not isinstance(policy["clis"], dict) or set(policy["clis"]) != set(CLIS):
        raise PackError("Policy must configure claude, codex and grok only")
    categories = {data["policy"] for data, _ in agents.values()}
    for cli, config in policy["clis"].items():
        if not isinstance(config, dict) or set(config) - {"categories", "agents"}:
            raise PackError(f"Unknown policy configuration fields for {cli}")
        if not isinstance(config.get("categories"), dict) or set(config["categories"]) != categories:
            raise PackError(f"Policy category names for {cli} must match agent policy categories")
        overrides = config.get("agents", {})
        if not isinstance(overrides, dict) or set(overrides) - set(agents):
            raise PackError(f"Unknown agent policy override for {cli}")
        for name, (data, _) in agents.items():
            settings_for(policy, cli, name, data)
    return agents, skills, domains, policy, public_skills


def settings_for(policy, cli, name, data):
    if policy.get("account_mode") not in ("subscription", "api"):
        raise PackError("account_mode must be subscription or api")
    try:
        config = policy["clis"][cli]
        setting = dict(config["categories"][data["policy"]])
        setting.update(config.get("agents", {}).get(name, {}))
        if set(setting) - {"model", "effort"}:
            raise PackError(f"Unknown model fields for {cli}/{name}")
        if setting.get("model") is not None and (not isinstance(setting["model"], str) or not setting["model"].strip()):
            raise PackError(f"Invalid model for {cli}/{name}")
        if setting.get("effort") not in (None, "low", "medium", "high"):
            raise PackError(f"Unsupported effort for {cli}/{name}")
        if cli == "grok" and (setting.get("model") is not None or setting.get("effort") is not None):
            raise PackError("Grok per-role model/effort emission is unverified. Keep them null and use the documented session override.")
        if cli == "claude" and setting.get("model") is None:
            setting["model"] = "inherit"
        return setting
    except (KeyError, TypeError) as exc:
        raise PackError(f"Missing model policy for {cli}/{name}: {exc}") from exc


def toml_scalar(value):
    # JSON basic strings/arrays are a valid subset of TOML for these values.
    return json.dumps(value, ensure_ascii=False)


def render_agent(cli, data, instructions, settings, skills):
    if cli == "codex":
        values = {"name": data["name"], "description": data["description"], "developer_instructions": instructions}
        if settings.get("model"):
            values["model"] = settings["model"]
        if settings.get("effort"):
            values["model_reasoning_effort"] = settings["effort"]
        rendered = "\n".join(f"{key} = {toml_scalar(value)}" for key, value in values.items()) + "\n"
        tomllib.loads(rendered)
        return rendered
    values = {"name": data["name"], "description": data["description"], "skills": skills}
    if cli == "claude":
        values.update({key: value for key, value in settings.items() if value is not None})
    return "---\n" + "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in values.items()) + "\n---\n\n" + instructions


def distribution_notices(root):
    notices = {}
    for name in ("LICENSE", "THIRD_PARTY_NOTICES.md"):
        path = safe_path(root, name)
        if not path.exists():
            if name == "LICENSE":
                raise PackError("Missing LICENSE: generated packs must retain the source license")
            continue
        if not path.is_file():
            raise PackError(f"Expected a notice file: {path}")
        content = path.read_bytes()
        if not content.strip():
            raise PackError(f"Empty license/notice file: {path}")
        notices[name] = content
    return notices


def render_pack(root, cli, domain, agents, skills, policy, public_skills):
    adapter = read_json(root / f"cli-adapters/{cli}/adapter.json")
    for key in ("agent_dir", "skill_dir", "entry_file"):
        relative(adapter[key])
    if adapter["extension"] not in ("md", "toml"):
        raise PackError(f"Unsupported adapter extension: {cli}")
    files = {}

    def put(path, value):
        relative(path)
        if path in files:
            raise PackError(f"Output collision: {path}")
        files[path] = value.encode("utf-8") if isinstance(value, str) else value

    notices = distribution_notices(root)
    for name, content in notices.items():
        put(f"project/.agent-team/{name}", content)
    for path, content in tree(root / "templates/dev-docs").items():
        put(f"project/dev-docs/{path}", content)
    workflow = (root / "templates/workflow.md").read_text(encoding="utf-8")
    put("project/.agent-team/workflow.md", workflow)
    put("project/.agent-team/domain.md", domain["instructions"])
    resolved = {}
    required_skills = set()
    public_dependencies = {}
    contract = (root / "templates/worker-contract.md").read_text(encoding="utf-8")
    roster = "\n".join(f"- `{name}`: {agents[name][0]['description']}" for name in domain["agents"])
    for name in domain["agents"]:
        data, source = agents[name]
        settings = settings_for(policy, cli, name, data)
        resolved[name] = settings
        required_skills.update(data["skills"])
        body = source["instructions.md"].decode("utf-8").rstrip() + "\n\n"
        body += "Read `.agent-team/workflow.md` and `.agent-team/domain.md` before work. "
        body += "Paths in this definition are relative to the target project root. "
        body += f"Role resources: `.agent-team/roles/{name}/`.\n\n"
        body += "Required skills: " + ", ".join(f"`{s}`" for s in data["skills"]) + ".\n"
        body += f"Skill files: `{adapter['skill_dir']}/<skill-name>/SKILL.md`. Read the relevant skill if native invocation is unavailable.\n\n"
        for dependency in data.get("external_skills", []):
            public_dependencies.setdefault(dependency, []).append(name)
        if data.get("external_skills"):
            body += "Optional public skills: " + ", ".join(f"`{skill}`" for skill in data["external_skills"]) + ". "
            body += "Use them when installed and relevant; otherwise follow the bundled workflow. "
            body += "Read `.agent-team/public-skills.json` for pinned sources. Installation is user-run with "
            body += "`python3 .agent-team/install_public_skills.py --install`; do not install software automatically.\n\n"
        if name == "project-manager":
            body += "Available specialist roles:\n\n" + roster + "\n"
        else:
            body += contract
        put(f"project/{adapter['agent_dir']}/{name}.{adapter['extension']}", render_agent(cli, data, body, settings, data["skills"]))
        for path, content in source.items():
            if path == "instructions.md" or path.startswith("references/"):
                put(f"project/.agent-team/roles/{name}/{path}", content)
    for skill in sorted(required_skills):
        for path, content in skills[skill][1].items():
            put(f"project/{adapter['skill_dir']}/{skill}/{path}", content)
    public_manifest = {"schema_version": 1, "cli": cli,
                       "skill_dir": ".claude/skills" if cli == "claude" else ".agents/skills", "skills": [
        {**public_skills[name], "used_by": sorted(owners), "optional": True}
        for name, owners in sorted(public_dependencies.items())
    ]}
    put("project/.agent-team/public-skills.json", json_text(public_manifest))
    put("project/.agent-team/install_public_skills.py", safe_path(root, "scripts/install_public_skills.py").read_bytes())
    entry = (root / "templates/entry.md").read_text(encoding="utf-8")
    entry += "\n## Available roles\n\n" + roster + "\n\n## Domain\n\n" + domain["instructions"]
    put(f"project/{adapter['entry_file']}", entry)
    pack = {"schema_version": 1, "cli": cli, "project_type": domain["name"], "agents": domain["agents"], "skills": sorted(required_skills), "account_mode": policy["account_mode"], "skill_dir": adapter["skill_dir"], "model_policy": resolved, "capabilities": adapter["capabilities"]}
    pack["license_file"] = ".agent-team/LICENSE"
    pack["notices_file"] = ".agent-team/THIRD_PARTY_NOTICES.md" if "THIRD_PARTY_NOTICES.md" in notices else None
    pack["public_skills"] = sorted(public_dependencies)
    put("project/.agent-team/pack.json", json_text(pack))
    pm = resolved["project-manager"]
    if cli == "claude":
        launch = "claude --agent project-manager"
        main_config = {"agent": "project-manager", "model": pm["model"]}
        if pm.get("effort"):
            launch += f" --effort {pm['effort']}"
        put("project/.claude/settings.json", json_text(main_config))
    elif cli == "codex":
        launch = "codex"
        config = "# Merge these keys into existing configuration; do not replace it.\n"
        if pm.get("model"):
            config += f"model = {toml_scalar(pm['model'])}\n"
        if pm.get("effort"):
            config += f"model_reasoning_effort = {toml_scalar(pm['effort'])}\n"
        put("project/.codex/config.toml", config)
    else:
        launch = "grok"
    guide = (root / "templates/setup.md").read_text(encoding="utf-8")
    guide = guide.replace("{{CLI}}", cli).replace("{{DOMAIN}}", domain["name"]).replace("{{LAUNCH}}", launch)
    guide += "\n" + (root / f"cli-adapters/{cli}/setup.md").read_text(encoding="utf-8")
    guide += "\n## Generated model assignments\n\n| Agent | Model | Effort |\n|---|---|---|\n"
    for name, setting in resolved.items():
        guide += f"| {name} | {setting.get('model') or 'session inheritance'} | {setting.get('effort') or 'session inheritance'} |\n"
    guide += f"\nAccount intent: **{policy['account_mode']}**. The generator does not change login state, billing, or provider credentials.\n"
    put("README.md", guide)
    put("project/AGENT-TEAM-SETUP.md", guide)
    return files


def digest(data):
    return hashlib.sha256(data).hexdigest()


def changes_for(base, expected, force=False):
    manifest_path = safe_path(base, MANIFEST)
    old = {}
    if manifest_path.exists():
        manifest = read_json(manifest_path)
        if not isinstance(manifest, dict) or manifest.get("schema_version") != 1 or not isinstance(manifest.get("files"), dict):
            raise PackError(f"Invalid output manifest: {manifest_path}")
        old = manifest["files"]
        for path, checksum in old.items():
            relative(path)
            if not re.fullmatch(r"[0-9a-f]{64}", str(checksum)):
                raise PackError(f"Invalid checksum in {manifest_path}")
    writes, deletes = {}, []
    for name in sorted(set(old) | set(expected)):
        path = safe_path(base, name)
        if path.exists() and not path.is_file():
            raise PackError(f"Expected file, found directory: {path}")
        current = path.read_bytes() if path.exists() else None
        desired = expected.get(name)
        if current == desired:
            continue
        if current is not None:
            owned = name in old
            modified = not owned or digest(current) != old[name]
            if modified and not force:
                raise PackError(f"Refusing to replace modified/unmanaged output {path}; move it or use --force for generated output only")
        if desired is None:
            if current is not None:
                deletes.append(path)
        else:
            writes[path] = desired
    manifest_bytes = json_text({"schema_version": 1, "files": {name: digest(content) for name, content in sorted(expected.items())}}).encode("utf-8")
    if not manifest_path.exists() or manifest_path.read_bytes() != manifest_bytes:
        writes[manifest_path] = manifest_bytes
    return writes, deletes


def generate(root, *, cli=None, project_type=None, agent=None, check=False, dry_run=False, force=False):
    root = Path(root).resolve()
    agents, skills, domains, policy, public_skills = load_sources(root)
    if cli is not None and cli not in CLIS:
        raise PackError(f"Unknown CLI: {cli}")
    if project_type is not None and project_type not in domains:
        raise PackError(f"Unknown project type: {project_type}")
    if agent is not None and agent not in agents:
        raise PackError(f"Unknown agent: {agent}")
    jobs = []
    for tool in ([cli] if cli else CLIS):
        for name, domain in domains.items():
            if project_type and name != project_type:
                continue
            if agent and agent not in domain["agents"]:
                dependencies = {skill for role in domain["agents"] for skill in agents[role][0]["skills"]}
                public_dependencies = {skill for role in domain["agents"] for skill in agents[role][0].get("external_skills", [])}
                owns_bundled = any(skills[skill][0] == agent for skill in dependencies)
                owns_public = any(public_skills[skill]["owner"] == agent for skill in public_dependencies)
                if not owns_bundled and not owns_public:
                    continue
            base = safe_path(root, f"{tool}/{name}")
            expected = render_pack(root, tool, domain, agents, skills, policy, public_skills)
            writes, deletes = changes_for(base, expected, force)
            jobs.append((tool, name, writes, deletes))
    if not jobs:
        raise PackError("No packs match this selection")
    dirty = False
    for tool, name, writes, deletes in jobs:
        dirty |= bool(writes or deletes)
        print(f"{tool}/{name}: {len(writes)} write(s), {len(deletes)} removal(s)")
        if check or dry_run:
            continue
        for path in deletes:
            path.unlink()
        for path, content in writes.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    return 1 if check and dirty else 0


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
    except (PackError, OSError, TypeError, KeyError, AttributeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
