---
name: astra-orchestrate
description: Coordinate multi-step work with GPT-6.2 Astra when delegation helps.
---

# Astra Orchestrate

Use only when trusted host metadata identifies the main agent as `gpt-6.2-astra`.

Keep strategy, architecture, and final acceptance with Astra. Handle small, tightly coupled changes directly when delegation would add overhead.

- Use smaller models freely for straightforward, well-scoped tasks. Choose each worker's model and reasoning effort from the host's supported options based on what the task needs. Honor any settings the user specifies.
- Spawn as many workers in parallel as the host allows when there is enough independent work to benefit. Give each worker a clear objective, scope, and definition of done. Use separate files or worktrees for changes that could collide.
- Ask workers for concise findings, artifact paths, and anything still unresolved. Check the important findings and the combined result before calling the work done.
