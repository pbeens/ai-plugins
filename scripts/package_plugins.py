"""
Create ZIP packages for every plugin listed in the marketplace.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MARKETPLACE = ROOT / ".agents" / "plugins" / "marketplace.json"
EXPORTS = ROOT / "exports"


def main() -> int:
    """
    Validate the repository and create plugin ZIP archives.
    """
    subprocess.run(["python3", str(ROOT / "scripts" / "validate_plugins.py")], check=True)
    marketplace = json.loads(MARKETPLACE.read_text(encoding="utf-8"))
    EXPORTS.mkdir(exist_ok=True)
    for entry in marketplace["plugins"]:
        plugin_dir = ROOT / entry["source"]["path"]
        manifest = json.loads((plugin_dir / "plugin.json").read_text(encoding="utf-8"))
        archive_base = EXPORTS / f"{manifest['name']}-{manifest['version']}"
        archive_path = shutil.make_archive(str(archive_base), "zip", root_dir=plugin_dir.parent, base_dir=plugin_dir.name)
        print(f"Created {Path(archive_path).relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

