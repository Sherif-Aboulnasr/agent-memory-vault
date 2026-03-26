---
title: Project Taxonomy System
type: schema
tags: [taxonomy, projects, organization]
---

# Project Taxonomy System

Emergent unlimited-depth category system for organizing project notes.

## Split thresholds
- Split a branch when >12 files accumulate in a single node
- Split deeper when a child branch exceeds ~20 files
- Prefer semantic branch names over generic labels like "subcategory"

## Frontmatter fields

### Preferred (new notes)
```yaml
project: <project-slug>
category_path: <level-1/level-2/level-3>
labels: [rich, descriptive, tags]
taxonomy: [optional, list, form]
```

### Legacy (still supported)
```yaml
project: <project-slug>
category: <broad-group>
subcategory: <specific-group>
```

## Project subtree layout
```
02-Projects/<project>/
  _meta/
    project.md
  notes/
  by-category/<level-1>/<level-2>/<level-3>/...
  assets/
  archive/
```

## Infinite depth

The taxonomy system supports **unlimited nesting depth**. There is no hard limit on how deep category paths can go. The regroup script creates whatever directory hierarchy the `category_path` field describes.

Examples:
```yaml
category_path: backend                          # depth 1
category_path: backend/api                      # depth 2
category_path: backend/api/auth                 # depth 3
category_path: backend/api/auth/oauth           # depth 4
category_path: backend/api/auth/oauth/providers # depth 5
```

The tree grows organically — start shallow, split deeper only when a folder gets crowded. The split threshold (>12 files) is a guideline, not a hard rule.
