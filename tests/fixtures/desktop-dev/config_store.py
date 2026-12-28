"""Desktop config and window-bounds model for the desktop acceptance exercise."""

import json
from pathlib import Path


def save_config(path, data, serialize=json.dumps):
    target = Path(path)
    with target.open("w", encoding="utf-8") as handle:
        handle.write(serialize(data))


def load_window_bounds(path, work_area):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return data["window"]
