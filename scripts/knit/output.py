"""Plan all output changes before replacing any files."""
import hashlib
import os
import re
import tempfile
from pathlib import Path

from .render import render_pack
from .sources import load_sources
from .validation import CLIS, MANIFEST, OUTPUT_DIR, PackError, json_text, names, read_json, relative, safe_path


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_manifest(path):
    if not path.exists():
        return {"files": {}}
    data = read_json(path)
    if data.get("schema_version") != 1 or not isinstance(data.get("files"), dict):
        raise PackError(f"Invalid output manifest: {path}")
    if "contributors" in data:
        names(path, "contributors", data["contributors"])
    for name, checksum in data["files"].items():
        relative(name)
        if (name == MANIFEST or not isinstance(checksum, str)
                or not re.fullmatch(r"[0-9a-f]{64}", checksum)):
            raise PackError(f"Invalid checksum or path in {path}")
    return data


def changes_for(base, expected, contributors, force=False):
    manifest_path = safe_path(base, MANIFEST)
    old = read_manifest(manifest_path)["files"]
    # A case-only rename can otherwise schedule replacement and deletion
    # of the same filesystem entry on Windows.
    new_paths = {name.casefold(): name for name in expected}
    for prior in old.keys() - expected.keys():
        if prior.casefold() in new_paths and safe_path(base, prior).exists():
            raise PackError(f"Case-only rename in {base}: move {prior} aside before regenerating")
    writes, deletes = {}, []
    for name in sorted(set(old) | set(expected)):
        path = safe_path(base, name)
        if path.exists() and not path.is_file():
            raise PackError(f"Expected file, found directory: {path}")
        current = path.read_bytes() if path.exists() else None
        desired = expected.get(name)
        if current == desired and (name in old or force):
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
    manifest_bytes = json_text({
        "schema_version": 1,
        "contributors": sorted(contributors),
        "files": {name: digest(content) for name, content in sorted(expected.items())},
    }).encode("utf-8")
    if not manifest_path.exists() or manifest_path.read_bytes() != manifest_bytes:
        writes[manifest_path] = manifest_bytes
    return writes, deletes


def atomic_write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = None
    try:
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as handle:
            tmp = Path(handle.name)
            handle.write(content)
        tmp.chmod(path.stat().st_mode & 0o777 if path.exists() else 0o644)
        os.replace(tmp, path)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)


def previous_contributors(base, skills):
    manifest = safe_path(base, MANIFEST)
    if not manifest.exists():
        return set()
    data = read_manifest(manifest)
    if "contributors" in data:
        return set(data["contributors"])
    # Previous manifests recorded only file hashes. Recover known owners.
    owners = set()
    for name in data.get("files", {}):
        parts = relative(name).parts
        if parts[:3] == ("project", ".agent-team", "roles") and len(parts) > 3:
            owners.add(parts[3])
        if len(parts) > 3 and parts[2] == "skills" and parts[3] in skills:
            owners.add(skills[parts[3]][0])
    public = safe_path(base, "project/.agent-team/public-skills.json")
    if public.is_file():
        items = read_json(public).get("skills")
        if not isinstance(items, list):
            raise PackError(f"{public}: invalid skills list")
        for item in items:
            if not isinstance(item, dict) or not isinstance(item.get("owner"), str):
                raise PackError(f"{public}: invalid skill owner")
            owners.add(item["owner"])
    return owners


def obsolete_packs(root, tool, domains):
    folder = safe_path(root, f"{OUTPUT_DIR}/{tool}")
    if not folder.is_dir():
        return
    for path in sorted(folder.iterdir()):
        if path.name in domains:
            continue
        if path.is_symlink():
            raise PackError(f"Symlink output: {path}")
        if path.is_dir() and safe_path(path, MANIFEST).is_file():
            yield path


def generate(root, *, cli=None, project_type=None, agent=None, check=False, dry_run=False, force=False):
    root = Path(root).resolve()
    agents, skills, domains, policy, public_skills = load_sources(root)
    if cli is not None and cli not in CLIS:
        raise PackError(f"Unknown CLI: {cli}")
    if project_type is not None and project_type not in domains:
        raise PackError(f"Unknown project type: {project_type}")
    if agent is not None:
        names("selection", "--agent", [agent])
    jobs = []
    dirty = False
    for tool in ([cli] if cli else CLIS):
        if not project_type and not agent:
            for path in obsolete_packs(root, tool, domains):
                print(f"Obsolete managed pack preserved: {path}. Review and move it outside {OUTPUT_DIR}/{tool}/.")
                dirty = True
        for name, domain in domains.items():
            if project_type and name != project_type:
                continue
            contributors = set(domain["agents"])
            for role in domain["agents"]:
                data = agents[role][0]
                contributors.update(skills[key][0] for key in data["skills"])
                contributors.update(public_skills[key]["owner"] for key in data.get("external_skills", []))
            base = safe_path(root, f"{OUTPUT_DIR}/{tool}/{name}")
            if agent and agent not in contributors and agent not in previous_contributors(base, skills):
                continue
            expected = render_pack(root, tool, domain, agents, skills, policy, public_skills)
            writes, deletes = changes_for(base, expected, contributors, force)
            jobs.append((base, writes, deletes))
    if not jobs:
        raise PackError("No packs match this selection")
    for base, writes, deletes in jobs:
        dirty |= bool(writes or deletes)
        print(f"{base.relative_to(root).as_posix()}: {len(writes)} write(s), {len(deletes)} removal(s)")
        if check or dry_run:
            continue
        manifest = base / MANIFEST
        try:
            for path, content in writes.items():
                if path != manifest:
                    atomic_write(path, content)
            for path in deletes:
                path.unlink()
            if manifest in writes:
                atomic_write(manifest, writes[manifest])
        except OSError as exc:
            raise PackError(f"Interrupted generation in {base}: {exc}. Inspect --check, preserve edits "
                            "and move conflicting files aside before retrying.") from exc
    return 1 if check and dirty else 0
