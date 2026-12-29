"""A quick health report: disk space, folder size and largest files."""
import os
import shutil
from datetime import datetime

LOG_FILE = "health_log.txt"


def human_size(num_bytes):
    """Turn a byte count into readable text, e.g. 5242880 -> '5.0 MB'."""
    size = float(num_bytes)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def disk_usage(path):
    """Return (total, used, free) space in GB for the disk holding path."""
    usage = shutil.disk_usage(path)
    gb = 1024 ** 3
    return usage.total / gb, usage.used / gb, usage.free / gb


def iter_files(path):
    """Yield (size, filepath) for every readable file under path."""
    for root, _dirs, files in os.walk(path):
        for name in files:
            filepath = os.path.join(root, name)
            if os.path.islink(filepath):  # don't count shortcuts/symlinks
                continue
            try:
                yield os.path.getsize(filepath), filepath
            except OSError:  # includes PermissionError
                continue


def folder_size(path):
    """Return the total size in bytes of all files under path."""
    return sum(size for size, _ in iter_files(path))


def largest_files(path, n=5):
    """Return the n biggest files as (size, filepath), largest first."""
    return sorted(iter_files(path), reverse=True)[:n]


def count_extensions(path):
    """Return a dictionary such as {'.jpg': 40, '.pdf': 12}."""
    counts = {}
    for _size, filepath in iter_files(path):
        ext = os.path.splitext(filepath)[1].lower() or "(none)"
        counts[ext] = counts.get(ext, 0) + 1
    return counts


def write_log(line):
    """Add one line to the log without removing old lines."""
    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(line + "\n")


def main():
    entered = input("Folder to scan (Enter = current folder): ").strip().strip("\"'")
    path = os.path.abspath(os.path.expanduser(entered or "."))
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if not os.path.isdir(path):
        print(f"Sorry, '{path}' is not a folder. Check the path and try again.")
        write_log(f"{now} | folder not found: {path}")
        return

    total, used, free = disk_usage(path)
    free_percent = free / total * 100
    size = folder_size(path)

    print("\n" + "=" * 50)
    print(f"HEALTH REPORT  {now}")
    print("=" * 50)
    print(f"Disk total : {total:.1f} GB")
    print(f"Disk used  : {used:.1f} GB")
    print(f"Disk free  : {free:.1f} GB ({free_percent:.1f}%)")
    print(f"\nFolder     : {path}")
    print(f"Folder size: {human_size(size)}")

    print("\nTop 5 largest files:")
    top = largest_files(path, 5)
    if not top:
        print("  No files found.")
    for file_size, filepath in top:
        print(f"  {human_size(file_size):>10}  {filepath}")

    print("\nFiles by extension:")
    counts = count_extensions(path)
    for ext, count in sorted(counts.items(), key=lambda item: item[1], reverse=True):
        print(f"  {ext:<10} {count}")

    write_log(f"{now} | free disk: {free_percent:.1f}% | "
              f"folder size: {human_size(size)} | {path}")
    print(f"\nSummary added to {LOG_FILE}")


if __name__ == "__main__":
    main()