"""Behavioral checks for the standalone website artifact, without browser packages."""

from contextlib import redirect_stdout
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]


def module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    loaded = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(loaded)
    return loaded


builder = module("build_site")
checker = module("check_site")


class SiteTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.output = Path(self.temp.name) / "published"

    def build(self, url=None):
        with patch.object(builder, "OUTPUT", self.output), patch.object(builder, "ROOT", ROOT), redirect_stdout(io.StringIO()):
            builder.build(url)

    def test_project_site_is_self_contained_with_nojs_default(self):
        self.build()
        with redirect_stdout(io.StringIO()):
            checker.check(self.output)
        html = (self.output / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="output-path">dist/codex/web-dev/project/', html)
        self.assertIn('data-enhanced hidden', html)
        self.assertIn('class="role-card"', html)
        self.assertIn('id="pack-readme">dist/codex/web-dev/README.md', html)
        self.assertNotIn('global-agents', {p.name for p in self.output.iterdir()})
        self.assertFalse((self.output / "site-config.json").exists())

    def test_custom_domain_updates_metadata_and_404_base(self):
        self.build("https://knitagents.com/")
        with redirect_stdout(io.StringIO()):
            checker.check(self.output)
        error = (self.output / "404.html").read_text(encoding="utf-8")
        self.assertIn('href="/styles.css"', error)
        self.assertNotIn("/knitagents/", error)
        self.assertIn("https://knitagents.com/sitemap.xml", (self.output / "robots.txt").read_text(encoding="utf-8"))

    def test_missing_asset_and_broken_anchor_are_rejected(self):
        self.build()
        index = self.output / "index.html"
        original = index.read_text(encoding="utf-8")
        index.write_text(original.replace('href="#team"', 'href="#missing-section"'), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Missing anchor"):
            checker.check(self.output)
        index.write_text(original, encoding="utf-8")
        (self.output / "assets" / "logo-textured-512.png").unlink()
        with self.assertRaisesRegex(ValueError, "Missing resource"):
            checker.check(self.output)

    def test_source_text_cannot_break_out_of_json_script(self):
        data = builder.load_data()
        data["roles"]["qa"]["description"] = '</script><img src=x onerror="alert(1)">'
        with patch.object(builder, "load_data", return_value=data):
            self.build()
        html = (self.output / "index.html").read_text(encoding="utf-8")
        self.assertNotIn('</script><img', html)
        payload = html.split('<script id="site-data" type="application/json">', 1)[1].split('</script>', 1)[0]
        self.assertEqual(json.loads(payload)["roles"]["qa"]["description"], data["roles"]["qa"]["description"])

    def test_invalid_public_url_is_rejected_before_writing(self):
        with self.assertRaisesRegex(ValueError, "Site URL"):
            self.build("/knitagents/")
        self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
