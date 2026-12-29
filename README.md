# Computer Health Monitor

A beginner-friendly Python script that prints a quick health report of your computer and saves a summary to a log file. It uses only the standard library.

## Features

- Shows total, used and free disk space
- Calculates the size of a folder, including its subfolders
- Lists the 5 largest files
- Counts files by extension
- Shows sizes in readable units (B, KB, MB, GB, TB)
- Appends one summary line to `health_log.txt` on each run
- Prints a friendly message if the folder does not exist

## Requirements

- Python 3.6 or later
- Nothing to install

## How to Run

```bash
python monitor.py
```

On some systems, use `python3` instead. When asked, type a folder path, or press Enter to scan the current folder.

## Sample Output

```
Folder to scan (Enter = current folder):

==================================================
HEALTH REPORT  2026-12-29 12:29:13
==================================================
Disk total : 475.6 GB
Disk used  : 253.2 GB
Disk free  : 222.4 GB (46.8%)

Folder     : C:\Users\chand\ComputerMonitor
Folder size: 3.6 KB

Top 5 largest files:
      3.3 KB  C:\Users\chand\ComputerMonitor\monitor.py
     238.0 B  C:\Users\chand\ComputerMonitor\.idea\workspace.xml
      50.0 B  C:\Users\chand\ComputerMonitor\.idea\.gitignore

Files by extension:
  .py        1
  (none)     1
  .xml       1

Summary added to health_log.txt
```

## Log Format

```
2026-12-29 12:29:13 | free disk: 46.8% | folder size: 3.6 KB | C:\Users\chand\ComputerMonitor
```

The log file is created in the folder you run the script from.

## Functions

| Function | Purpose |
|---|---|
| `human_size(num_bytes)` | Converts bytes to readable text |
| `disk_usage(path)` | Returns total, used and free space in GB |
| `iter_files(path)` | Yields the size and path of each readable file |
| `folder_size(path)` | Adds up the size of all files |
| `largest_files(path, n)` | Returns the `n` largest files |
| `count_extensions(path)` | Counts files by extension |
| `write_log(line)` | Appends a line to the log |
| `main()` | Takes input and prints the report |

## Limitations

- Files and folders that cannot be read are skipped, so totals may be lower than the real size.
- Symbolic links to files are ignored.
- Large folders can take a while because they are scanned three times.