"""Read Linux counters only. No external commands, process arguments or credentials."""
from pathlib import Path
import os
import shutil
import time

MIB = 1024 ** 2


def read(path):
    try:
        return Path(path).read_text().strip()
    except OSError:
        return ''


def counters(path):
    result = {}
    for line in read(path).splitlines():
        parts = line.split()
        if len(parts) > 1 and parts[1].isdigit():
            result[parts[0].rstrip(':')] = int(parts[1])
    return result


def groups(root):
    """Report disjoint values by subtracting nearest readable descendants, including at slices."""
    values = {}
    for file in root.rglob('memory.current'):
        memory = read(file)
        swap = read(file.with_name('memory.swap.current'))
        if memory.isdigit() and swap.isdigit():
            values[file.parent] = (int(memory), int(swap))
    direct = {path: list(pair) for path, pair in values.items()}
    for path, pair in values.items():
        parent = next((ancestor for ancestor in path.parents if ancestor in direct), None)
        if parent is not None:
            for index, amount in enumerate(pair):
                direct[parent][index] -= amount
    return [(max(0, mem), max(0, swap), str(p.relative_to(root)))
            for p, (mem, swap) in direct.items()]


def main():
    print('Host', os.uname().nodename, 'PID 1', read('/proc/1/comm') or 'unknown')
    if read('/proc/1/comm') != 'systemd':
        print('Check namespace visibility before attributing host usage.')
    mem = counters('/proc/meminfo')
    for key in ('MemTotal', 'MemAvailable', 'SwapTotal', 'SwapFree', 'Shmem', 'Cached'):
        if key in mem:
            print(key, mem[key] // 1024, 'MiB')
    for mount in ('/', '/tmp'):
        usage = shutil.disk_usage(mount)
        print(mount, 'filesystem used/free MiB', usage.used // MIB, usage.free // MIB)
    for resource in ('memory', 'cpu', 'io'):
        print(resource, read('/proc/pressure/' + resource) or 'pressure unavailable')
    before = counters('/proc/vmstat')
    time.sleep(2)
    after = counters('/proc/vmstat')
    for key in ('pswpin', 'pswpout'):
        if key in before and key in after:
            print(key, (after[key] - before[key]) * os.sysconf('SC_PAGE_SIZE') // 1024,
                  'KiB over ~2 s')
    rows = groups(Path('/sys/fs/cgroup'))
    if not rows:
        print('No readable cgroup v2 memory and swap pairs.')
    for index, title in enumerate(('memory', 'swap')):
        print('Top groups by', title, '(approx. direct memory MiB, swap MiB, path)')
        for ram, swap, name in sorted(rows, key=lambda row: row[index], reverse=True)[:10]:
            if (ram, swap)[index]:
                print(ram // MIB, swap // MIB, name)


if __name__ == '__main__':
    main()
