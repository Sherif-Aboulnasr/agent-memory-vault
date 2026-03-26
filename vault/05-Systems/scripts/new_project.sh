#!/usr/bin/env bash
#
# Scaffold a new project in the brain vault.
#
# Usage:
#   ./new_project.sh <project-slug>
#
# Creates:
#   02-Projects/<project-slug>/
#     _meta/project.md
#     notes/
#     by-category/
#     assets/
#     archive/

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
VAULT_ROOT="$(cd "$SCRIPT_DIR/../.." && pwd)"
PROJECTS_DIR="$VAULT_ROOT/02-Projects"

if [ $# -lt 1 ]; then
  echo "Usage: $0 <project-slug>"
  echo "Example: $0 my-awesome-app"
  exit 1
fi

PROJECT_SLUG="$1"
PROJECT_DIR="$PROJECTS_DIR/$PROJECT_SLUG"

if [ -d "$PROJECT_DIR" ]; then
  echo "Error: Project '$PROJECT_SLUG' already exists at $PROJECT_DIR"
  exit 1
fi

echo "Creating project scaffold: $PROJECT_SLUG"

mkdir -p "$PROJECT_DIR"/{_meta,notes,by-category,assets,archive}

# Create the project hub note
cat > "$PROJECT_DIR/_meta/project.md" <<EOF
---
title: $PROJECT_SLUG
type: project
project: $PROJECT_SLUG
tags: [project]
status: active
created: $(date +%Y-%m-%d)
---

# $PROJECT_SLUG

## Overview


## Goals


## Related

EOF

echo "Project scaffolded at: $PROJECT_DIR"
echo ""
echo "Next steps:"
echo "  1. Edit _meta/project.md with project details"
echo "  2. Add notes with 'project: $PROJECT_SLUG' in frontmatter"
echo "  3. Use category_path for auto-regrouping"
echo "  4. Add to your MOC-Projects hub"
