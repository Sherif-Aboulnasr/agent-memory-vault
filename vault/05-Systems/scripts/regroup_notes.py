#!/usr/bin/env python3
"""
Regroup brain vault notes by taxonomy frontmatter.

Scans markdown files in the brain vault for project + category_path metadata
and moves them into the canonical folder structure:
  02-Projects/<project>/by-category/<level-1>/<level-2>/...

Also enforces split thresholds:
  - >12 files in a folder -> suggests splitting (logged, not auto-split)

Supports frontmatter fields:
  - category_path: "a/b/c"       (preferred)
  - taxonomy: [a, b, c]          (alternative)
  - category + subcategory        (legacy)
"""

import os
import re
import shutil
import sys
from pathlib import Path

# Resolve vault root relative to this script's location
SCRIPT_DIR = Path(__file__).resolve().parent
VAULT_ROOT = SCRIPT_DIR.parent.parent  # brain/05-Systems/scripts -> brain/

SKIP_DIRS = {'.obsidian', '99-Archive', '.git', 'node_modules', '_meta', 'assets'}
PROJECTS_DIR = VAULT_ROOT / '02-Projects'


def parse_frontmatter(filepath: Path) -> dict:
    """Extract YAML frontmatter from a markdown file."""
    try:
        text = filepath.read_text(encoding='utf-8')
    except Exception:
        return {}

    match = re.match(r'^---\s*\n(.*?)\n---', text, re.DOTALL)
    if not match:
        return {}

    fm = {}
    for line in match.group(1).splitlines():
        # Simple key: value parsing (handles strings, lists)
        kv = re.match(r'^(\w[\w_]*):\s*(.+)$', line.strip())
        if kv:
            key, val = kv.group(1), kv.group(2).strip()
            # Parse YAML list syntax [a, b, c]
            list_match = re.match(r'^\[(.+)\]$', val)
            if list_match:
                fm[key] = [v.strip().strip('"').strip("'") for v in list_match.group(1).split(',')]
            else:
                fm[key] = val.strip('"').strip("'")
    return fm


def get_category_path(fm: dict) -> str | None:
    """Determine the category path from frontmatter fields."""
    # Preferred: category_path
    if 'category_path' in fm and fm['category_path']:
        return fm['category_path']

    # Alternative: taxonomy list
    if 'taxonomy' in fm and isinstance(fm['taxonomy'], list) and fm['taxonomy']:
        return '/'.join(fm['taxonomy'])

    # Legacy: category + subcategory
    if 'category' in fm:
        parts = [fm['category']]
        if 'subcategory' in fm:
            parts.append(fm['subcategory'])
        return '/'.join(parts)

    return None


def safe_move(src: Path, dest_dir: Path) -> Path:
    """Move file to dest_dir, handling name collisions with suffixes."""
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / src.name

    if dest == src:
        return src  # Already in the right place

    if dest.exists():
        stem = src.stem
        suffix = src.suffix
        counter = 1
        while dest.exists():
            dest = dest_dir / f"{stem}-{counter}{suffix}"
            counter += 1

    shutil.move(str(src), str(dest))
    return dest


def should_skip(path: Path) -> bool:
    """Check if path is in a directory we should skip."""
    parts = set(path.relative_to(VAULT_ROOT).parts)
    return bool(parts & SKIP_DIRS)


def check_density(directory: Path, threshold: int = 12) -> list[str]:
    """Report folders exceeding the file density threshold."""
    warnings = []
    for dirpath, dirnames, filenames in os.walk(directory):
        # Skip hidden/system dirs
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS and not d.startswith('.')]
        md_files = [f for f in filenames if f.endswith('.md')]
        if len(md_files) > threshold:
            warnings.append(f"  {dirpath} has {len(md_files)} notes (threshold: {threshold})")
    return warnings


def regroup():
    """Main regroup operation."""
    moved = 0
    skipped = 0
    errors = []

    # Scan all markdown files in the vault
    for md_file in VAULT_ROOT.rglob('*.md'):
        if should_skip(md_file):
            continue

        # Skip templates
        if 'templates' in md_file.parts:
            continue

        fm = parse_frontmatter(md_file)
        project = fm.get('project')
        if not project:
            continue

        cat_path = get_category_path(fm)
        if not cat_path:
            continue

        # Target: 02-Projects/<project>/by-category/<cat_path>/
        target_dir = PROJECTS_DIR / project / 'by-category' / cat_path

        if md_file.parent == target_dir:
            skipped += 1
            continue

        try:
            dest = safe_move(md_file, target_dir)
            moved += 1
            print(f"  Moved: {md_file.name} -> {dest.relative_to(VAULT_ROOT)}")
        except Exception as e:
            errors.append(f"  Error moving {md_file}: {e}")

    # Density check
    density_warnings = check_density(PROJECTS_DIR)

    # Summary
    print(f"\nRegroup complete: {moved} moved, {skipped} already in place")
    if errors:
        print(f"Errors ({len(errors)}):")
        for e in errors:
            print(e)
    if density_warnings:
        print(f"Density warnings ({len(density_warnings)}):")
        for w in density_warnings:
            print(w)


if __name__ == '__main__':
    print(f"Regrouping vault: {VAULT_ROOT}")
    regroup()
