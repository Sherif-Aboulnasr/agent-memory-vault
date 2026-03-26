# Brain Memory System — Full Specification

Status: active default memory architecture

---

## 1) Purpose

This system turns markdown notes into a linked memory graph (Obsidian-style) so recall is done by traversal/search instead of loading huge context directly.

Design goals:
- High recall over large note volumes
- Small working context per query
- Durable long-term memory with structured linking
- Auto-organization as notes scale

---

## 2) Vault location

The brain vault lives inside an Obsidian vault directory. All `vault/` references below are relative to the vault root.

The vault directory is itself an Obsidian vault, so it appears as a folder inside Obsidian — fully browsable in graph view, search, and file explorer.

### Relationship to lightweight memory (e.g. Claude Code)

If you use an AI coding assistant with its own memory layer:

- **Lightweight memory** (e.g. `~/.claude/projects/.../memory/`) = auto-loaded context. Preferences, feedback, active project state.
- **Brain vault** = deep knowledge store. Decision logs, concept notes, project history, people context. Queried on demand.

These are complementary layers, not competing systems.

---

## 3) Folder architecture

```
vault/
  00-Inbox/
  01-Daily/
  02-Projects/
  03-Knowledge/
  04-People/
  05-Systems/
    schemas/
    scripts/
  06-Concepts/
  07-Decisions/
  08-MOCs/
  99-Archive/
  .obsidian/
    templates/
```

### Folder meanings
- `00-Inbox` — quick captures, anything without a home yet
- `01-Daily` — daily logs, session records
- `02-Projects` — project notes + project subtrees
- `03-Knowledge` — evergreen knowledge, long-term memory
- `04-People` — person-centric context
- `05-Systems` — operating protocols, schemas, automation scripts
- `06-Concepts` — reusable conceptual notes
- `07-Decisions` — explicit decision logs
- `08-MOCs` — Maps of Content / hub notes
- `99-Archive` — stale/old material

---

## 4) Core protocol files

### 4.1 Memory Graph Protocol
- File: `05-Systems/Memory-Graph-Protocol.md`

Defines mandatory flow:
1. Capture raw input
2. Convert to atomic notes
3. Add frontmatter metadata
4. Link each note to existing nodes
5. Update appropriate MOC hub

### 4.2 Linking Style Guide
- File: `05-Systems/Linking-Style-Guide.md`

Rules:
- Minimum links per note
- Priority order for links (person/project/concept/decision)
- Tag conventions (lowercase kebab tags)

### 4.3 Project Taxonomy Schema
- File: `05-Systems/schemas/Project-Taxonomy-System.md`

Defines emergent unlimited-depth category system and split thresholds:
- Split a branch when >12 files in a node
- Split deeper again when a child branch gets too dense (guideline >20)
- Prefer semantic branch names over generic labels like "subcategory"

---

## 5) MOCs (Maps of Content)

Hub notes as top-level navigation and retrieval entry points. Recommended starter MOCs:
- `MOC-Memory-System.md` — the vault's own operating system
- `MOC-Projects.md` — all tracked projects by domain

You can create additional MOCs for any domain that grows large enough to warrant a navigation hub (People, Workspace, specific tech stacks, etc.).

---

## 6) Templates

### Atomic Note
Minimal frontmatter: title, type, tags, related, created date. Single heading, blank body. Use for quick concept/knowledge captures.

### Project Hub
Frontmatter: type=project, project slug, tags=[project], status field. Sections: Overview, Goals, Related. Use for main project hubs.

### Project Note with Taxonomy
Frontmatter: type=note, project slug, category_path, labels, tags, created. The `category_path` field drives auto-regrouping. Use for individual notes within projects.

### Session Close Autopack
Frontmatter: type=session-close, tags=[session, continuity]. Sections: Outcomes, Decisions made, Open loops, Next actions. Use at session boundaries to preserve continuity.

---

## 7) Conceptual organization system

### 7.1 Organizing principle

**Organize by what something IS, not who owns it.** Folder structure reflects domain/concept, not org structure or workspace directory layout. Org ownership is captured in frontmatter (`org:` field) and wiki-links, not folder hierarchy.

### 7.2 Project folder categories

```
02-Projects/
  mobile-apps/       ← iOS, Android, React Native apps
  web-apps/          ← Next.js, React web applications
  trading-bots/      ← Crypto, prediction market, arbitrage bots
  ai-tools/          ← LLM assistants, voice tools, developer utilities
  education/         ← EdTech, academic, teaching tools
  design/            ← UI references, design assets, mockups
  hardware/          ← Physical devices, embedded projects
  sites/             ← Marketing pages, landing sites, static websites
```

New categories can be created when a conceptual cluster emerges. Split thresholds still apply.

### 7.3 Preferred frontmatter for project notes

```yaml
project: <project-slug>
type: project
tags: [relevant, tags]
status: active|stale|experimental
tech: [nextjs, supabase, etc]
org: my-org  # optional, if under an org
```

The `org` field and `[[wiki-links]]` to org concept notes preserve the ownership relationship without encoding it in the folder path.

---

## 8) Automation scripts

### 8.1 Regroup script
- File: `05-Systems/scripts/regroup_notes.py`
- Role: scans markdown notes with taxonomy frontmatter and moves them into:
  - `02-Projects/<project>/by-category/<level-1>/<level-2>/<level-3>/...` (unlimited depth)

Field support:
- Preferred: `category_path: a/b/c/...`
- Alternative: `taxonomy: [a, b, c, ...]`
- Legacy compatibility: `category` + `subcategory`

Behavior details:
- Skips hidden/system/archive paths
- Avoids overwrite by suffixing duplicate filenames
- Leaves non-project notes untouched
- Reports density warnings for folders exceeding threshold

### 8.2 New project scaffold helper
- File: `05-Systems/scripts/new_project.sh`
- Usage:
  ```bash
  ./05-Systems/scripts/new_project.sh <project-slug>
  ```
- Creates canonical project folders + `_meta/project.md`

---

## 9) Regroup trigger

Run the regroup script after writing notes to the vault:

```bash
python3 05-Systems/scripts/regroup_notes.py
```

This can be triggered:
- Manually from the command line
- By an AI agent after writing notes
- By a cron job on a schedule
- By a git hook on commit

---

## 10) Obsidian settings

Recommended `app.json` configuration:
- `useMarkdownLinks: false` — use wiki-link format `[[Note]]`
- `newLinkFormat: "shortest"` — links use shortest unique reference
- `attachmentFolderPath: "00-Inbox"` — attachments captured into inbox
- `alwaysUpdateLinks: true` — Obsidian updates links when notes move

---

## 11) Daily usage workflow

1. Capture quick notes in `00-Inbox` or daily log.
2. Promote durable items into atomic notes in People/Concepts/Knowledge/Decisions.
3. Add frontmatter + at least 2 links.
4. Update relevant MOC.
5. For project notes, include `project` + `category_path` (or `taxonomy`) + rich `labels`.
6. Run regroup script to auto-organize files by taxonomy.
7. At meaningful session boundaries, use session-close template to preserve continuity.

---

## 12) Retrieval workflow

1. Start at an MOC based on query domain.
2. Use wiki-links + `related` frontmatter to traverse 2-3 hops.
3. Pull only relevant notes/snippets.
4. Answer with paths/citations when needed.

---

## 13) Commands reference

Create project scaffold:
```bash
./05-Systems/scripts/new_project.sh my-project
```

Run regroup now:
```bash
python3 05-Systems/scripts/regroup_notes.py
```

---

## 14) Infinite depth — how the taxonomy scales

The taxonomy system has **no hard depth limit**. The `category_path` field accepts any number of `/`-separated levels:

```
category_path: backend                           # 1 level
category_path: backend/api                       # 2 levels
category_path: backend/api/auth/oauth/providers  # 5 levels
```

**How it grows organically:**

1. Start flat — all notes for a project live in `notes/` or a single `by-category/` level.
2. When a folder crosses ~12 files, examine the notes and identify natural clusters.
3. Add a deeper `category_path` to the clustered notes' frontmatter.
4. Run the regroup script — it creates the new subdirectories and moves files automatically.
5. Repeat as the project grows.

**The tree self-organizes.** You never pre-plan the depth. You react to actual density. This means:
- Small projects might never go beyond depth 1.
- Large, complex projects can develop rich hierarchies 4-5+ levels deep.
- Each branch splits only where the content demands it.

---

## 15) Future upgrades (recommended)

- Weekly dedupe + stale-archive script
- Entity/alias canonicalization pass
- Dataview dashboard notes for active projects and unresolved decisions
- Confidence/source scoring in note frontmatter
- Auto-MOC generation from orphan notes
- Graph analytics for dead-end detection

---

## 16) Operational promise

This system is designed as a default long-term memory architecture.

Working rules:
- **Continuity-first:** write important facts/decisions to the graph immediately.
- **Retrieval-first:** traverse MOCs + links before answering context-heavy questions.
- **Structure-first:** avoid memory dumps; prefer atomic linked notes.
