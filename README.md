# Obsidian Brain — A Memory Vault Blueprint

A structured, self-organizing knowledge system built on [Obsidian](https://obsidian.md) that turns flat markdown notes into a linked memory graph with automatic taxonomy-based regrouping, infinite-depth categorization, and first-class AI agent integration.

---

## Why This Exists

Most note-taking systems break down at scale. Folders get messy. Tags become inconsistent. Flat search stops working when you have hundreds of notes that share similar keywords.

This blueprint solves that with three key ideas:

1. **Linked memory graph** — Notes connect to each other via wiki-links and frontmatter, creating a traversable knowledge network instead of a pile of files.
2. **Auto-regrouping** — A Python script reads each note's frontmatter and automatically moves it into the right folder. You write notes wherever is convenient; the system organizes them for you.
3. **Infinite-depth taxonomy** — Categories aren't pre-defined or limited. They emerge organically from your notes and can nest as deep as needed. A small project stays flat. A large one develops a rich hierarchy automatically.

---

## Table of Contents

- [Quick Start](#quick-start)
- [Architecture](#architecture)
- [The Memory Graph](#the-memory-graph)
- [Folder Structure](#folder-structure)
- [Frontmatter Schema](#frontmatter-schema)
- [Infinite-Depth Taxonomy](#infinite-depth-taxonomy)
- [Auto-Regrouping](#auto-regrouping)
- [Maps of Content (MOCs)](#maps-of-content-mocs)
- [Templates](#templates)
- [Protocols](#protocols)
- [Scripts & Automation](#scripts--automation)
- [AI Agent Integration](#ai-agent-integration)
- [Workflows](#workflows)
- [Session Continuity](#session-continuity)
- [Scaling & Future Upgrades](#scaling--future-upgrades)
- [Project Structure](#project-structure)

---

## Quick Start

### 1. Clone and copy the vault

```bash
git clone https://github.com/YOUR_USERNAME/obsidian-brain-blueprint.git
cp -r obsidian-brain-blueprint/vault ~/your-obsidian-vault/brain
```

### 2. Open in Obsidian

Open the parent Obsidian vault directory. The `brain/` folder will appear in the file explorer, graph view, and search.

### 3. Create your first project

```bash
cd ~/your-obsidian-vault/brain
./05-Systems/scripts/new_project.sh my-first-project
```

### 4. Write a note

Create a markdown file anywhere in the vault:

```markdown
---
title: Set Up CI Pipeline
type: note
project: my-first-project
category_path: infra/ci
labels: [github-actions, testing, deployment]
tags: [infra]
created: 2025-01-15
---

# Set Up CI Pipeline

Run tests and lint on every PR. Deploy to staging on merge to main.
```

### 5. Run regroup

```bash
python3 05-Systems/scripts/regroup_notes.py
```

The note automatically moves to `02-Projects/my-first-project/by-category/infra/ci/`.

---

## Architecture

```
┌─────────────────────────────────────────────────┐
│                  Brain Vault                     │
│                                                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │ 00-Inbox │  │02-Projects│  │03-Knowledge│     │
│  │ (capture)│  │ (active)  │  │ (evergreen)│     │
│  └────┬─────┘  └─────┬────┘  └─────┬──────┘     │
│       │              │              │             │
│       ▼              ▼              ▼             │
│  ┌─────────────────────────────────────┐         │
│  │        Wiki-links + Frontmatter     │         │
│  │        (the connective tissue)      │         │
│  └─────────────┬───────────────────────┘         │
│                │                                  │
│       ┌────────┴────────┐                        │
│       ▼                 ▼                        │
│  ┌──────────┐    ┌──────────┐                    │
│  │ 08-MOCs  │    │05-Systems│                    │
│  │ (navigate)│   │(automate)│                    │
│  └──────────┘    └──────────┘                    │
│                                                  │
└─────────────────────────────────────────────────┘
```

The system is built on three pillars:

| Pillar | What it does | Where it lives |
|---|---|---|
| **Capture** | Get information into the system fast | `00-Inbox/`, `01-Daily/` |
| **Structure** | Metadata, links, and taxonomy organize notes | Frontmatter + `[[wiki-links]]` |
| **Navigation** | MOCs and traversal make retrieval fast | `08-MOCs/`, graph view |

---

## The Memory Graph

This isn't just a folder of notes. It's a **graph**.

Every note is a node. Every `[[wiki-link]]` and `related:` frontmatter entry is an edge. The result is a traversable knowledge network where you find information by following connections, not by remembering file paths.

### Why a graph beats folders alone

- **Folders are trees** — a note can only live in one place. But a decision about authentication is relevant to the auth project, the security concept, and the person who made the call.
- **A graph is multi-dimensional** — the same note connects to all three through links, without duplication.
- **Traversal scales** — when you have 500 notes, you don't search all 500. You start at a Map of Content and follow 2-3 hops to exactly what you need.

### How links work

```markdown
This note relates to [[My Project]] and builds on the
[[Event Sourcing]] pattern. The decision was made by [[Jane Smith]]
and is documented in [[ADR-007 Choose Event Store]].
```

Each `[[link]]` creates a bidirectional connection in Obsidian's graph view. Follow outgoing links forward; follow backlinks backward. The graph becomes a visual map of your knowledge.

---

## Folder Structure

```
vault/
├── 00-Inbox/          Quick captures — anything without a home yet
├── 01-Daily/          Daily logs, session records
├── 02-Projects/       Project notes, organized by concept domain
│   ├── mobile-apps/
│   ├── web-apps/
│   ├── trading-bots/
│   ├── ai-tools/
│   ├── education/
│   ├── design/
│   ├── hardware/
│   └── sites/
├── 03-Knowledge/      Evergreen facts, reference material
├── 04-People/         Person-centric context (roles, preferences)
├── 05-Systems/        Protocols, schemas, automation scripts
│   ├── schemas/
│   └── scripts/
├── 06-Concepts/       Reusable ideas, patterns, mental models
├── 07-Decisions/      Architectural choices with reasoning
├── 08-MOCs/           Maps of Content (navigation hubs)
├── 99-Archive/        Stale or retired material
└── .obsidian/
    └── templates/     Note templates
```

### The organizing principle

**Organize by what something IS, not who owns it.**

A mobile app project goes in `02-Projects/mobile-apps/` regardless of which team or company owns it. Ownership is captured in frontmatter (`org: my-company`) and wiki-links (`[[my-company]]`), not in the folder hierarchy.

This prevents the common failure mode where reorganizing teams or companies means reorganizing your entire note system.

---

## Frontmatter Schema

Every note starts with YAML frontmatter that drives linking, search, and auto-regrouping.

### Atomic note (simplest)

```yaml
---
title: Name of the note
type: note|concept|decision|person|moc|system
tags: [lowercase, kebab-case]
related: []
created: 2025-01-15
---
```

### Project hub

```yaml
---
title: My Project
type: project
project: my-project
tags: [project]
status: active|stale|experimental
tech: [python, react, postgres]
org: my-org
created: 2025-01-15
---
```

### Project note with taxonomy (enables auto-regrouping)

```yaml
---
title: Implement OAuth Flow
type: note
project: my-project
category_path: feature/auth/oauth
labels: [authentication, oauth2, security]
tags: [feature]
created: 2025-01-15
---
```

### Key fields

| Field | Purpose | Used by |
|---|---|---|
| `title` | Human-readable name | Display, search |
| `type` | Note classification | Filtering, templates |
| `project` | Which project this belongs to | Regroup script |
| `category_path` | Taxonomy path (slash-separated) | Regroup script |
| `taxonomy` | Alternative to category_path (list form) | Regroup script |
| `tags` | Semantic labels | Search, filtering |
| `labels` | Rich descriptive tags | Search, context |
| `related` | Explicit link targets | Traversal |
| `status` | Project lifecycle state | Filtering |
| `tech` | Technology stack | Filtering |
| `org` | Organizational ownership | Context, not structure |
| `created` | Creation date | Timeline |

---

## Infinite-Depth Taxonomy

The taxonomy system has **no hard depth limit**. Categories emerge from your notes and nest as deep as the content demands.

### How it works

The `category_path` frontmatter field accepts any number of `/`-separated levels:

```yaml
category_path: backend                             # depth 1
category_path: backend/api                         # depth 2
category_path: backend/api/auth                    # depth 3
category_path: backend/api/auth/oauth              # depth 4
category_path: backend/api/auth/oauth/providers    # depth 5
```

The regroup script reads this field and creates the corresponding directory structure automatically:

```
02-Projects/my-project/by-category/
└── backend/
    └── api/
        └── auth/
            ├── login-flow.md
            └── oauth/
                ├── google-provider.md
                └── providers/
                    └── github-setup.md
```

### Growth pattern

The tree grows **organically** — you never pre-plan the hierarchy:

1. **Start flat.** All notes go in `notes/` or a single category level.
2. **Watch for density.** When a folder crosses ~12 files, it's time to split.
3. **Identify clusters.** Look at the notes — natural groups will be obvious.
4. **Update frontmatter.** Add deeper `category_path` values to clustered notes.
5. **Run regroup.** The script creates subdirectories and moves files.
6. **Repeat.** As the project grows, deeper branches emerge naturally.

### Split thresholds

| Condition | Action |
|---|---|
| >12 files in a folder | Consider splitting into semantic subfolders |
| >20 files in a child branch | Split deeper |
| <4 files in a subfolder | Maybe too granular — consider merging up |

These are guidelines, not hard rules. The goal is navigability, not perfection.

---

## Auto-Regrouping

The regroup script (`05-Systems/scripts/regroup_notes.py`) is the automation heart of the system.

### What it does

1. Scans every `.md` file in the vault
2. Reads the `project` and `category_path` (or `taxonomy` or legacy `category`+`subcategory`) frontmatter
3. Computes the target location: `02-Projects/<project>/by-category/<category_path>/`
4. Moves the file if it's not already there
5. Handles filename collisions by appending `-1`, `-2`, etc.
6. Reports density warnings for folders exceeding the threshold
7. Leaves non-project notes untouched

### What it skips

- `.obsidian/` and other hidden directories
- `99-Archive/`
- `_meta/` and `assets/` folders
- Template files
- Notes without `project` frontmatter
- Notes without any category field

### Running it

```bash
# From the vault root
python3 05-Systems/scripts/regroup_notes.py

# Output example:
# Regrouping vault: /path/to/vault
#   Moved: auth-flow.md -> 02-Projects/my-app/by-category/feature/auth/auth-flow.md
#   Moved: db-choice.md -> 02-Projects/my-app/by-category/decision/database/db-choice.md
#
# Regroup complete: 2 moved, 14 already in place
# Density warnings (1):
#   02-Projects/my-app/by-category/feature has 15 notes (threshold: 12)
```

### When to run

- **After writing notes** — run it manually or have your AI agent trigger it
- **On a schedule** — set up a cron job if you want hands-free organization
- **On commit** — use a git pre-commit hook for version-controlled vaults
- **On demand** — just run it whenever the vault feels messy

### Frontmatter field priority

The script resolves category information in this order:

1. `category_path: "a/b/c"` — preferred, explicit path string
2. `taxonomy: [a, b, c]` — alternative, YAML list form
3. `category` + `subcategory` — legacy two-field format

Use `category_path` for new notes. The legacy fields exist for backward compatibility.

---

## Maps of Content (MOCs)

MOCs are hub notes that serve as entry points for navigating the vault. They don't contain knowledge themselves — they organize and connect other notes.

### How they work

A MOC is just a markdown note with wiki-links organized by theme:

```markdown
---
title: MOC — Projects
type: moc
tags: [moc, projects]
---

# Projects

## Mobile Apps
- [[my-ios-app]]
- [[fitness-tracker]]

## Web Apps
- [[dashboard-project]]
- [[marketing-site]]

## Trading Bots
- [[crypto-arb-bot]]
```

### Retrieval via MOCs

1. Start at the MOC closest to your query domain
2. Follow wiki-links to specific project or concept notes
3. From there, follow `related` links 1-2 more hops
4. You typically reach the answer in 2-3 hops total

This is far more efficient than flat search when you have hundreds of notes.

### When to create a new MOC

- When a domain (people, a tech stack, a product area) has >10 notes
- When you find yourself repeatedly searching for the same cluster of notes
- When onboarding someone new to a topic area

---

## Templates

Four templates are included in `.obsidian/templates/`:

### `TEMPLATE-atomic-note.md`
The simplest template. One concept, minimal frontmatter.
```yaml
---
title: {{title}}
type:
tags: []
related: []
created: {{date}}
---
```

### `TEMPLATE-project.md`
For project hub notes — the "home page" of a project.
```yaml
---
title: {{title}}
type: project
project: {{project-slug}}
tags: [project]
status: active
created: {{date}}
---
```

### `TEMPLATE-project-note-with-taxonomy.md`
For project notes that should be auto-regrouped. The `category_path` field is what drives the regroup script.
```yaml
---
title: {{title}}
type: note
project: {{project-slug}}
category_path: {{level-1/level-2}}
labels: []
tags: []
created: {{date}}
---
```

### `TEMPLATE-session-close-autopack.md`
For capturing session state at the end of a work session.
```yaml
---
title: Session Close — {{date}} {{time}}
type: session-close
tags: [session, continuity]
created: {{date}}
---
```

To use templates in Obsidian: `Ctrl/Cmd + P` → "Insert template" → select the template.

---

## Protocols

### Memory Graph Protocol

The mandatory 5-step flow for all new information:

```
Capture → Atomize → Frontmatter → Link → MOC Update
```

1. **Capture** — raw input goes to `00-Inbox/` or `01-Daily/`
2. **Atomize** — one idea per note, clear descriptive title
3. **Frontmatter** — add metadata: type, tags, project, related
4. **Link** — connect to existing notes via `[[wiki-links]]`
5. **MOC update** — add to the relevant Map of Content

**Key principle:** Capture fast, structure later. Don't let process slow down capture. A note in `00-Inbox/` with no frontmatter is better than a thought that never got written down.

### Linking Style Guide

**Link priority order:**
1. Person (if someone is involved)
2. Project (if it belongs to active work)
3. Concept (if it relates to a reusable idea)
4. Decision (if it captures a choice made)

**Tag conventions:**
- All tags lowercase kebab-case: `#project-name`, `#web-dev`
- Tags are semantic, not structural (folders handle structure)

**Wiki-link format:**
- Standard: `[[Note Title]]`
- With display text: `[[Note Title|shorter name]]`

**Guidelines:**
- Link when meaningful, not just because two notes share a word
- Zero links is fine for fresh captures — linking happens later
- Prefer linking to existing notes over creating stubs

---

## Scripts & Automation

### `regroup_notes.py`

Auto-organizes project notes by taxonomy. See [Auto-Regrouping](#auto-regrouping) for full details.

```bash
python3 05-Systems/scripts/regroup_notes.py
```

### `new_project.sh`

Scaffolds a new project with the canonical folder structure:

```bash
./05-Systems/scripts/new_project.sh my-new-project
```

Creates:
```
02-Projects/my-new-project/
├── _meta/
│   └── project.md    # Project hub note with frontmatter
├── notes/
├── by-category/
├── assets/
└── archive/
```

---

## AI Agent Integration

This system is designed to work seamlessly with AI coding agents like Claude Code, Cursor, or any LLM-powered tool.

### Two-layer memory architecture

For AI agents that have their own lightweight memory (like Claude Code's `memory/` system), the brain vault serves as the deep knowledge layer:

| Layer | Scope | Loaded when | Best for |
|---|---|---|---|
| **Lightweight memory** | Quick, auto-loaded | Every conversation | Preferences, corrections, active state |
| **Brain vault** | Deep, structured | On demand | Decisions, history, concepts, people |

These layers complement each other. Don't duplicate between them.

### Making your agent use the vault

Add the brain vault section to your project's `CLAUDE.md` (or equivalent AI agent config). The critical instruction is:

> **Use this proactively.** Don't wait to be asked. If a meaningful decision is made, a non-obvious piece of context comes up, or a project's direction shifts — capture it in the vault without being told to.

Without this explicit instruction, agents will only read from the vault when asked.

See `claude-integration/CLAUDE.md.example` for a complete integration template.

### Agent workflow

**Writing:**
1. Agent identifies noteworthy information during work
2. Creates atomic note with proper frontmatter
3. Adds wiki-links to related notes
4. Runs regroup script

**Reading:**
1. Agent starts at relevant MOC
2. Traverses links 2-3 hops
3. Pulls only relevant context
4. Uses vault knowledge to inform responses

See `docs/AI-AGENT-GUIDE.md` for the complete agent integration guide.

---

## Workflows

### Daily capture workflow

```
1. Quick thought? → 00-Inbox/
2. Working on a project? → Note with project + category_path frontmatter
3. Made a decision? → 07-Decisions/ with context and trade-offs
4. Met someone new? → 04-People/ with role and preferences
5. Learned something reusable? → 06-Concepts/
6. End of session? → Session close template
7. Run regroup → python3 05-Systems/scripts/regroup_notes.py
```

### Retrieval workflow

```
1. What domain? → Find the right MOC in 08-MOCs/
2. Follow links → 2-3 hops via [[wiki-links]] and related:
3. Read selectively → Pull only what's relevant
4. Cite sources → Reference note paths when sharing
```

### Project lifecycle

```
New project:
  ./05-Systems/scripts/new_project.sh my-project
  → Edit _meta/project.md
  → Add to MOC-Projects

Active development:
  → Write notes with project + category_path
  → Run regroup regularly
  → Update MOC as project evolves

Project wraps up:
  → Set status: stale in project hub
  → Move to 99-Archive/ if fully retired
```

---

## Session Continuity

The session-close template preserves context across work sessions:

```markdown
## Outcomes       ← What got done
## Decisions made ← Choices with reasoning
## Open loops     ← Unfinished threads
## Next actions   ← Where to pick up
```

This is especially valuable when working with AI agents — the next session can read the previous session-close note and pick up exactly where work left off, without re-explaining context.

---

## Scaling & Future Upgrades

The system is designed to scale from 10 notes to 10,000+. Here's what to add as you grow:

| Scale | Enhancement |
|---|---|
| **100+ notes** | Add Dataview queries for dynamic dashboards |
| **Multiple contributors** | Add entity/alias canonicalization |
| **Lots of stale notes** | Weekly archive script for notes untouched >90 days |
| **Complex projects** | Confidence/source scoring in frontmatter |
| **Orphan notes** | Auto-MOC generation from unlinked notes |
| **Graph health** | Analytics for dead-ends and disconnected clusters |

---

## Project Structure

```
obsidian-brain-blueprint/
├── README.md                    ← You are here
├── LICENSE
├── .gitignore
│
├── vault/                       ← The actual vault template
│   ├── 00-Inbox/
│   ├── 01-Daily/
│   ├── 02-Projects/
│   │   └── _example-project/   ← Working example with sample notes
│   ├── 03-Knowledge/
│   ├── 04-People/
│   ├── 05-Systems/             ← Protocols, schemas, scripts
│   ├── 06-Concepts/
│   ├── 07-Decisions/
│   ├── 08-MOCs/                ← Starter Maps of Content
│   ├── 99-Archive/
│   └── .obsidian/
│       └── templates/          ← 4 note templates
│
├── claude-integration/          ← AI agent integration examples
│   ├── CLAUDE.md.example       ← Drop-in CLAUDE.md section
│   └── memory/
│       └── MEMORY.md.example   ← Lightweight memory index example
│
└── docs/
    ├── FULL-SPEC.md            ← Complete system specification
    └── AI-AGENT-GUIDE.md       ← Guide for AI agents
```

---

## License

MIT — use it however you want. If you build something cool with it, I'd love to hear about it.
