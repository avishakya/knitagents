"""Build detached projects in memory."""
import json
import tomllib

from .sources import settings_for
from .validation import PackError, adapter_for, check_paths, json_text, relative, safe_path, tree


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
    if cli == "antigravity":
        values = {
            "name": data["name"],
            "description": data["description"],
            "skills": [f"//.agents/skills/{skill}" for skill in skills],
        }
        if settings.get("model") is not None:
            values["model"] = settings["model"]
        return "---\n" + "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in values.items()) + "\n---\n\n" + instructions
    if cli == "opencode":
        mode = "primary" if data["name"] == "project-manager" else ("all" if data["name"] == "release-manager" else "subagent")
        values = {
            "name": data["name"],
            "description": data["description"],
            "mode": mode,
        }
        if settings.get("model") is not None:
            model = settings["model"]
            if settings.get("effort") and "#" not in model:
                model = f"{model}#{settings['effort']}"
            values["model"] = model
        return "---\n" + "\n".join(f"{key}: {json.dumps(value, ensure_ascii=False)}" for key, value in values.items()) + "\n---\n\n" + instructions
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
    adapter = adapter_for(root, cli)
    metadata = f".agent-team/clis/{cli}"
    files = {}

    def put(path, value):
        relative(path)
        if path in files:
            raise PackError(f"{cli}/adapter.json: output collision at {path}")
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
            body += f"Read `{metadata}/public-skills.json` for pinned sources. Installation is user-run with "
            body += f"`python3 .agent-team/install_public_skills.py --cli {cli} --install`; do not install software automatically.\n\n"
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
    put(f"project/{metadata}/public-skills.json", json_text(public_manifest))
    put("project/.agent-team/install_public_skills.py", safe_path(root, "scripts/install_public_skills.py").read_bytes())
    entry = (root / "templates/entry.md").read_text(encoding="utf-8")
    entry += "\n## Available roles\n\n" + roster + "\n"
    put(f"project/{adapter['entry_file']}", entry)
    pack = {
        "schema_version": 1, "cli": cli, "project_type": domain["name"],
        "agents": domain["agents"], "skills": sorted(required_skills),
        "account_mode": policy["account_mode"], "skill_dir": adapter["skill_dir"],
        "model_policy": resolved, "capabilities": adapter["capabilities"],
        "license_file": ".agent-team/LICENSE",
        "notices_file": ".agent-team/THIRD_PARTY_NOTICES.md" if "THIRD_PARTY_NOTICES.md" in notices else None,
        "public_skills": sorted(public_dependencies),
    }
    put(f"project/{metadata}/pack.json", json_text(pack))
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
    elif cli == "antigravity":
        launch = "agy --agent project-manager"
    elif cli == "opencode":
        launch = "opencode --agent project-manager"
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
    put(f"project/{metadata}/setup.md", guide)
    check_paths(files, root / f"cli-adapters/{cli}/adapter.json")
    return files
