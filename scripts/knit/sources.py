"""Resolve the maintained library and effective model policy."""
import json
import re
from pathlib import PurePosixPath

from .validation import (CLIS, PackError, fields, names, read_json, relative,
                         safe_path, skill_header, slug, tree)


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
        path = folder / "agent.json"
        data = read_json(path)
        fields(path, data, {"name", "description", "policy", "skills"}, {"external_skills"})
        if data["name"] != name or not isinstance(data["description"], str) or not data["description"].strip():
            raise PackError(f"{path}: invalid name or description")
        names(path, "skills", data["skills"])
        names(path, "external_skills", data.get("external_skills", []), allow_empty=True)
        names(path, "policy", [data["policy"]])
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
                if name in public_skills or not isinstance(definition, dict) or set(definition) - {"required_files"} != required:
                    raise PackError(f"Duplicate or invalid public skill definition: {name}")
                if any(not isinstance(value, str) or not value.strip() for value in (definition[k] for k in required)):
                    raise PackError(f"Public skill fields must be nonempty strings: {name}")
                if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*/[A-Za-z0-9][A-Za-z0-9_.-]*", definition["source"]):
                    raise PackError(f"Invalid GitHub source for public skill {name}")
                if not re.fullmatch(r"[a-f0-9]{40}", definition["revision"]):
                    raise PackError(f"Public skill {name} needs a full pinned Git commit")
                relative(definition["license_path"])
                resources = definition.get("required_files", [])
                if not isinstance(resources, list):
                    raise PackError(f"{owner}/external-skills.json: invalid required_files for {name}")
                for resource in resources:
                    relative(resource)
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
                raise PackError(f"{name}/agent.json: Missing skill {skill!r} in skills")
        dependencies = data.get("external_skills", [])
        for skill in dependencies:
            if skill not in public_skills:
                raise PackError(f"{name}/agent.json: Unknown public skill {skill!r} in external_skills")
    if set(public_skills) & set(skills):
        raise PackError("Public and bundled skill names must not collide")
    domains = {}
    for folder in sorted((root / "project-types").iterdir()):
        if not folder.is_dir():
            continue
        path = folder / "project.json"
        name = slug(folder.name)
        data = read_json(path)
        fields(path, data, {"name", "title", "agents"})
        if data["name"] != name or not isinstance(data["title"], str) or not data["title"].strip():
            raise PackError(f"{path}: invalid name or title")
        names(path, "agents", data["agents"])
        for agent in data["agents"]:
            if agent not in agents:
                raise PackError(f"{path}: Unknown agent {agent!r} in agents")
        if "project-manager" not in data["agents"]:
            raise PackError(f"{path}: agents must include project-manager")
        data["instructions"] = safe_path(root, f"project-types/{name}/instructions.md").read_text(encoding="utf-8")
        if not data["instructions"].strip():
            raise PackError(f"{folder}/instructions.md: empty domain instructions")
        domains[name] = data
    if not domains:
        raise PackError("No project types found")
    path = root / "model-policies/default.json"
    policy = read_json(path)
    validate_policy(path, policy, agents)
    local = root / "model-policies/local.json"
    if local.exists():
        policy = merge(policy, read_json(local))
        validate_policy(local, policy, agents)
    return agents, skills, domains, policy, public_skills


def validate_policy(path, policy, agents):
    try:
        check_policy(policy, agents)
    except PackError as exc:
        raise PackError(f"{path}: {exc}") from exc


def check_policy(policy, agents):
    if not isinstance(policy, dict) or set(policy) != {"account_mode", "clis"}:
        raise PackError("Policy requires account_mode and clis; unknown fields are rejected")
    if not isinstance(policy["clis"], dict) or set(policy["clis"]) != set(CLIS):
        raise PackError(f"Policy must configure {', '.join(CLIS)} only")
    if policy["account_mode"] not in ("subscription", "api"):
        raise PackError("account_mode must be subscription or api")
    categories = {data["policy"] for data, _ in agents.values()}
    for cli, config in policy["clis"].items():
        if not isinstance(config, dict) or set(config) - {"categories", "agents"}:
            raise PackError(f"Unknown policy configuration fields for {cli}")
        if not isinstance(config.get("categories"), dict) or set(config["categories"]) != categories:
            raise PackError(f"Policy category names for {cli} must match agent policy categories")
        overrides = config.get("agents", {})
        if not isinstance(overrides, dict) or set(overrides) - set(agents):
            raise PackError(f"Unknown agent policy override in clis.{cli}.agents")
        for section in ("categories", "agents"):
            for key, value in config.get(section, {}).items():
                if not isinstance(value, dict):
                    raise PackError(f"clis.{cli}.{section}.{key} must be an object")
                if section == "categories" and set(value) != {"model", "effort"}:
                    raise PackError(f"clis.{cli}.{section}.{key} requires model and effort")
                check_setting(cli, f"{section}.{key}", value)


def check_setting(cli, key, value):
    if set(value) - {"model", "effort"}:
        raise PackError(f"Unknown model fields for {cli}/{key}")
    model = value.get("model")
    if model is not None and (not isinstance(model, str) or not model.strip()):
        raise PackError(f"Invalid model for {cli}/{key}")
    if value.get("effort") not in (None, "low", "medium", "high"):
        raise PackError(f"Unsupported effort for {cli}/{key}")
    if cli == "grok" and any(x is not None for x in value.values()):
        raise PackError(f"Grok per-role model/effort is unverified for {key}. Use session inheritance.")
    if cli == "antigravity" and value.get("effort") is not None:
        raise PackError(f"Antigravity per-role effort is unsupported in agent frontmatter for {key}. Use session --effort or null.")
    if cli == "opencode" and value.get("effort") is not None and value.get("model") is None:
        raise PackError(f"OpenCode per-role effort requires a provider/model string for {key} (rendered as provider/model#effort).")


def settings_for(policy, cli, name, data):
    config = policy["clis"][cli]
    setting = dict(config["categories"][data["policy"]])
    setting.update(config.get("agents", {}).get(name, {}))
    if cli == "claude" and setting.get("model") is None:
        setting["model"] = "inherit"
    return setting
