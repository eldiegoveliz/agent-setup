---
name: sync-doctor
description: Diagnose Syncslop or Syncthing delays, missing files, conflicts, deletions, battery drain and version mismatches between phone, laptop and VPS.
---

Identify the actual sync engine and the affected folder and direction. Trace one representative item from source to destination using only authorized metadata. Record time zone and observation time. Avoid exposing personal filenames, tokens or device IDs in reports.

- Check each reachable endpoint separately. Record app, worker and server versions, last successful contact, paused state, connectivity, storage and permissions. A downloadable APK does not establish the installed version.
- For missing data, compare source scan time and index, folder sharing and filters, pending transfers, destination acknowledgement and file visibility. Check counts and bytes twice over a useful interval before claiming a stall. Identify the first boundary lacking evidence.
- For attention warnings, separate conflicts, deletions, permission errors and offline devices. Inspect deletion propagation and available recovery copies before any corrective change. Preserve both conflicting versions. Never override a folder, reset an index or delete files as a diagnostic.
- For battery or CPU issues compare idle and active periods. Correlate polling, retries, file churn and background restrictions with the device's own measurements.

Report confirmed facts per device, unreachable endpoints, likely cause and smallest reversible fix. After an authorized repair, verify convergence on the original item and check for new errors.
