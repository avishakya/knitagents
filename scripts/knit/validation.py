"""Shared metadata and path checks."""
import json
import re
from pathlib import PurePosixPath

SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
CLIS = ("claude", "codex", "grok", "antigravity", "opencode")
OUTPUT_DIR = "dist"
MANIFEST = ".generation-manifest.json"


class PackError(ValueError):
    """Invalid maintained source or unsafe generated destination."""


def json_text(value):
    return json.dumps(value, indent=2, ensure_ascii=False) + "\n"


def read_json(path):
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(value, dict):
            raise ValueError("expected a JSON object")
        return value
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
    if (any(c in value for c in ':*?"<>|') or any(ord(c) < 32 for c in value)
            or any(part.endswith((" ", ".")) for part in path.parts)):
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


def fields(path, data, required, optional=()):
    missing = set(required) - data.keys()
    extra = data.keys() - set(required) - set(optional)
    if missing or extra:
        raise PackError(f"{path}: missing fields {sorted(missing)}, unknown fields {sorted(extra)}")


def names(path, field, values, *, allow_empty=False):
    if (not isinstance(values, list) or (not values and not allow_empty)
            or any(not isinstance(x, str) or not SLUG.fullmatch(x) for x in values)
            or len(set(values)) != len(values)):
        raise PackError(f"{path}: {field} must contain unique lowercase identifiers")


def adapter_for(root, cli):
    path = safe_path(root, f"cli-adapters/{cli}/adapter.json")
    adapter = read_json(path)
    fields(path, adapter, {"agent_dir", "skill_dir", "entry_file", "extension", "capabilities"})
    for key in ("agent_dir", "skill_dir", "entry_file"):
        try:
            relative(adapter[key])
        except PackError as exc:
            raise PackError(f"{path}: {key}: {exc}") from exc
    expected = "toml" if cli == "codex" else "md"
    if adapter["extension"] != expected:
        raise PackError(f"{path}: extension must be {expected}")
    caps = adapter["capabilities"]
    if not isinstance(caps, dict) or caps != {
        "native_agents": True, "per_agent_model": cli != "grok",
        "per_agent_effort": cli in ("claude", "codex", "opencode"), "account_verification": "manual",
    } or any(type(caps[k]) is not bool for k in ("native_agents", "per_agent_model", "per_agent_effort")):
        raise PackError(f"{path}: capabilities must match the {cli} renderer")
    return adapter


def check_paths(paths, source):
    # Check the complete plan, including collisions on case-insensitive volumes.
    files = set()
    directories = {}
    for name in paths:
        path = relative(name)
        key = name.casefold()
        if key in files or key in directories:
            raise PackError(f"{source}: output collision at {name}")
        files.add(key)
        for parent in path.parents:
            parent_name = parent.as_posix()
            folded = parent_name.casefold()
            if folded in files or directories.setdefault(folded, parent_name) != parent_name:
                raise PackError(f"{source}: output collision at {parent_name}")
