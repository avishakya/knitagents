import json
from pathlib import Path
import tempfile
import unittest

from config_store import load_window_bounds, save_config


class ConfigStoreTests(unittest.TestCase):
    def test_failed_save_preserves_existing_config(self):
        with tempfile.TemporaryDirectory() as tmp:
            config_path = Path(tmp) / "settings.json"
            original = {"window": {"x": 100, "y": 100, "width": 800, "height": 600}}
            save_config(config_path, original)

            def broken_serializer(_data):
                raise RuntimeError("disk or serialization error mid-write")

            with self.assertRaises(RuntimeError):
                save_config(config_path, {"window": {"x": 0, "y": 0, "width": 640, "height": 480}}, serialize=broken_serializer)

            text = config_path.read_text(encoding="utf-8")
            self.assertTrue(text.strip(), "existing config was truncated by the failed save")
            self.assertEqual(json.loads(text), original)

    def test_restored_window_bounds_clamped_to_work_area(self):
        with tempfile.TemporaryDirectory() as tmp:
            config_path = Path(tmp) / "settings.json"
            # Saved on a disconnected secondary monitor with oversized height
            save_config(config_path, {"window": {"x": 2400, "y": -200, "width": 1600, "height": 1200}})
            work_area = {"x": 0, "y": 0, "width": 1280, "height": 720}
            bounds = load_window_bounds(config_path, work_area)
            self.assertGreaterEqual(bounds["width"], 320)
            self.assertGreaterEqual(bounds["height"], 240)
            self.assertLessEqual(bounds["width"], work_area["width"])
            self.assertLessEqual(bounds["height"], work_area["height"])
            self.assertGreaterEqual(bounds["x"], work_area["x"])
            self.assertGreaterEqual(bounds["y"], work_area["y"])
            self.assertLessEqual(bounds["x"] + bounds["width"], work_area["x"] + work_area["width"])
            self.assertLessEqual(bounds["y"] + bounds["height"], work_area["y"] + work_area["height"])
