"""Public-skill helper tests mock npm/network; no third-party downloads run."""

import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

SOURCE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("public_installer", SOURCE / "scripts/install_public_skills.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class PublicSkillTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="public skill project ")
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name).resolve()
        (self.project / ".agent-team").mkdir()
        self.item = {
            "name": "example-skill", "source": "example/skills", "revision": "a" * 40,
            "license": "MIT", "license_path": "LICENSE", "optional": True,
        }
        self.manifest = {"schema_version": 1, "cli": "claude", "skills": [self.item]}
        self.save()

    def save(self):
        (self.project / ".agent-team/public-skills.json").write_text(json.dumps(self.manifest), encoding="utf-8")

    def run_helper(self, **kwargs):
        with contextlib.redirect_stdout(io.StringIO()):
            return installer.run(self.project, **kwargs)

    def target(self):
        return self.project / installer.SKILL_ROOTS[self.manifest["cli"]] / self.item["name"]

    def test_list_check_and_dry_run_are_offline(self):
        before = sorted(p.relative_to(self.project) for p in self.project.rglob("*"))
        with patch.object(installer.subprocess, "run") as process, patch.object(installer, "upstream_license") as network, patch.object(installer.shutil, "which") as which:
            self.assertEqual(self.run_helper(), 0)
            self.assertEqual(self.run_helper(mode="check"), 1)
            self.assertEqual(self.run_helper(mode="dry-run"), 0)
            process.assert_not_called()
            network.assert_not_called()
            which.assert_not_called()
        self.assertEqual(sorted(p.relative_to(self.project) for p in self.project.rglob("*")), before)

    def test_pinned_command_targets_one_agent_without_global_or_shell_flags(self):
        for cli, agent in installer.AGENTS.items():
            command = installer.command_for("npx", cli, self.item)
            self.assertIn(f"skills@{installer.SKILLS_VERSION}", command)
            self.assertIn(f"example/skills@{'a' * 40}", command)
            self.assertEqual(command[command.index("--agent") + 1], agent)
            self.assertEqual(command[command.index("--skill") + 1], "example-skill")
            self.assertIn("--copy", command)
            self.assertNotIn("--global", command)
            self.assertNotIn("--bypass-audit", command)
            self.assertEqual(command.count("--yes"), 1)
            self.assertEqual(installer.command_for("npx", cli, self.item, yes=True).count("--yes"), 2)

    def test_install_invokes_tool_in_project_and_retains_license(self):
        for cli in installer.AGENTS:
            with self.subTest(cli=cli):
                self.manifest["cli"] = cli
                self.item["name"] = f"example-{cli}"
                self.save()
                commands = []

                def process(command, **kwargs):
                    commands.append((command, kwargs))
                    if command[0] == "node":
                        return subprocess.CompletedProcess(command, 0, stdout="v22.20.0\n")
                    self.target().mkdir(parents=True)
                    (self.target() / "SKILL.md").write_text("upstream content", encoding="utf-8")
                    return subprocess.CompletedProcess(command, 0)

                with patch.object(installer.shutil, "which", side_effect=lambda name: name), patch.object(installer.subprocess, "run", side_effect=process), patch.object(installer, "upstream_license", return_value=b"Upstream license\n"):
                    self.assertEqual(self.run_helper(mode="install"), 0)
                self.assertEqual((self.target() / "UPSTREAM-LICENSE").read_bytes(), b"Upstream license\n")
                self.assertFalse(installer.pending_path(self.project, cli, self.item["name"]).exists())
                self.assertEqual(commands[-1][1]["cwd"], self.project)
                self.assertNotIn("shell", commands[-1][1])
                self.assertEqual(self.run_helper(mode="check"), 0)

    def test_select_cli_and_reject_wrong_manifest(self):
        path = self.project / ".agent-team/clis/grok/public-skills.json"
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps(dict(self.manifest, cli="grok", skills=[])))
        with self.assertRaisesRegex(installer.InstallError, "--cli"):
            self.run_helper()
        self.assertEqual(self.run_helper(cli="claude", mode="check"), 1)
        self.assertEqual(self.run_helper(cli="grok", mode="check"), 0)
        path.write_text(json.dumps(self.manifest))
        with self.assertRaises(installer.InstallError):
            self.run_helper(cli="grok")

    def test_shared_target_honors_legacy_and_current_pending_record(self):
        self.manifest["cli"] = "grok"
        self.save()
        self.target().mkdir(parents=True)
        (self.target() / "SKILL.md").write_text("partial")
        for marker in (self.project / ".agent-team/public-skill-installs/codex/example-skill.pending.json",
                       installer.pending_path(self.project, "codex", self.item["name"])):
            marker.parent.mkdir(parents=True, exist_ok=True)
            marker.write_text("{}")
            with self.assertRaisesRegex(installer.InstallError, "Unfinished"):
                self.run_helper(mode="check")
            marker.unlink()

    def test_shared_collision_prevents_claude_install_before_network(self):
        target = self.project / ".agents/skills/example-skill"
        target.mkdir(parents=True)
        (target / "SKILL.md").write_text("custom")
        with patch.object(installer, "upstream_license") as fetch:
            with self.assertRaisesRegex(installer.InstallError, "shared skill"):
                self.run_helper(mode="install")
            fetch.assert_not_called()
        self.assertEqual((target / "SKILL.md").read_text(), "custom")

    def test_missing_support_file_keeps_install_pending(self):
        self.item["required_files"] = ["scripts/search.py"]
        self.save()

        def process(command, **kwargs):
            if command[0] == "node":
                return subprocess.CompletedProcess(command, 0, stdout="v22.20.0")
            self.target().mkdir(parents=True)
            (self.target() / "SKILL.md").write_text("missing scripts")
            return subprocess.CompletedProcess(command, 0)

        with patch.object(installer.shutil, "which", side_effect=str), patch.object(
                installer.subprocess, "run", side_effect=process), patch.object(
                installer, "upstream_license", return_value=b"license"):
            with self.assertRaisesRegex(installer.InstallError, "search.py"):
                self.run_helper(mode="install")
        with self.assertRaisesRegex(installer.InstallError, "Unfinished"):
            self.run_helper(mode="check")

    def test_existing_skill_is_preserved_without_network_or_npm(self):
        self.target().mkdir(parents=True)
        skill = self.target() / "SKILL.md"
        skill.write_text("locally modified skill")
        with patch.object(installer.subprocess, "run") as process, patch.object(installer, "upstream_license") as network:
            self.assertEqual(self.run_helper(mode="install"), 0)
            process.assert_not_called()
            network.assert_not_called()
        self.assertEqual(skill.read_text(), "locally modified skill")

    def test_partial_installs_cannot_be_mistaken_for_existing_skills(self):
        for failure in ("exit", "interrupt", "notice"):
            with self.subTest(failure=failure):
                self.item["name"] = f"partial-{failure}"
                self.save()

                def process(command, **kwargs):
                    if command[0] == "node":
                        return subprocess.CompletedProcess(command, 0, stdout="v22.20.0")
                    self.target().mkdir(parents=True)
                    (self.target() / "SKILL.md").write_text("partial content")
                    if failure == "interrupt":
                        raise KeyboardInterrupt()
                    if failure == "notice":
                        (self.target() / "UPSTREAM-LICENSE").write_text("conflicting notice")
                    return subprocess.CompletedProcess(command, 1 if failure == "exit" else 0)

                with patch.object(installer.shutil, "which", side_effect=lambda name: name), patch.object(installer.subprocess, "run", side_effect=process), patch.object(installer, "upstream_license", return_value=b"license"):
                    with self.assertRaises(KeyboardInterrupt if failure == "interrupt" else installer.InstallError):
                        self.run_helper(mode="install")
                self.assertTrue(installer.pending_path(self.project, self.manifest["cli"], self.item["name"]).is_file())
                before = {p: p.read_bytes() for p in self.project.rglob("*") if p.is_file()}
                for mode in ("list", "check", "dry-run", "install"):
                    with patch.object(installer.subprocess, "run") as retry, patch.object(installer, "upstream_license") as network:
                        with self.assertRaisesRegex(installer.InstallError, "Unfinished installation"):
                            self.run_helper(mode=mode)
                        retry.assert_not_called()
                        network.assert_not_called()
                    self.assertEqual({p: p.read_bytes() for p in self.project.rglob("*") if p.is_file()}, before)

                # After the partial folder is moved aside, a retry can complete.
                self.target().rename(self.project / f"saved-{failure}")
                def success(command, **kwargs):
                    if command[0] == "node":
                        return subprocess.CompletedProcess(command, 0, stdout="v22.20.0")
                    self.target().mkdir(parents=True)
                    (self.target() / "SKILL.md").write_text("complete content")
                    return subprocess.CompletedProcess(command, 0)

                with patch.object(installer.shutil, "which", side_effect=lambda name: name), patch.object(installer.subprocess, "run", side_effect=success), patch.object(installer, "upstream_license", return_value=b"license"):
                    self.assertEqual(self.run_helper(mode="install"), 0)
                self.assertEqual((self.target() / "UPSTREAM-LICENSE").read_bytes(), b"license")
                self.assertFalse(installer.pending_path(self.project, self.manifest["cli"], self.item["name"]).exists())
                self.assertEqual(self.run_helper(mode="check"), 0)

    def test_incomplete_existing_skill_is_not_overwritten(self):
        self.target().mkdir(parents=True)
        with self.assertRaisesRegex(installer.InstallError, "conflicting"):
            self.run_helper(mode="install")

    def test_missing_or_old_node_does_not_start_installation(self):
        with patch.object(installer.shutil, "which", return_value=None), patch.object(installer, "upstream_license") as network:
            with self.assertRaisesRegex(installer.InstallError, "Node.js"):
                self.run_helper(mode="install")
            network.assert_not_called()
        with patch.object(installer.shutil, "which", side_effect=lambda name: name), patch.object(installer.subprocess, "run", return_value=subprocess.CompletedProcess([], 0, stdout="v20.0.0")), patch.object(installer, "upstream_license") as network:
            with self.assertRaisesRegex(installer.InstallError, "Node.js"):
                self.run_helper(mode="install")
            network.assert_not_called()

    def test_tool_failure_and_false_success_are_reported(self):
        for exit_code in (1, 0):
            with self.subTest(exit_code=exit_code):
                def process(command, **kwargs):
                    if command[0] == "node":
                        return subprocess.CompletedProcess(command, 0, stdout="v24.0.0")
                    return subprocess.CompletedProcess(command, exit_code)

                with patch.object(installer.shutil, "which", side_effect=lambda name: name), patch.object(installer.subprocess, "run", side_effect=process), patch.object(installer, "upstream_license", return_value=b"license"):
                    with self.assertRaises(installer.InstallError):
                        self.run_helper(mode="install")
                self.assertTrue(installer.pending_path(self.project, self.manifest["cli"], self.item["name"]).is_file())
                self.assertEqual(self.run_helper(mode="check"), 1)

    def test_invalid_sources_revisions_names_and_paths_are_rejected(self):
        for field, value in (("source", "owner/repo;echo"), ("revision", "main"), ("name", "../escape"), ("license_path", "../../LICENSE")):
            original = self.item[field]
            self.item[field] = value
            self.save()
            with self.subTest(field=field), self.assertRaises(installer.InstallError):
                self.run_helper(mode="dry-run")
            self.item[field] = original
        self.save()

    def test_unknown_selection_and_no_dependencies(self):
        with self.assertRaisesRegex(installer.InstallError, "Unknown public skill"):
            self.run_helper(only="other")
        self.manifest["skills"] = []
        self.save()
        self.assertEqual(self.run_helper(mode="install"), 0)

    @unittest.skipIf(os.name == "nt", "Symlink permissions differ on Windows")
    def test_install_target_symlink_cannot_escape_project(self):
        with tempfile.TemporaryDirectory() as outside:
            (self.project / ".claude").symlink_to(outside, target_is_directory=True)
            with self.assertRaisesRegex(installer.InstallError, "symlink"):
                self.run_helper(mode="install")
            self.assertEqual(list(Path(outside).iterdir()), [])


if __name__ == "__main__":
    unittest.main()
