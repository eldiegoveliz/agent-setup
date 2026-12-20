---
name: council
description: Trigger this if the user says 'council'.
---

# Council

Two judges from different providers score the work while a third model hunts for
proof. For everyday PRs, the cheaper [sol-loop](../sol-loop/SKILL.md) is enough.

Before auditing, address outstanding PR comments, fix known issues, and run
checks (skip fixes to code being replaced).

## Delegates

| Role | Model | Effort | Scores |
| --- | --- | --- | --- |
| Judge | Latest Claude Opus | `high` | Yes |
| Judge | Latest GPT Astra | `medium` | Yes |
| Investigator | Latest GPT Sol | `high` | No |

Use the models or efforts the user names instead, if any. Check the live
catalog and pass model and effort explicitly. If one is unavailable, say so;
never substitute silently.

All delegates are read-only: no edits, commits, pushes, PR comments, or
subagents. Use fresh delegates, even when the main agent is the same model.

- **Judges** get the same brief and work independently. They assess intent,
  design, and correctness.
- **The investigator** does the hard digging: trace callers, check docs and
  dependency source, and reproduce suspected bugs outside the working tree. It
  returns evidence, not a score or verdict.

Astra and Sol share a provider, so their agreement is not independent
confirmation. Give extra weight to objections from the judge whose provider
did not write the code.

## Brief

Give every delegate the repo path, base commit, intent, out-of-scope items, and
check results. Ask for findings in this format:

```
S1 [blocker|should|nit] <file>:<line> <issue>. Evidence: <proof>. Fix: <smallest fix>
```

`blocker` means the intent is broken, `should` is a real bug callers will hit,
and `nit` is everything else.

For code reviews or `council N`, ask each judge for a score out of 10. Tell
them to flag low-value or redundant tests and not deduct points for missing
permanent tests on narrow fixes or UI polish when proof is provided.

## Running rounds

- Round 1: run all three in parallel. Do not show the judges the
  investigator's findings.
- Verify each finding and its severity against the code as results arrive, but
  do not edit files until all delegates finish the round.
- Fix real bugs with the smallest change and re-run checks. Decline nits in one
  line.
- Later rounds: run fresh judges with the original brief, prior findings, what
  was fixed or disputed (with evidence), and the diff since the last round. Run
  the investigator only to settle a disputed or unproven finding.
- Stop when no verified `blocker` or `should` is open and both judges have
  reviewed the latest behavior changes. With `council N`, also require both
  judges to reach `N/10`.
- Run at most 3 rounds, or 5 for security, auth, permissions, data loss, or
  concurrency, or if the user asks. Hitting the limit is not approval:
  summarize what is open and let the user decide.
- Fight scope creep: never add tests or helpers just to chase nits or higher
  scores. If the PR size starts to grow meaningfully from review changes, stop
  immediately and check with the user.

## Reporting

Report all results in the thread, including declined findings and what the
investigator proved or ruled out. If a PR is open, edit the PR description (do
not post a comment) to place this table before the final attribution line:

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Opus | 7/10 | 9/10 |
| GPT Astra | 8/10 | 10/10 |
| GPT Sol (investigator) | 2 confirmed | not run |
```

Write `no score` if a judge omits one; never invent a score.
