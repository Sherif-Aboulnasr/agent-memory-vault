# AI Agent Integration Guide

This guide explains how an AI coding agent (Claude Code, Cursor, Copilot, or any LLM-powered tool) should interact with the brain vault.

---

## Philosophy

The brain vault is a **shared memory between you and your AI agent**. The agent should:
- **Write proactively** — capture decisions, context, and discoveries without being asked
- **Read before answering** — traverse the vault for context before responding to complex questions
- **Maintain structure** — follow the Memory Graph Protocol for every new note

---

## Two-layer architecture

| Layer | What it stores | When it's loaded | Best for |
|---|---|---|---|
| **Lightweight memory** (e.g. Claude Code `memory/`) | Preferences, feedback, active state | Every conversation start | Quick behavioral notes, corrections |
| **Brain vault** (this system) | Decisions, concepts, people, project history | On demand, by traversal | Durable knowledge that benefits from linking |

**Rule:** Don't duplicate between layers. If it's a quick behavioral note, it goes in lightweight memory. If it benefits from linking and context, it goes in the vault.

---

## Writing to the vault

### When to write
- A meaningful decision is made (architecture, tech choice, trade-off)
- A non-obvious piece of context surfaces (why something is the way it is)
- A new person or stakeholder is mentioned
- A project's direction shifts
- A reusable concept or pattern emerges

### How to write
1. **Choose the right folder** based on note type (see folder meanings in spec)
2. **Create an atomic note** — one idea per file
3. **Add frontmatter** — `title`, `type`, `tags`, `related`, `created` at minimum
4. **Add wiki-links** — connect to existing notes where meaningful
5. **Run regroup** — `python3 05-Systems/scripts/regroup_notes.py`

### Frontmatter for project notes
```yaml
---
title: Descriptive Title
type: note
project: project-slug
category_path: feature/auth    # drives auto-regrouping
labels: [auth, oauth, security]
tags: [feature]
created: 2025-01-15
---
```

---

## Reading from the vault

### Retrieval strategy
1. **Start at a MOC** — `08-MOCs/` contains hub notes organized by domain
2. **Follow links** — traverse `[[wiki-links]]` and `related` frontmatter 2-3 hops
3. **Pull selectively** — read only the notes relevant to the current question
4. **Cite paths** — reference notes by path when sharing context with the user

### When to read
- Before answering questions about project history or decisions
- When the user references prior work or context
- When you need to understand relationships between concepts
- Before making architectural suggestions (check for prior decisions)

---

## Session continuity

At the end of meaningful work sessions, create a session-close note:

```yaml
---
title: Session Close — 2025-01-15 14:30
type: session-close
tags: [session, continuity]
created: 2025-01-15
---

# Session Close

## Outcomes
- Implemented OAuth2 flow
- Chose PostgreSQL over MongoDB

## Decisions made
- PKCE flow for mobile clients
- Token rotation on every refresh

## Open loops
- Need to set up rate limiting
- Haven't tested with GitHub OAuth yet

## Next actions
- Implement rate limiting middleware
- Test GitHub OAuth integration
```

This allows future sessions to pick up exactly where you left off.

---

## Common patterns

### Capturing a decision
```yaml
---
title: Use Server Components for Dashboard
type: note
project: my-web-app
category_path: decision/architecture
labels: [react, server-components, performance]
tags: [decision]
created: 2025-02-01
---

# Use Server Components for Dashboard

## Context
Dashboard pages are data-heavy with minimal interactivity.

## Decision
Use React Server Components to reduce client bundle size and improve TTFB.

## Trade-offs
- (+) Smaller bundles, faster load
- (+) Direct database access without API layer
- (-) Can't use client-side state libraries in these components
- (-) Team needs to learn RSC patterns

## Related
- [[my-web-app]]
```

### Capturing a person
```yaml
---
title: Jane Smith
type: person
tags: [team, backend]
related: []
created: 2025-01-01
---

# Jane Smith

- Role: Backend tech lead
- Expertise: Distributed systems, Kubernetes
- Preferences: Prefers PRs under 300 lines, values test coverage
- Context: Leading the auth service migration
```

### Capturing a concept
```yaml
---
title: Event Sourcing
type: concept
tags: [architecture, patterns, event-driven]
related: []
created: 2025-01-01
---

# Event Sourcing

Store state changes as a sequence of events rather than current state.

## When to use
- Audit trail is critical
- Need to reconstruct state at any point in time
- Multiple consumers need different read models

## When to avoid
- Simple CRUD with no audit requirements
- Team unfamiliar with eventual consistency
```

---

## Integration with CLAUDE.md

Add the brain vault section to your project's `CLAUDE.md` to make the agent use it automatically. See `claude-integration/CLAUDE.md.example` for a ready-to-use template.

Key instruction to include: **"Use this proactively."** Without this explicit instruction, most AI agents will only read from the vault when asked, missing the opportunity to capture context as it happens.
