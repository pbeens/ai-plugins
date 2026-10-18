"""
Create ZIP packages for every plugin listed in the marketplace.
"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
EXPORTS = ROOT / "exports"
OPENAI_EXPORTS = EXPORTS / "OpenAI"
CLAUDE_EXPORTS = EXPORTS / "Claude"
CLAUDE_OVERLAY = "claude"
OVERLAY_HASHES = "adapted-from.json"
CLAUDE_DESCRIPTION_LIMIT = 200
CLAUDE_NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
CLAUDE_RESERVED_NAME_WORDS = ("anthropic", "claude")
OTHER_PLATFORM_TERMS = re.compile(r"\b(?:chat-?gpt|openai|codex|custom gpts?|gpts?)\b", re.IGNORECASE)
PLUGIN_TERM = re.compile(r"\bplugins?\b", re.IGNORECASE)


def iter_files(root: Path, exclude: tuple[str, ...] = ()):
    """
    Yield package files in stable order while excluding macOS metadata and
    any top-level directories named in exclude.
    """
    for path in sorted(root.rglob("*")):
        relative_parts = path.relative_to(root).parts
        if not path.is_file() or ".DS_Store" in path.parts:
            continue
        if relative_parts[0] in exclude:
            continue
        yield path


def write_archive(source_root: Path, archive_path: Path, exclude: tuple[str, ...] = ()) -> None:
    """
    Write a deterministic ZIP with one enclosing directory.
    """
    archive_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in iter_files(source_root, exclude):
            relative_path = path.relative_to(source_root.parent)
            info = zipfile.ZipInfo(str(relative_path).replace("\\", "/"))
            info.date_time = (2020, 1, 1, 0, 0, 0)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes())


def sha256(path: Path) -> str:
    """
    Return the SHA-256 digest of a file.
    """
    return hashlib.sha256(path.read_bytes()).hexdigest()


def overlay_files(plugin_dir: Path) -> list[Path]:
    """
    Return the Claude overlay's skill files relative to the plugin root.
    """
    overlay_root = plugin_dir / CLAUDE_OVERLAY
    if not (overlay_root / "skills").is_dir():
        return []
    return [path.relative_to(overlay_root) for path in iter_files(overlay_root / "skills")]


def record_overlay_hashes(plugin_dir: Path) -> None:
    """
    Record the shared source files that the Claude overlay was adapted from.
    """
    hashes = {}
    for relative_path in overlay_files(plugin_dir):
        source = plugin_dir / relative_path
        if source.is_file():
            hashes[relative_path.as_posix()] = sha256(source)
    hash_path = plugin_dir / CLAUDE_OVERLAY / OVERLAY_HASHES
    hash_path.write_text(json.dumps(hashes, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Recorded {len(hashes)} overlay source hash(es) in {hash_path.relative_to(ROOT)}")


def check_overlay_current(plugin_dir: Path) -> None:
    """
    Fail when a shared source file changed after its Claude overlay was written.
    """
    files = overlay_files(plugin_dir)
    if not files:
        return
    hash_path = plugin_dir / CLAUDE_OVERLAY / OVERLAY_HASHES
    hint = (
        "Re-adapt the overlay with the adapt-for-claude skill, then run "
        "`python3 scripts/package_plugins.py --record-overlays`."
    )
    if not hash_path.is_file():
        raise ValueError(f"Missing {hash_path.relative_to(ROOT)}. {hint}")
    recorded = json.loads(hash_path.read_text(encoding="utf-8"))
    for relative_path in files:
        source = plugin_dir / relative_path
        key = relative_path.as_posix()
        if source.is_file() and recorded.get(key) != sha256(source):
            raise ValueError(
                f"{source.relative_to(ROOT)} changed after its Claude overlay was adapted. {hint}"
            )


def copy_claude_skills(plugin_dir: Path, destination_root: Path) -> None:
    """
    Copy the shared skills tree, replacing files that have a Claude overlay.
    """
    overlay_root = plugin_dir / CLAUDE_OVERLAY
    for path in iter_files(plugin_dir / "skills"):
        relative_path = path.relative_to(plugin_dir)
        override = overlay_root / relative_path
        destination = destination_root / relative_path
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes((override if override.is_file() else path).read_bytes())
    for relative_path in overlay_files(plugin_dir):
        destination = destination_root / relative_path
        if not destination.exists():
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_bytes((overlay_root / relative_path).read_bytes())


def read_frontmatter(skill_path: Path) -> dict[str, str]:
    """
    Read simple single-line YAML frontmatter fields from a SKILL.md file.
    """
    text = skill_path.read_text(encoding="utf-8")
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        raise ValueError(f"{skill_path} lacks YAML frontmatter")
    fields = {}
    for line in text[4 : text.index("\n---\n", 4)].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip()
    return fields


def validate_claude_skill(skill_dir: Path, label: str) -> None:
    """
    Check one adapted skill folder against Claude's skill upload rules and the
    repository's platform-language rules.
    """
    skill_path = skill_dir / "SKILL.md"
    if not skill_path.is_file():
        raise ValueError(f"{label}: SKILL.md must sit directly inside {skill_dir.name}/")
    fields = read_frontmatter(skill_path)
    name = fields.get("name", "")
    description = fields.get("description", "")
    if not CLAUDE_NAME_PATTERN.fullmatch(name) or len(name) > 64:
        raise ValueError(f"{label}: name must be lowercase kebab-case and at most 64 characters")
    if name != skill_dir.name:
        raise ValueError(f"{label}: name `{name}` must match its folder `{skill_dir.name}`")
    if any(word in name for word in CLAUDE_RESERVED_NAME_WORDS):
        raise ValueError(f"{label}: name must not contain the reserved words 'anthropic' or 'claude'")
    if not description:
        raise ValueError(f"{label}: description is required")
    if len(description) > CLAUDE_DESCRIPTION_LIMIT:
        raise ValueError(
            f"{label}: description is {len(description)} characters; Claude's skill upload "
            f"allows at most {CLAUDE_DESCRIPTION_LIMIT}. Shorten it in the Claude overlay."
        )
    if "<" in name + description or ">" in name + description:
        raise ValueError(f"{label}: name and description must not contain XML tags")
    for path in iter_files(skill_dir):
        if path.suffix.lower() not in {".md", ".txt"}:
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            location = f"{label}: {path.relative_to(skill_dir)}:{number}"
            if OTHER_PLATFORM_TERMS.search(line):
                raise ValueError(f"{location} mentions another AI platform: {line.strip()}")
            if PLUGIN_TERM.search(line):
                raise ValueError(f"{location} calls the skill a plugin: {line.strip()}")


def build_claude_skill_staging(plugin_dir: Path, staging_root: Path) -> list[Path]:
    """
    Create one upload-ready skill folder per skill, with SKILL.md at its root.
    """
    skills_root = staging_root / plugin_dir.name
    copy_claude_skills(plugin_dir, skills_root)
    skill_dirs = sorted(path for path in (skills_root / "skills").iterdir() if path.is_dir())
    for skill_dir in skill_dirs:
        validate_claude_skill(skill_dir, f"{plugin_dir.name}/{skill_dir.name}")
    return skill_dirs


def remove_tree(root: Path) -> None:
    """
    Remove a staging directory tree.
    """
    for path in sorted(root.rglob("*"), reverse=True):
        if path.is_file():
            path.unlink()
        elif path.is_dir():
            path.rmdir()
    root.rmdir()


def main() -> int:
    """
    Validate the repository and create OpenAI plugin and Claude skill ZIP archives.
    """
    marketplace = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    plugin_dirs = [ROOT / entry["source"]["path"] for entry in marketplace["plugins"]]
    if "--record-overlays" in sys.argv[1:]:
        for plugin_dir in plugin_dirs:
            if overlay_files(plugin_dir):
                record_overlay_hashes(plugin_dir)
    subprocess.run(["python3", str(ROOT / "scripts" / "validate_plugins.py")], check=True)
    EXPORTS.mkdir(exist_ok=True)
    OPENAI_EXPORTS.mkdir(exist_ok=True)
    CLAUDE_EXPORTS.mkdir(exist_ok=True)
    staging_root = ROOT / ".package-staging"
    if staging_root.exists():
        raise RuntimeError(f"Temporary staging directory already exists: {staging_root}")
    staging_root.mkdir()
    try:
        for plugin_dir in plugin_dirs:
            manifest = json.loads((plugin_dir / "plugin.json").read_text(encoding="utf-8"))
            archive_name = f"{manifest['name']}-{manifest['version']}.zip"
            check_overlay_current(plugin_dir)
            skill_dirs = build_claude_skill_staging(plugin_dir, staging_root)
            openai_archive = OPENAI_EXPORTS / archive_name
            write_archive(plugin_dir, openai_archive, exclude=(CLAUDE_OVERLAY,))
            print(f"Created {openai_archive.relative_to(ROOT)}")
            for skill_dir in skill_dirs:
                skill_archive = CLAUDE_EXPORTS / f"{skill_dir.name}-{manifest['version']}.zip"
                write_archive(skill_dir, skill_archive)
                print(f"Created {skill_archive.relative_to(ROOT)}")
    except ValueError as exc:
        print(f"Packaging failed: {exc}", file=sys.stderr)
        return 1
    finally:
        remove_tree(staging_root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

