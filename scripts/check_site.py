#!/usr/bin/env python3
"""Check the staged Pages artifact for missing resources and broken navigation."""

from html.parser import HTMLParser
from pathlib import Path
import re
import struct
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "_site"


class Document(HTMLParser):
    def __init__(self, content):
        super().__init__()
        self.ids = set()
        self.references = []
        self.canonical = None
        self.social_image = None
        self.h1_count = 0
        self.feed(content)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            if attrs["id"] in self.ids:
                raise ValueError(f"Duplicate HTML id: {attrs['id']}")
            self.ids.add(attrs["id"])
        self.h1_count += tag == "h1"
        for name in ("src", "href"):
            if name in attrs:
                self.references.append(attrs[name])
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs["href"]
        if tag == "meta" and attrs.get("property") == "og:image":
            self.social_image = attrs["content"]
        if tag == "img" and "alt" not in attrs:
            raise ValueError("Image missing alt attribute")


def check(output=OUTPUT):
    homepage = Document((output / "index.html").read_text(encoding="utf-8"))
    if not homepage.canonical or not homepage.social_image:
        raise ValueError("Missing canonical or social image metadata")
    base = urlsplit(homepage.canonical)
    for path in sorted(output.glob("*.html")):
        text = path.read_text(encoding="utf-8")
        if re.search(r"\{\{[A-Z_]+\}\}", text):
            raise ValueError(f"Unresolved template token in {path.name}")
        doc = Document(text)
        if doc.h1_count != 1:
            raise ValueError(f"Expected one h1 in {path.name}")
        for reference in doc.references:
            target = urlsplit(reference)
            if target.scheme or target.netloc:
                # Check repository documentation and directory paths against this checkout.
                blob_prefix = "https://github.com/avishakya/knitagents/blob/main/"
                tree_prefix = "https://github.com/avishakya/knitagents/tree/main/"
                if reference.startswith(blob_prefix):
                    source = ROOT / unquote(reference[len(blob_prefix):].split("#")[0])
                    if not source.is_file():
                        raise ValueError(f"Missing repository guide: {reference}")
                elif reference.startswith(tree_prefix):
                    source = ROOT / unquote(reference[len(tree_prefix):].split("#")[0])
                    if not source.is_dir():
                        raise ValueError(f"Missing repository directory: {reference}")
                continue
            if not target.path:
                if target.fragment and target.fragment not in doc.ids:
                    raise ValueError(f"Missing anchor in {path.name}: {reference}")
                continue
            local_path = unquote(target.path)
            if local_path.startswith("/"):
                if not local_path.startswith(base.path):
                    raise ValueError(f"Reference escapes project base: {reference}")
                local_path = local_path[len(base.path):]
            resolved = output / (local_path or "index.html")
            if not resolved.is_file():
                raise ValueError(f"Missing resource in {path.name}: {reference}")
    css = (output / "styles.css").read_text(encoding="utf-8")
    for reference in re.findall(r'url\([\'\"]?([^\'\")]+)', css):
        if not (output / reference).is_file():
            raise ValueError(f"Missing CSS asset: {reference}")
    image_url = urlsplit(homepage.social_image)
    if image_url.netloc != base.netloc or not image_url.path.startswith(base.path):
        raise ValueError("Social image must use the configured public site URL")
    image_path = output / image_url.path[len(base.path):]
    header = image_path.read_bytes()[:24]
    if header[:8] != b"\x89PNG\r\n\x1a\n" or struct.unpack(">II", header[16:24]) != (1280, 640):
        raise ValueError("Expected a 1280 x 640 PNG social card")
    sitemap = ET.parse(output / "sitemap.xml")
    location = sitemap.find("{*}url/{*}loc")
    if location is None or location.text != homepage.canonical:
        raise ValueError("Sitemap and canonical URL disagree")
    if f"Sitemap: {homepage.canonical}sitemap.xml" not in (output / "robots.txt").read_text(encoding="utf-8"):
        raise ValueError("Robots sitemap URL disagrees with canonical")
    if not (output / ".nojekyll").is_file():
        raise ValueError("Missing .nojekyll marker")
    # Site dependencies are self-contained and their notices ship in the artifact.
    for name in ("inter", "plusjakartasans"):
        if not (output / "assets" / "fonts" / f"{name}-OFL.txt").is_file():
            raise ValueError(f"Missing font license: {name}")
    if not (output / "LICENSE.txt").is_file():
        raise ValueError("Missing site license")
    print("Site checks passed: resources, anchors, repository guides, metadata, social card, and licenses.")


if __name__ == "__main__":
    check()
