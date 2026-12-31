# Orchestration

The coordinator owns the request from start to finish. Other agents own pieces of the work. The rules they follow are in [TEAM.md](../team/TEAM.md) and [coordinator.md](../team/coordinator.md). This page explains the choices behind them.

## Who does what

| Role | Lifetime | Owns |
| --- | --- | --- |
| Coordinator | Permanent | The request, routing, final check and the answer |
| Project lead | Permanent, one per active project | A repository, its decisions and its status |
| Operator | Permanent | A shared area, such as servers or the AI setup |
| Specialist or worker | One task | A bounded result, then it ends |

A permanent thread doesn't need to stay running. It sits idle until someone messages it.

## Reuse or start fresh

| Situation | Choose |
| --- | --- |
| Continuing unfinished work, or fixing a bug in something just built | The existing thread |
| Someone is already working on it | That thread. Coordinate instead of assigning it twice |
| An unrelated feature | A fresh worker |
| Outdated context, or the same mistake repeated | A fresh worker with a short handoff |
| A substantial change of model | A fresh worker |
| Independent review | A fresh worker, given requirements, evidence and the diff, but not the author's reasoning |

Reuse saves re-reading the project. A long thread also carries old assumptions and makes each turn larger. When a project lead's context goes stale, a temporary worker can do the task while the lead remains the registered owner.

## Handoffs

Pass what the next agent needs and link the rest. The [assignment template](../team/templates/assignment.md) covers the goal, constraints, current decisions, paths, Git revision, uncommitted changes, tests and blockers.

Notes have two jobs:

- `MEMORY.md` holds decisions that should last.
- `STATUS.md` holds dated, verifiable progress and the next step.

A status note is a claim about the past, so check it against the repository or host before relying on it. Confirm that the previous owner has stopped before the next one writes to the same files. The [handoff skill](../skills/handoff/SKILL.md) covers recovery when no good note exists.

## Direct collaboration

Most work goes through the coordinator. When one owner depends on another, the coordinator can have them talk directly, for example a project lead and the infrastructure operator during a deployment. Before they start, it names who decides, who writes and what comes back.

Direct contact doesn't widen anyone's permissions, and helpers don't start further helpers. An agent assigned by the coordinator replies in its own thread rather than sending a new assignment back.

## Independent checks

"Done" from a worker means its turn ended. The coordinator then looks at direct evidence:

- **Code:** the diff, the revision and the test output.
- **Push or release:** the remote ref, or the published version and digest.
- **Deployment:** a distinctive change on the live URL.
- **Research:** the primary source and its date.

A separate reviewer is useful for risky work, but it doesn't replace this check. Anything that couldn't be reached is reported as unverified.

## Models and cost

- Check the live catalog before delegating. Names, limits and access change.
- Set the model and reasoning effort explicitly for each worker, based on the task. Start with moderate effort and raise it when the problem calls for it.
- Follow the user's choice. If a model or provider is unavailable, say so before picking another.
- Each extra agent spends tokens reading context. Use parallel workers when tasks are independent and the time saved is worth it.
- Answer status questions from notes and read-only checks instead of waking every project lead.

My own policy, including one effort cap, is in [astra-orchestrate](../skills/astra-orchestrate/SKILL.md). For structured second opinions see [arena](../skills/arena/SKILL.md), [council](../skills/council/SKILL.md) and [sol-loop](../skills/sol-loop/SKILL.md).
