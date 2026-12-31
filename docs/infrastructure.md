# Infrastructure

My setup is a small always-on VPS that hosts the agents and a faster laptop that isn't always online. The same approach works with one machine.

| Machine | Good for | Avoid |
| --- | --- | --- |
| Always-on host | Agent threads, light edits, checks, web services | Parallel workers, long training runs |
| Faster machine | App builds, simulations, training | Being the only copy of anything |

## Resource limits

Agents, builds and live services share memory on a small host. With about 2 GB of RAM I plan for one extra worker at a time, in sequence.

Before starting another worker or a build, check available memory, swap activity, CPU and I/O pressure, and disk space. The [vps skill](../skills/vps/SKILL.md) includes a read-only snapshot script for Linux:

```bash
python3 ~/.agents/skills/vps/scripts/snapshot.py
```

Used swap alone isn't a problem. Active paging, sustained pressure or little available memory means wait, or do the work in the current thread. These are planning rules for agents, not enforced quotas. Use systemd or container limits if you need enforcement.

## Builds and fallback

1. Prefer the faster machine. Check that it's online and that the project copy there is the right one.
2. If it's offline and your team rules allow it, build on the always-on host: one job, low priority, limited parallelism. Pause if live services slow down.
3. If neither can finish, record one entry in the [pending list](../team/templates/PENDING.md) with what is missing. A pending entry is a note, not permission to run later.

Long training and simulations wait for the faster machine.

For a Gradle project, a cautious fallback build looks like this. Adapt the task and limits to your project.

```bash
nice -n 19 ionice -c 3 ./gradlew assembleRelease --no-daemon --max-workers=1
```

On either machine:

- Build an identified Git revision and verify it there. A local edit doesn't exist on the other machine until it has been transferred.
- Leave signing keys where they are. If the build host has no key, deliver an unsigned build or record the blocker.
- Report the version and checksum of anything handed over.

## Access

- Run agents as a non-root user when possible, with write access only to the projects they need. Some clients refuse their least restrictive mode as root.
- Match permissions to the role. An audit can be read-only, and approval prompts are useful for production changes.
- Keep credentials in each client's or service's own store, never in team notes, assignments or this repository.
- Before changing a service, note its current state, the check that proves success and how to undo it.
- Keep experimental and production targets separate, and verify the live result independently of Git.
