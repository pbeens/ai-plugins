"""
Validate the repository marketplace and its local plugin packages.
"""

from __future__ import annotations

import json
import re
import struct
import sys
from urllib.parse import urlparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SUPPORTED_CATEGORIES = {
    "Productivity",
    "Creativity",
    "Developer Tools",
    "Business & Operations",
    "Data & Analytics",
    "Communication",
    "Education & Research",
    "Security",
    "Finance",
    "Healthcare",
    "Travel",
    "Entertainment",
    "Other",
}


def read_json(path: Path) -> dict:
    """
    Read a JSON object and raise a useful validation error on failure.
    """
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"Missing JSON file: {path.relative_to(ROOT)}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}") from exc
    if not isinstance(value, dict):
        raise ValueError(f"Expected a JSON object in {path.relative_to(ROOT)}")
    return value


def png_dimensions(path: Path) -> tuple[int, int]:
    """
    Read dimensions from a PNG header without requiring image dependencies.
    """
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError(f"Icon is not a valid PNG: {path.relative_to(ROOT)}")
    return struct.unpack(">II", data[16:24])


def validate_skill(skill_path: Path, plugin_name: str) -> None:
    """
    Validate a skill file's required frontmatter and basic identity.
    """
    if not skill_path.is_file():
        raise ValueError(f"Missing skill file: {skill_path.relative_to(ROOT)}")
    text = skill_path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        raise ValueError(f"Skill lacks YAML frontmatter: {skill_path.relative_to(ROOT)}")
    frontmatter = text[4 : text.index("\n---\n", 4)]
    fields = {}
    for line in frontmatter.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    if fields.get("name") != plugin_name:
        raise ValueError(f"Skill name must match plugin name in {skill_path.relative_to(ROOT)}")
    if not fields.get("description"):
        raise ValueError(f"Skill description is required in {skill_path.relative_to(ROOT)}")


def validate_plugin(plugin: dict, manifest_path: Path) -> None:
    """
    Validate a single portable plugin package and compatibility overlay.
    """
    name = plugin.get("name")
    if not isinstance(name, str) or not NAME_PATTERN.fullmatch(name):
        raise ValueError(f"Invalid plugin name in {manifest_path.relative_to(ROOT)}")
    if not isinstance(plugin.get("version"), str) or not plugin["version"]:
        raise ValueError(f"Plugin version is required in {manifest_path.relative_to(ROOT)}")
    if not isinstance(plugin.get("description"), str) or not plugin["description"].strip():
        raise ValueError(f"Plugin description is required in {manifest_path.relative_to(ROOT)}")
    interface = plugin.get("extensions", {}).get("com.openai", {}).get("interface", {})
    if interface.get("category") not in SUPPORTED_CATEGORIES:
        raise ValueError(f"category must be one of the supported OpenAI categories in {manifest_path.relative_to(ROOT)}")
    if len(interface.get("longDescription", "")) < 40:
        raise ValueError(f"longDescription must clearly explain the plugin purpose in {manifest_path.relative_to(ROOT)}")
    parsed_urls = {}
    for field in ("websiteURL", "privacyPolicyURL"):
        parsed = urlparse(interface.get(field, ""))
        if parsed.scheme != "https" or not parsed.netloc:
            raise ValueError(f"{field} must be an absolute HTTPS URL in {manifest_path.relative_to(ROOT)}")
        parsed_urls[field] = parsed
    website_url = parsed_urls["websiteURL"]
    privacy_url = parsed_urls["privacyPolicyURL"]
    if not website_url.path.endswith("/"):
        raise ValueError(f"websiteURL must identify a plugin folder ending in / in {manifest_path.relative_to(ROOT)}")
    if privacy_url.netloc != website_url.netloc or not privacy_url.path.startswith(website_url.path):
        raise ValueError(f"privacyPolicyURL must be hosted inside the websiteURL folder in {manifest_path.relative_to(ROOT)}")
    logo = interface.get("logo")
    composer_icon = interface.get("composerIcon")
    if logo != "./assets/icon.png" or composer_icon != "./assets/icon.png":
        raise ValueError(f"logo and composerIcon must reference ./assets/icon.png in {manifest_path.relative_to(ROOT)}")
    short_description = interface.get("shortDescription", "")
    if len(short_description) > 30:
        raise ValueError(f"shortDescription exceeds 30 characters for {name}")
    skill_files = sorted((manifest_path.parent / "skills").glob("*/SKILL.md"))
    if not skill_files:
        raise ValueError(f"No skills found for {name}")
    for skill_file in skill_files:
        validate_skill(skill_file, name)
    icon = manifest_path.parent / "assets" / "icon.png"
    if not icon.is_file():
        raise ValueError(f"Missing icon: {icon.relative_to(ROOT)}")
    width, height = png_dimensions(icon)
    if not 256 <= width <= 4096 or not 256 <= height <= 4096 or width != height:
        raise ValueError(f"Submission icon must be square and 256-4096px: {icon.relative_to(ROOT)}")
    if icon.stat().st_size > 5 * 1024 * 1024:
        raise ValueError(f"Icon must be no larger than 5 MiB: {icon.relative_to(ROOT)}")
    overlay_path = manifest_path.parent / ".codex-plugin" / "plugin.json"
    if overlay_path.is_file():
        overlay = read_json(overlay_path)
        for field in ("name", "version", "description"):
            if overlay.get(field) != plugin.get(field):
                raise ValueError(f"Compatibility manifest does not match {field}: {overlay_path.relative_to(ROOT)}")


def main() -> int:
    """
    Validate the marketplace and all referenced local plugins.
    """
    try:
        marketplace = read_json(MARKETPLACE)
        entries = marketplace.get("plugins")
        if not isinstance(entries, list) or not entries:
            raise ValueError("Marketplace must contain a non-empty plugins array")
        for entry in entries:
            if not isinstance(entry, dict):
                raise ValueError("Each marketplace entry must be an object")
            source = entry.get("source", {})
            if source.get("source") != "local":
                raise ValueError(f"Only local sources are supported by this repository: {entry}")
            plugin_dir = ROOT / source["path"]
            manifest_path = plugin_dir / "plugin.json"
            plugin = read_json(manifest_path)
            if entry.get("name") != plugin.get("name"):
                raise ValueError(f"Marketplace name does not match {manifest_path.relative_to(ROOT)}")
            validate_plugin(plugin, manifest_path)
        print(f"Validated {len(entries)} plugin(s) successfully.")
        return 0
    except (KeyError, TypeError, ValueError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
