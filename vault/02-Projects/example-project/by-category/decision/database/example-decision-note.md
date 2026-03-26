---
title: Choose PostgreSQL over MongoDB
type: note
project: example-project
category_path: decision/database
labels: [database, architecture, postgres]
tags: [decision]
created: 2025-01-10
---

# Choose PostgreSQL over MongoDB

## Context
Need a primary datastore for user data and transactional records.

## Decision
PostgreSQL — relational integrity matters more than schema flexibility for this use case.

## Consequences
- Migrations required for schema changes
- Strong ACID guarantees
- Rich ecosystem of tools and extensions

## Related
- [[example-project]]
