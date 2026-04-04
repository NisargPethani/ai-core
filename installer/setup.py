#!/usr/bin/env python

import json
import sys
from pathlib import Path

# ----------------------------------------
# resolve paths
# ----------------------------------------

AI_CORE_DIR = Path(__file__).resolve().parent.parent

if len(sys.argv) < 2:
    print("Usage: setup.py <project-path>")
    sys.exit(1)

PROJECT_DIR = Path(sys.argv[1]).resolve()
CLAUDE_DIR = PROJECT_DIR / ".claude"
ASSETS_FILE = CLAUDE_DIR / "assets.json"

if not ASSETS_FILE.is_file():
    print(f"Error: {ASSETS_FILE} not found")
    sys.exit(1)

# ----------------------------------------
# clear existing symlinks in .claude/
# ----------------------------------------

if CLAUDE_DIR.exists():
    for type_dir in CLAUDE_DIR.iterdir():
        if type_dir.is_dir() and not type_dir.is_symlink():
            for path in type_dir.iterdir():
                if path.is_symlink():
                    path.unlink()

# ----------------------------------------
# read assets.json
# ----------------------------------------

assets = json.loads(ASSETS_FILE.read_text())

entries = []
for name in assets.get("agents", []):
    entries.append(("agents", name, True))
for name in assets.get("skills", []):
    entries.append(("skills", name, True))
for name in assets.get("rules", []):
    entries.append(("rules", name + ".md", False))

if not entries:
    print("Nothing to link")
    sys.exit(0)

# ----------------------------------------
# create symlinks
# ----------------------------------------

for asset_type, name, is_dir in entries:
    src = AI_CORE_DIR / ".claude" / asset_type / name
    dest = CLAUDE_DIR / asset_type / name

    if not src.exists():
        print(f"Warning: {src} does not exist, skipping")
        continue

    dest.parent.mkdir(parents=True, exist_ok=True)

    try:
        dest.symlink_to(src, target_is_directory=is_dir)
        print(f"linked: {dest} -> {src}")
    except OSError as e:
        print(f"Error: could not create symlink {dest}: {e}")
