---
name: ship
description: Check release readiness, reconcile Git copies, or carry out requested commits, pushes, releases and website deployments. Use for questions about what is actually live.
---

Start with the requested endpoint. A status check is read-only. A push, merge, tag, deployment and device update are separate operations. Follow the project's release guide and the user's requested channel.

1. Identify the project, owner, host, worktree, current branch and actual destination. Run `git --no-optional-locks status -sb` and `git worktree list`. Check relevant stashes and other agents' work before staging specific paths. Keep unrelated changes intact.
2. For remote work, verify the push destination separately from the fetch URL. Compare the exact target with `git ls-remote --exit-code --heads REMOTE refs/heads/BRANCH` using the confirmed destination. Exit 2 means no matching ref. Keep credentials out of commands and logs. A cached tracking ref can be stale. When the object is local, run `git rev-list --left-right --count REMOTE_SHA...HEAD` (behind, ahead) and inspect the outgoing diff. If missing, fetch the specific ref when authorized. Distinguish a new branch from a failed lookup. Resolve divergence with the owner before rewriting shared history.
3. Check version, channel, licenses, tracked secrets, generated assets and project tests. Use the verified build host for expensive work. Follow the team's preferred build machine and fallback rules. If the preferred machine is offline and the rules allow building on an always-on host, run one low-priority job there after checking resource pressure and disk space. Verify the source SHA on the build host. Record remaining blockers in the team pending list. Never transfer signing keys as part of a handoff.
4. Review the staged diff before committing. For a merge, verify the intended base, approvals and checks. Confirm stable versus prerelease flags and compare the intended tag with the exact tested commit before publishing. Recheck the destination before a normal push. Verify the destination SHA afterward. If the result is ambiguous, read the target before retrying. Verify release assets by version and digest.

For a website, map the requested hostname to the served path or release symlink. Check the active web server mapping, deployment script, public file list and rollback target. Exclude private notes, credentials and unintended build outputs. Verify affected mobile layouts when feasible. Keep experimental and production separate. Verify a distinctive change on the live URL and a referenced asset, including cache behavior. An HTTP 200 alone proves little.

Report what was committed, pushed, built, served and checked on a device only where each applies. Include the exact gap if verification stops early.
