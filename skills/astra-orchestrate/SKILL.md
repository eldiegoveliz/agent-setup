---
name: astra-orchestrate
description: Coordinate independent parts of a multi-step task when delegation helps, across models and providers.
---

# Astra Orchestrate

Keep strategy, synthesis and final acceptance with the main agent. Handle small or tightly coupled work directly.

Check the live provider catalog before delegating. Choose each worker's model and reasoning effort for the task, accounting for token cost. Pass both explicitly. Honor user selections and report unavailable settings or provider failures before choosing an alternative. Never silently substitute a model.

When choosing Sol, use the latest Sol available from the selected provider. Its maximum reasoning effort is `high`. Any supported lower effort is fine. This cap applies only to the latest Sol worker, including when inherited settings would exceed it. Terra, Luna and other families have no user-imposed effort limits. Keep the primary session's settings unchanged.

Parallelize independent work only when the benefit warrants the extra tokens. Give each worker a clear objective, authorized scope and verification criteria. Separate overlapping edits. Ask for concise findings, evidence and unresolved issues. Verify the combined result before reporting completion.
