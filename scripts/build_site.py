#!/usr/bin/env python3
"""Stage the GitHub Pages site using only Python's standard library."""

import argparse
from html import escape
import json
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
OUTPUT = ROOT / "_site"
CLI_TITLES = {"claude": "Claude Code", "codex": "Codex", "grok": "Grok Build", "antigravity": "Antigravity CLI", "opencode": "OpenCode"}
PROJECT_ORDER = ("web-dev", "mobile-dev", "desktop-dev", "digital-marketing", "content-writing")


def load_data():
    roles = {path.parent.name: json.loads(path.read_text(encoding="utf-8"))
             for path in sorted((ROOT / "global-agents").glob("*/agent.json"))}
    projects = [json.loads(path.read_text(encoding="utf-8"))
                for path in sorted((ROOT / "project-types").glob("*/project.json"))]
    projects.sort(key=lambda project: (PROJECT_ORDER.index(project["name"])
                  if project["name"] in PROJECT_ORDER else len(PROJECT_ORDER), project["name"]))
    clis = [{"name": name, "title": title} for name, title in CLI_TITLES.items()
            if (ROOT / "cli-adapters" / name / "adapter.json").is_file()]
    for project in projects:
        for name in project["agents"]:
            if name not in roles:
                raise ValueError(f"Unknown role {name} in {project['name']}")
    return {"roles": roles, "projects": projects, "clis": clis}


def render_roster(project, roles):
    cards = []
    for name in project["agents"]:
        initials = "".join(part[0] for part in name.split("-"))[:2]
        badge = ' <span class="on-demand">on demand</span>' if name == "release-manager" else ""
        cards.append(f'<li class="role-card"><span class="role-icon" aria-hidden="true">{escape(initials)}</span>'
                     f'<div><h3>{escape(name)}{badge}</h3><p>{escape(roles[name]["description"])}</p></div></li>')
    return "\n".join(cards)


def build(public_url=None):
    config = json.loads((SITE / "site-config.json").read_text(encoding="utf-8"))
    url = (public_url or config["url"]).rstrip("/") + "/"
    parsed = urlsplit(url)
    if parsed.scheme not in ("http", "https") or not parsed.netloc or parsed.query or parsed.fragment:
        raise ValueError("Site URL must be an absolute HTTP(S) URL without a query or fragment")
    data = load_data()
    default = next(project for project in data["projects"] if project["name"] == "web-dev")
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=normal"], cwd=ROOT, text=True).strip())
    options = "".join(f'<option value="{escape(project["name"])}">{escape(project["title"])}</option>'
                      for project in data["projects"])
    values = {
        "TITLE": escape(config["title"], quote=True),
        "DESCRIPTION": escape(config["description"], quote=True),
        "SITE_URL": escape(url, quote=True),
        "BASE_PATH": escape(parsed.path, quote=True),
        "EVIDENCE_DATE": escape(config["evidence_date"]),
        "REVISION": revision,
        "SHORT_REVISION": revision[:7],
        "DIRTY_LABEL": " · local changes" if dirty else "",
        "ROLE_COUNT": str(len(data["roles"])),
        "SKILL_COUNT": str(len(list((ROOT / "global-agents").glob("*/skills/*/SKILL.md")))),
        "PROJECT_COUNT": str(len(data["projects"])),
        "PACK_COUNT": str(len(data["projects"]) * len(data["clis"])),
        "PROJECT_OPTIONS": options,
        "DEFAULT_ROSTER": render_roster(default, data["roles"]),
        "DEFAULT_TEAM_COUNT": str(len(default["agents"])),
        "SITE_DATA": json.dumps(data, ensure_ascii=True, separators=(",", ":")).replace("<", "\\u003c"),
    }
    # Only the dedicated staging directory is replaced. Authored files stay put.
    if OUTPUT.is_symlink():
        raise ValueError("Refusing a symlink as the site staging directory")
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir()
    shutil.copytree(SITE / "assets", OUTPUT / "assets")
    for name in ("styles.css", "main.js"):
        shutil.copyfile(SITE / name, OUTPUT / name)
    for name in ("index.html", "404.html"):
        template = (SITE / name).read_text(encoding="utf-8")
        def replace(match):
            return values[match.group(1)]
        rendered = re.sub(r"\{\{([A-Z_]+)\}\}", replace, template)
        (OUTPUT / name).write_text(rendered, encoding="utf-8")
    brand = ROOT / "assets" / "brand"
    assets = {
        "png/knitagents-logo-simplified-32.png": "logo-simplified-32.png",
        "png/knitagents-logo-simplified-64.png": "logo-simplified-64.png",
        "png/knitagents-logo-textured-512.png": "logo-textured-512.png",
        "icons/favicon.ico": "favicon.ico",
        "icons/apple-touch-icon-light-180.png": "apple-touch-icon.png",
    }
    for source, destination in assets.items():
        shutil.copyfile(brand / source, OUTPUT / "assets" / destination)
    shutil.copyfile(ROOT / "LICENSE", OUTPUT / "LICENSE.txt")
    (OUTPUT / ".nojekyll").write_text("", encoding="utf-8")
    (OUTPUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {url}sitemap.xml\n", encoding="utf-8")
    (OUTPUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f'<url><loc>{escape(url)}</loc></url></urlset>\n', encoding="utf-8")
    print(f"Built {OUTPUT}/ for {url} ({len(data['projects']) * len(data['clis'])} packs)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", help="Override the public URL, including any project path")
    args = parser.parse_args()
    build(args.url)
