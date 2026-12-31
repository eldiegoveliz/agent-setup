---
name: vps
description: Diagnose Linux VPS memory, swap, CPU, disk growth, database copies and service health. Use for host audits, cleanup decisions and post-maintenance checks.
---

Verify the host and whether the shell sees host processes or only a sandbox. Run `python3 scripts/snapshot.py` relative to this skill for a read-only Linux snapshot. A partial view requires host evidence before attributing usage. If the team has an infrastructure operator, coordinate service work with them.

- Compare available memory, memory pressure, swap traffic over time, CPU wait and recent OOM events. Separate anonymous memory, file cache and tmpfs. Compare service groups without adding parents to their children. Shared pages inflate summed RSS. Use process PSS when needed. Investigate timers, containers and idle workers before recommending a cut.
- For a historical spike, align the reported interval and time zone with available metrics, service logs, timers and restarts. A current snapshot cannot establish past load. Explain the role of each affected service and check a representative operation after maintenance or reboot.
- Check filesystem boundaries, allocated blocks, inode use, deleted open files, logs, backups and caches. Start with one shallow low-priority scan on the affected filesystem. Avoid crossing mounts or repeated full scans. Report disk and tmpfs savings separately.
- For duplicate databases identify the engine, cluster, actual paths, mount, device and inode, hard links, symlinks, consumers, scheduled jobs and recovery role. Compare consistent snapshots or engine metadata. A matching name, size or idle instant does not prove redundancy. Keep SQLite sidecars together. Preserve live data, replicas and recovery copies unless decommissioning is specifically authorized and recovery verified.
- Before approved cleanup check ownership, active jobs, open handles, mounts, symlinks and whether each target is reproducible. Recheck immediately before a bounded change. Preserve ambiguous files and report the reason. Avoid broad deletion or clearing swap to improve a number.

Measure the same counters afterward, check affected services and report remaining options with expected savings, impact and reversal path.
