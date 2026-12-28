"""Behavioral checks use isolated scaffold copies; no model requests or target edits."""

import contextlib
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from unittest.mock import patch


SOURCE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("generator", SOURCE / "scripts/generate_agent_files.py")
generator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generator)


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def metadata(project, filename="pack.json"):
    return project / ".agent-team/clis" / project.parents[1].name / filename


def write(path, value):
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def hashes(path):
    return {p.relative_to(path).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in path.rglob("*") if p.is_file()}


class GeneratorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="agent scaffold with spaces ")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        for folder in ("global-agents", "project-types", "cli-adapters", "model-policies", "templates", "scripts"):
            shutil.copytree(SOURCE / folder, self.root / folder, ignore=shutil.ignore_patterns("__pycache__", "local.json"))
        for name in ("generate_agent_files.sh", "generate_agent_files.bat", ".gitignore", "LICENSE", "THIRD_PARTY_NOTICES.md"):
            shutil.copy2(SOURCE / name, self.root / name)

    def generate(self, **kwargs):
        with contextlib.redirect_stdout(io.StringIO()):
            return generator.generate(self.root, **kwargs)

    def packs(self):
        return sorted(p for cli in generator.CLIS for p in (self.root / generator.OUTPUT_DIR / cli).glob("*/project"))

    def test_all_packs_are_self_contained_and_native_formats_parse(self):
        self.assertEqual(self.generate(), 0)
        self.assertEqual(len(self.packs()), 25)
        for project in self.packs():
            pack = read(metadata(project))
            self.assertEqual(pack["account_mode"], "subscription")
            self.assertEqual(len(pack["agents"]), len(set(pack["agents"])))
            self.assertIn("project-manager", pack["agents"])
            self.assertTrue((project / "dev-docs/dev/task-board.md").is_file())
            self.assertTrue((project / "dev-docs/docs/architecture.md").is_file())
            self.assertTrue((metadata(project, "setup.md")).is_file())
            cli = pack["cli"]
            adapter = read(self.root / f"cli-adapters/{cli}/adapter.json")
            entry = (project / adapter["entry_file"]).read_text()
            self.assertIn("main session", entry)
            for name in pack["agents"]:
                file = project / adapter["agent_dir"] / f"{name}.{adapter['extension']}"
                if cli == "codex":
                    data = tomllib.loads(file.read_text())
                    self.assertEqual(data["name"], name)
                    self.assertTrue(data["developer_instructions"].strip())
                elif cli == "opencode":
                    data = generator.skill_header(file.read_bytes(), file)
                    self.assertTrue(data["description"].strip())
                    expected_mode = "primary" if name == "project-manager" else ("all" if name == "release-manager" else "subagent")
                    self.assertEqual(data["mode"], expected_mode)
                    self.assertNotIn("model", data)
                    self.assertNotIn("effort", data)
                else:
                    data = generator.skill_header(file.read_bytes(), file)
                    self.assertEqual(data["name"], name)
                    for skill in data["skills"]:
                        if cli == "antigravity":
                            self.assertTrue(skill.startswith("//.agents/skills/"))
                            skill_name = skill.removeprefix("//.agents/skills/")
                        else:
                            skill_name = skill
                        self.assertTrue((project / adapter["skill_dir"] / skill_name / "SKILL.md").is_file())
                    if cli == "grok":
                        self.assertNotIn("model", data)
                        self.assertNotIn("effort", data)
                    elif cli == "antigravity":
                        self.assertIn("model", data)
                        self.assertNotIn("effort", data)
                self.assertTrue((project / f".agent-team/roles/{name}/instructions.md").is_file())
            for file in project.rglob("*"):
                if file.is_file():
                    content = file.read_text()
                    self.assertNotIn(str(self.root), content)
                    self.assertNotIn("global-agents/", content)
                    self.assertNotIn("{{CLI}}", content)
                    self.assertNotIn("{{LAUNCH}}", content)

    def test_regeneration_is_deterministic_and_does_not_rewrite(self):
        self.generate()
        before = hashes(self.root)
        mtime = {p: p.stat().st_mtime_ns for project in self.packs() for p in project.rglob("*") if p.is_file()}
        self.assertEqual(self.generate(), 0)
        self.assertEqual(self.generate(check=True), 0)
        self.assertEqual(hashes(self.root), before)
        self.assertTrue(all(p.stat().st_mtime_ns == value for p, value in mtime.items()))

    def test_detached_packs_retain_exact_license_and_notices(self):
        self.generate()
        for project in self.packs():
            pack = read(metadata(project))
            with tempfile.TemporaryDirectory(prefix="detached project ") as target:
                copied = Path(target) / "application"
                shutil.copytree(project, copied)
                self.assertEqual((copied / pack["license_file"]).read_bytes(), (self.root / "LICENSE").read_bytes())
                self.assertEqual((copied / pack["notices_file"]).read_bytes(), (self.root / "THIRD_PARTY_NOTICES.md").read_bytes())

    def test_notice_update_reaches_all_packs_and_check_detects_staleness(self):
        self.generate()
        notice = self.root / "THIRD_PARTY_NOTICES.md"
        notice.write_text(notice.read_text() + "\nAdditional fixture attribution.\n")
        self.assertEqual(self.generate(check=True), 1)
        self.generate()
        self.assertEqual(self.generate(check=True), 0)
        for project in self.packs():
            self.assertEqual((project / ".agent-team/THIRD_PARTY_NOTICES.md").read_bytes(), notice.read_bytes())

    def test_missing_or_empty_license_blocks_generation_without_output(self):
        license_file = self.root / "LICENSE"
        license_file.unlink()
        with self.assertRaisesRegex(generator.PackError, "Missing LICENSE"):
            self.generate()
        self.assertEqual(self.packs(), [])
        license_file.write_text("\n")
        with self.assertRaisesRegex(generator.PackError, "Empty license"):
            self.generate()
        self.assertEqual(self.packs(), [])

    def test_removed_optional_notice_is_cleaned_from_owned_output(self):
        self.generate(cli="codex", project_type="web-dev")
        (self.root / "THIRD_PARTY_NOTICES.md").unlink()
        self.generate(cli="codex", project_type="web-dev")
        project = self.root / "dist/codex/web-dev/project"
        self.assertFalse((project / ".agent-team/THIRD_PARTY_NOTICES.md").exists())
        self.assertIsNone(read(metadata(project))["notices_file"])
        self.assertTrue((project / ".agent-team/LICENSE").is_file())

    @unittest.skipIf(os.name == "nt", "Symlink permissions differ on Windows")
    def test_symlink_license_is_rejected_before_output(self):
        license_file = self.root / "LICENSE"
        license_file.unlink()
        license_file.symlink_to(self.root / "THIRD_PARTY_NOTICES.md")
        with self.assertRaisesRegex(generator.PackError, "Symlink"):
            self.generate()
        self.assertEqual(self.packs(), [])

    def test_dry_run_and_missing_check_do_not_write(self):
        before = hashes(self.root)
        self.assertEqual(self.generate(dry_run=True), 0)
        self.assertEqual(self.generate(check=True), 1)
        self.assertEqual(hashes(self.root), before)
        self.assertEqual(self.packs(), [])

    def test_combined_selection_generates_only_matching_pack(self):
        self.generate(cli="codex", project_type="web-dev", agent="frontend")
        self.assertEqual([p.relative_to(self.root).as_posix() for p in self.packs()], ["dist/codex/web-dev/project"])

    def test_agent_update_rebuilds_affected_packs_only(self):
        self.generate()
        before = {p: hashes(p) for p in self.packs()}
        source = self.root / "global-agents/backend/instructions.md"
        source.write_text(source.read_text() + "\nAdditional integration requirement.\n")
        self.generate(agent="backend")
        for pack, previous in before.items():
            changed = hashes(pack) != previous
            self.assertEqual(changed, pack.parent.name in ("web-dev", "mobile-dev", "desktop-dev"))

    def test_skill_dependency_works_without_owner_in_roster(self):
        meta = self.root / "global-agents/researcher/agent.json"
        data = read(meta)
        data["skills"].append("frontend-interface-delivery")
        write(meta, data)
        self.generate(cli="claude", project_type="content-writing")
        project = self.root / "dist/claude/content-writing/project"
        self.assertNotIn("frontend", read(metadata(project))["agents"])
        self.assertTrue((project / ".claude/skills/frontend-interface-delivery/SKILL.md").is_file())

    def test_agent_selection_updates_consumers_of_its_owned_skills(self):
        meta = self.root / "global-agents/researcher/agent.json"
        data = read(meta)
        data["skills"].append("frontend-interface-delivery")
        write(meta, data)
        self.generate()
        source = self.root / "global-agents/frontend/skills/frontend-interface-delivery/SKILL.md"
        source.write_text(source.read_text() + "\nAdditional shared verification step.\n")
        self.generate(agent="frontend")
        for project in self.packs():
            pack = read(metadata(project))
            self.assertEqual((project / pack["skill_dir"] / "frontend-interface-delivery/SKILL.md").read_bytes(), source.read_bytes())
        self.assertEqual(self.generate(check=True), 0)

    def test_supporting_skill_and_role_resources_are_copied(self):
        asset = self.root / "global-agents/qa/skills/qa-acceptance-review/assets/example.bin"
        asset.parent.mkdir()
        asset.write_bytes(bytes(range(256)))
        self.generate(cli="codex", project_type="web-dev")
        project = self.root / "dist/codex/web-dev/project"
        self.assertEqual((project / ".agents/skills/qa-acceptance-review/assets/example.bin").read_bytes(), asset.read_bytes())
        self.assertTrue((project / ".agent-team/roles/project-manager/references/handoff-checklist.md").is_file())
        self.assertTrue((project / ".agents/skills/qa-acceptance-review/references/report-format.md").is_file())

    def test_windows_skill_line_endings_are_accepted_and_preserved(self):
        source = self.root / "global-agents/frontend/skills/frontend-interface-delivery/SKILL.md"
        content = source.read_bytes().replace(b"\n", b"\r\n")
        source.write_bytes(content)
        self.generate(cli="claude", project_type="web-dev")
        self.assertEqual((self.root / "dist/claude/web-dev/project/.claude/skills/frontend-interface-delivery/SKILL.md").read_bytes(), content)

    def test_missing_dependency_and_duplicate_skill_fail_before_output(self):
        meta = self.root / "global-agents/researcher/agent.json"
        original = read(meta)
        broken = dict(original, skills=["missing-skill"])
        write(meta, broken)
        with self.assertRaisesRegex(generator.PackError, "Missing skill"):
            self.generate()
        self.assertEqual(self.packs(), [])
        write(meta, original)
        shutil.copytree(self.root / "global-agents/qa/skills/qa-acceptance-review", self.root / "global-agents/researcher/skills/qa-acceptance-review")
        with self.assertRaisesRegex(generator.PackError, "Duplicate"):
            self.generate()
        self.assertEqual(self.packs(), [])

    def test_unknown_selections_are_errors(self):
        for kwargs in ({"cli": "other"}, {"project_type": "other"}, {"agent": "other"}, {"project_type": "content-writing", "agent": "backend"}):
            with self.subTest(kwargs=kwargs), self.assertRaises(generator.PackError):
                self.generate(**kwargs)
        self.assertEqual(self.packs(), [])

    def test_public_dependencies_are_scoped_optional_and_available_in_detached_pack(self):
        self.generate()
        for project in self.packs():
            manifest = read(metadata(project, "public-skills.json"))
            self.assertTrue((project / ".agent-team/install_public_skills.py").is_file())
            names = [item["name"] for item in manifest["skills"]]
            self.assertEqual(names, [] if project.parent.name == "content-writing" else ["ui-ux-pro-max"])
            self.assertFalse((project / manifest["skill_dir"] / "ui-ux-pro-max").exists())
        with tempfile.TemporaryDirectory(prefix="detached public skills ") as target:
            project = Path(target) / "application"
            shutil.copytree(self.root / "dist/claude/web-dev/project", project)
            result = subprocess.run([sys.executable, str(project / ".agent-team/install_public_skills.py"), "--list"], cwd=self.root.parent, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("ui-ux-pro-max", result.stdout)

    def test_public_dependency_owner_changes_rebuild_consumers_without_owner_role(self):
        meta = self.root / "global-agents/researcher/agent.json"
        data = read(meta)
        data["external_skills"] = ["ui-ux-pro-max"]
        write(meta, data)
        self.generate()
        definition = self.root / "global-agents/designer/external-skills.json"
        data = read(definition)
        data["ui-ux-pro-max"]["revision"] = "b" * 40
        write(definition, data)
        self.generate(agent="designer")
        self.assertEqual(self.generate(check=True), 0)
        manifest = read(self.root / "dist/codex/content-writing/project/.agent-team/clis/codex/public-skills.json")
        self.assertEqual(manifest["skills"][0]["revision"], "b" * 40)

    def test_unknown_public_dependency_fails_before_generation(self):
        meta = self.root / "global-agents/researcher/agent.json"
        data = read(meta)
        data["external_skills"] = ["missing-public-skill"]
        write(meta, data)
        with self.assertRaisesRegex(generator.PackError, "Unknown public skill"):
            self.generate()
        self.assertEqual(self.packs(), [])

    def test_local_policy_overrides_fields_and_omits_nulls(self):
        write(self.root / "model-policies/local.json", {"account_mode": "api", "clis": {"codex": {"agents": {"documenter": {"model": None, "effort": None}, "architect": {"model": "custom-model"}}}}})
        self.generate(cli="codex", project_type="web-dev")
        project = self.root / "dist/codex/web-dev/project"
        documenter = tomllib.loads((project / ".codex/agents/documenter.toml").read_text())
        self.assertNotIn("model", documenter)
        self.assertNotIn("model_reasoning_effort", documenter)
        architect = tomllib.loads((project / ".codex/agents/architect.toml").read_text())
        self.assertEqual(architect["model"], "custom-model")
        self.assertEqual(architect["model_reasoning_effort"], "high")
        self.assertEqual(read(metadata(project))["account_mode"], "api")

    def test_unverified_grok_override_is_rejected_before_any_output(self):
        write(self.root / "model-policies/local.json", {"clis": {"grok": {"agents": {"documenter": {"model": "custom"}}}}})
        with self.assertRaisesRegex(generator.PackError, "unverified"):
            self.generate()
        self.assertEqual(self.packs(), [])

    def test_unsupported_antigravity_effort_override_is_rejected_before_any_output(self):
        write(self.root / "model-policies/local.json", {"clis": {"antigravity": {"agents": {"documenter": {"effort": "high"}}}}})
        with self.assertRaisesRegex(generator.PackError, "unsupported"):
            self.generate()
        self.assertEqual(self.packs(), [])

    def test_opencode_effort_without_model_is_rejected_before_any_output(self):
        write(self.root / "model-policies/local.json", {"clis": {"opencode": {"agents": {"documenter": {"effort": "low"}}}}})
        with self.assertRaisesRegex(generator.PackError, "provider/model"):
            self.generate()
        self.assertEqual(self.packs(), [])

    def test_opencode_model_and_effort_render_as_variant(self):
        write(self.root / "model-policies/local.json", {"clis": {"opencode": {"agents": {"project-manager": {"model": "zai-coding-plan/glm-5.4", "effort": "medium"}}}}})
        self.assertEqual(self.generate(cli="opencode", project_type="web-dev"), 0)
        pm = self.root / "dist/opencode/web-dev/project/.opencode/agents/project-manager.md"
        data = generator.skill_header(pm.read_bytes(), pm)
        self.assertEqual(data["mode"], "primary")
        self.assertEqual(data["model"], "zai-coding-plan/glm-5.4#medium")

    def test_policy_typo_is_rejected_rather_than_silently_ignored(self):
        write(self.root / "model-policies/local.json", {"clis": {"codex": {"agents": {"documeter": {"model": "custom"}}}}})
        with self.assertRaisesRegex(generator.PackError, "Unknown agent policy"):
            self.generate()
        self.assertEqual(self.packs(), [])

    def test_invalid_effort_is_rejected(self):
        write(self.root / "model-policies/local.json", {"clis": {"claude": {"agents": {"documenter": {"effort": "unsupported"}}}}})
        with self.assertRaisesRegex(generator.PackError, "Unsupported effort"):
            self.generate()
        self.assertEqual(self.packs(), [])

    def test_unsafe_adapter_path_is_rejected(self):
        path = self.root / "cli-adapters/claude/adapter.json"
        data = read(path)
        data["agent_dir"] = "../../outside"
        write(path, data)
        with self.assertRaisesRegex(generator.PackError, "Unsafe"):
            self.generate()
        self.assertEqual(self.packs(), [])

    def compare(self, target, code, cli="codex"):
        before = hashes(target)
        result = subprocess.run(
            [sys.executable, "-B", str(self.root / "scripts/compare_project.py"), "--cli", cli,
             "--project-type", "web-dev", "--target", str(target), "--json"], capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stderr + result.stdout[:150])
        self.assertEqual(hashes(target), before)
        return {item["path"]: item["status"] for item in json.loads(result.stdout)["files"]}

    def test_compare_project_does_not_mutate_or_generate(self):
        target = self.root / "my application"
        target.mkdir()
        self.assertEqual(set(self.compare(target, 1).values()), {"missing"})
        self.assertFalse((self.root / "dist/codex").exists())
        self.generate(cli="codex", project_type="web-dev")
        shutil.copytree(self.root / "dist/codex/web-dev/project", target, dirs_exist_ok=True)
        self.assertEqual(set(self.compare(target, 0).values()), {"identical"})
        for name in ("AGENTS.md", ".codex/config.toml", "dev-docs/dev/task-board.md",
                     ".agent-team/domain.md", "personal.txt"):
            (target / name).write_text("custom")
        (target / ".codex/agents/qa.toml").unlink()
        (target / ".codex/agents/older.toml").write_text("old")
        prior = target / ".agent-team/clis/codex/pack.json"
        data = read(prior)
        data["agents"].append("older")
        write(prior, data)
        entries = self.compare(target, 1)
        self.assertEqual(entries["AGENTS.md"], "merge required")
        self.assertEqual(entries[".codex/config.toml"], "merge required")
        self.assertEqual(entries["dev-docs/dev/task-board.md"], "protected")
        self.assertEqual(entries[".agent-team/domain.md"], "modified")
        self.assertEqual(entries[".codex/agents/qa.toml"], "missing")
        self.assertEqual(entries[".codex/agents/older.toml"], "obsolete candidate")
        self.assertNotIn("personal.txt", entries)
        prior.rename(target / ".agent-team/pack.json")
        self.assertEqual(self.compare(target, 1)[".codex/agents/older.toml"], "obsolete candidate")
        (target / ".codex/agents/qa.toml").mkdir()
        self.assertEqual(self.compare(target, 2)[".codex/agents/qa.toml"], "conflict")

    def test_combined_cli_packs_preserve_shared_files(self):
        self.generate(project_type="web-dev")
        target = self.root / "combined"
        for project in self.packs():
            for path in project.rglob("*"):
                if not path.is_file():
                    continue
                dest = target / path.relative_to(project)
                if dest.exists():
                    self.assertEqual(dest.read_bytes(), path.read_bytes(), str(dest))
                else:
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(path, dest)
        for cli in generator.CLIS:
            self.assertEqual(set(self.compare(target, 0, cli).values()), {"identical"})

    def test_identical_unmanaged_file_requires_explicit_adoption(self):
        dest = self.root / "dist/codex/web-dev/project/.agent-team/LICENSE"
        dest.parent.mkdir(parents=True)
        shutil.copyfile(self.root / "LICENSE", dest)
        before = hashes(self.root)
        with self.assertRaisesRegex(generator.PackError, "unmanaged"):
            self.generate()
        self.assertEqual(hashes(self.root), before)
        self.generate(force=True)
        self.assertEqual(self.generate(check=True), 0)

    def test_invalid_adapter_rejected_before_output(self):
        path = self.root / "cli-adapters/grok/adapter.json"
        original = read(path)
        for key, value in (("extension", "toml"), ("entry_file", ".grok"),
                           ("entry_file", ".GROK/agents"), ("capabilities", [])):
            with self.subTest(field=key, value=value):
                write(path, dict(original, **{key: value}))
                with self.assertRaisesRegex(generator.PackError, "adapter.json"):
                    self.generate()
                self.assertFalse((self.root / "claude").exists())

    def test_bad_source_types_name_file_and_field(self):
        for name, key in (("global-agents/qa/agent.json", "skills"),
                          ("project-types/web-dev/project.json", "agents")):
            path = self.root / name
            data = read(path)
            write(path, dict(data, **{key: [{}]}))
            with self.assertRaisesRegex(generator.PackError, path.name + ".*" + key):
                self.generate()
            write(path, data)
        write(self.root / "model-policies/local.json",
              {"clis": {"codex": {"categories": {"execution": []}}}})
        with self.assertRaisesRegex(generator.PackError, "local.json.*execution"):
            self.generate()
        self.assertEqual(self.packs(), [])

    def test_prior_role_and_skill_owner_are_selected_after_removal(self):
        role = self.root / "global-agents/writer/agent.json"
        data = read(role)
        write(role, dict(data, skills=data["skills"] + ["designer-experience-spec"]))
        self.generate()
        write(role, data)
        domain = self.root / "project-types/digital-marketing/project.json"
        roster = read(domain)
        roster["agents"].remove("designer")
        write(domain, roster)
        self.assertEqual(self.generate(agent="designer", check=True), 1)
        self.generate(agent="designer")
        self.assertEqual(self.generate(check=True), 0)

    def test_case_only_rename_cannot_delete_replacement(self):
        old = self.root / "templates/dev-docs/docs/note.md"
        old.write_text("one")
        self.generate(cli="codex", project_type="web-dev")
        old.unlink()
        old.with_name("Note.md").write_text("two")
        before = hashes(self.root)
        with self.assertRaisesRegex(generator.PackError, "Case-only"):
            self.generate(cli="codex", project_type="web-dev", force=True)
        self.assertEqual(hashes(self.root), before)

    def test_renamed_skill_removes_previous_owned_files(self):
        self.generate(cli="codex")
        folder = self.root / "global-agents/frontend"
        prior, new = "frontend-interface-delivery", "frontend-ui"
        (folder / "skills" / prior).rename(folder / "skills" / new)
        for path in (folder / "agent.json", folder / "skills" / new / "SKILL.md"):
            path.write_text(path.read_text(encoding="utf-8").replace(prior, new), encoding="utf-8")
        self.generate(cli="codex", agent="frontend")
        skills = self.root / "dist/codex/web-dev/project/.agents/skills"
        self.assertFalse((skills / prior / "SKILL.md").exists())
        self.assertTrue((skills / new / "SKILL.md").exists())
        self.assertEqual(self.generate(cli="codex", check=True), 0)

    def test_removed_domain_reported_without_deletion(self):
        self.generate()
        shutil.rmtree(self.root / "project-types/web-dev")
        before = hashes(self.root)
        self.assertEqual(self.generate(check=True), 1)
        self.generate(force=True)
        self.assertEqual(hashes(self.root), before)
        self.assertEqual(self.generate(project_type="mobile-dev", check=True), 0)

    def test_failed_atomic_write_preserves_old_file_and_manifest(self):
        self.generate(cli="codex", project_type="web-dev")
        base = self.root / "dist/codex/web-dev"
        before = hashes(base)
        (self.root / "LICENSE").write_text("changed")
        with patch("os.replace", side_effect=OSError("disk full")):
            with self.assertRaisesRegex(generator.PackError, "disk full"):
                self.generate(cli="codex", project_type="web-dev")
        self.assertEqual(hashes(base), before)
        self.generate(cli="codex", project_type="web-dev")
        self.assertEqual(self.generate(cli="codex", project_type="web-dev", check=True), 0)

    def test_modified_generated_output_requires_force(self):
        self.generate(cli="codex", project_type="web-dev")
        output = self.root / "dist/codex/web-dev/project/AGENTS.md"
        expected = output.read_bytes()
        output.write_text("local edit")
        with self.assertRaisesRegex(generator.PackError, "modified/unmanaged"):
            self.generate(cli="codex", project_type="web-dev")
        self.assertEqual(output.read_text(), "local edit")
        self.generate(cli="codex", project_type="web-dev", force=True)
        self.assertEqual(output.read_bytes(), expected)

    def test_unmanaged_collision_is_preserved(self):
        output = self.root / "dist/claude/web-dev/project/CLAUDE.md"
        output.parent.mkdir(parents=True)
        output.write_text("existing instructions")
        with self.assertRaisesRegex(generator.PackError, "unmanaged"):
            self.generate(cli="claude", project_type="web-dev")
        self.assertEqual(output.read_text(), "existing instructions")

    def test_stale_owned_files_removed_but_unrelated_files_preserved(self):
        self.generate(cli="codex", project_type="web-dev")
        base = self.root / "dist/codex/web-dev"
        unrelated = base / "personal-notes.md"
        unrelated.write_text("keep")
        manifest = self.root / "project-types/web-dev/project.json"
        data = read(manifest)
        data["agents"].remove("designer")
        write(manifest, data)
        self.generate(cli="codex", project_type="web-dev")
        self.assertFalse((base / "project/.codex/agents/designer.toml").exists())
        self.assertFalse((base / "project/.agents/skills/designer-experience-spec/SKILL.md").exists())
        self.assertEqual(unrelated.read_text(), "keep")

    def test_deleted_source_reference_is_removed_from_output(self):
        self.generate(cli="claude", project_type="web-dev")
        reference = self.root / "global-agents/project-manager/references/handoff-checklist.md"
        reference.unlink()
        self.generate(cli="claude", project_type="web-dev")
        self.assertFalse((self.root / "dist/claude/web-dev/project/.agent-team/roles/project-manager/references/handoff-checklist.md").exists())

    def test_modified_stale_output_is_not_deleted_without_force(self):
        self.generate(cli="codex", project_type="web-dev")
        output = self.root / "dist/codex/web-dev/project/.codex/agents/designer.toml"
        output.write_text("preserve my edit")
        manifest = self.root / "project-types/web-dev/project.json"
        data = read(manifest)
        data["agents"].remove("designer")
        write(manifest, data)
        with self.assertRaises(generator.PackError):
            self.generate(cli="codex", project_type="web-dev")
        self.assertEqual(output.read_text(), "preserve my edit")

    def test_manifest_path_traversal_is_rejected(self):
        base = self.root / "dist/codex/web-dev"
        base.mkdir(parents=True)
        write(base / generator.MANIFEST, {"schema_version": 1, "files": {"../../README.md": "0" * 64}})
        with self.assertRaisesRegex(generator.PackError, "Unsafe"):
            self.generate(cli="codex", project_type="web-dev")

    @unittest.skipIf(os.name == "nt", "Symlink permissions differ on Windows")
    def test_symlink_output_cannot_escape_scaffold(self):
        with tempfile.TemporaryDirectory() as outside:
            (self.root / "dist").symlink_to(outside, target_is_directory=True)
            with self.assertRaisesRegex(generator.PackError, "Symlink"):
                self.generate(cli="codex")
            self.assertEqual(list(Path(outside).iterdir()), [])

    @unittest.skipIf(os.name == "nt", "Symlink permissions differ on Windows")
    def test_symlink_source_is_rejected(self):
        target = self.root / "global-agents/project-manager/instructions.md"
        target.unlink()
        target.symlink_to(self.root / "templates/workflow.md")
        with self.assertRaisesRegex(generator.PackError, "Symlink"):
            self.generate()

    @unittest.skipIf(os.name == "nt", "Symlink permissions differ on Windows")
    def test_symlink_adapter_source_is_rejected(self):
        target = self.root / "cli-adapters/claude/adapter.json"
        target.unlink()
        target.symlink_to(self.root / "cli-adapters/grok/adapter.json")
        with self.assertRaisesRegex(generator.PackError, "Symlink"):
            self.generate()

    def test_preflight_failure_does_not_update_earlier_packs(self):
        self.generate()
        before = {p: hashes(p) for p in self.packs()}
        source = self.root / "global-agents/project-manager/instructions.md"
        source.write_text(source.read_text() + "\nChanged source.\n")
        (self.root / "dist/grok/web-dev/project/AGENTS.md").write_text("conflicting local edit")
        with self.assertRaises(generator.PackError):
            self.generate()
        for project, previous in before.items():
            if project != self.root / "dist/grok/web-dev/project":
                self.assertEqual(hashes(project), previous)

    def test_output_ancestor_files_fail_before_any_writes(self):
        for name in ("dist", "dist/codex", "dist/codex/web-dev", "dist/codex/web-dev/project", "dist/codex/web-dev/project/.codex"):
            blocker = self.root / name
            blocker.parent.mkdir(parents=True, exist_ok=True)
            blocker.write_text("preserve unmanaged file")
            before = hashes(self.root)
            for options in ({}, {"check": True}, {"dry_run": True}, {"force": True}):
                with self.subTest(path=name, options=options):
                    with self.assertRaisesRegex(generator.PackError, "Expected directory"):
                        self.generate(**options)
                    self.assertEqual(hashes(self.root), before)
            blocker.unlink()

    def test_output_ancestor_conflict_preserves_existing_packs(self):
        self.generate()
        source = self.root / "global-agents/project-manager/instructions.md"
        source.write_text(source.read_text() + "\nChanged source.\n")
        blocker = self.root / "dist/grok/web-dev/project/.grok"
        shutil.rmtree(blocker)
        blocker.write_text("preserve unmanaged file")
        before = hashes(self.root)
        with self.assertRaisesRegex(generator.PackError, "Expected directory"):
            self.generate()
        self.assertEqual(hashes(self.root), before)

    @unittest.skipUnless(shutil.which("git"), "Git unavailable")
    def test_generated_output_is_ignored_but_sources_are_not(self):
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        for cli in generator.CLIS:
            result = subprocess.run(["git", "-C", str(self.root), "check-ignore", f"dist/{cli}/web-dev/project/AGENTS.md"], capture_output=True)
            self.assertEqual(result.returncode, 0)
        result = subprocess.run(["git", "-C", str(self.root), "check-ignore", "global-agents/project-manager/instructions.md"], capture_output=True)
        self.assertEqual(result.returncode, 1)

    @unittest.skipUnless(shutil.which("sh") and os.name != "nt", "Unix shell unavailable")
    def test_shell_wrapper_forwards_arguments_from_another_directory(self):
        result = subprocess.run(["sh", str(self.root / "generate_agent_files.sh"), "--cli", "codex", "--project-type", "web-dev"], cwd=self.root.parent, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(self.packs()), 1)
        result = subprocess.run(["sh", str(self.root / "generate_agent_files.sh"), "--check", "--cli", "codex", "--project-type", "web-dev"], capture_output=True)
        self.assertEqual(result.returncode, 0)

    @unittest.skipUnless(os.name == "nt", "Requires Windows cmd.exe")
    def test_batch_wrapper_forwards_arguments_and_exit_codes(self):
        command = f'"{self.root / "generate_agent_files.bat"}" --cli codex --project-type web-dev'
        result = subprocess.run(command, shell=True, cwd=self.root.parent, capture_output=True)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(len(self.packs()), 1)
        result = subprocess.run(command + ' --agent nonexistent', shell=True, capture_output=True)
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main()
