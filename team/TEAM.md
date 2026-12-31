# Team rules

Every role follows these rules. `~/agent-team` is the private team folder. Replace the text in angle brackets.

## Before and after work

- Read your role guide, this file, your `MEMORY.md` and `STATUS.md` in `state/<role>/`, and the repository's own instructions.
- Confirm the machine, repository, branch, worktrees and uncommitted changes. Preserve other people's work.
- After a task with news, re-read your status file and update only your own folder. Include the UTC date, revision, evidence, next step and blockers. If you can't write there, return the lines to the coordinator.
- Keep passwords, keys, private conversations and log dumps out of notes.

## Scope

- A question, proposal or pending note doesn't authorize a change.
- Report local edits, commits, pushes, deployments and checks on a device as separate states.
- One agent writes to a set of files at a time. Use worktrees for concurrent changes.
- Assigned helpers don't start their own helpers or widen their permissions.

## Models

- Check the live catalog. Set each worker's model and effort explicitly, based on task and cost.
- Follow the user's choices. Report an unavailable model or provider before changing it.
- Limits: <any effort caps, budgets or models to avoid>

## Machines and builds

- Always-on host: <name, and how many extra workers it can take. Start with one>
- Preferred build machine: <name>
- Fallback when it's offline: <allowed on the always-on host, or wait>
- Before heavy local work, check memory, swap activity, pressure and disk. A fallback build uses one low-priority job with limited parallelism. Pause it if services suffer.
- Build a verified Git revision. Never move signing keys.
- If no machine can finish, add one entry to `PENDING.md`. Check that it's still wanted and authorized before resuming.
