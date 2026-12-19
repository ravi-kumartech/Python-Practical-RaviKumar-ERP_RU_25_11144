# Name: Ravi Kumar
# Roll Number: ERP_RU_25_11144
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import re
from collections import Counter
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(BASE, "server.log")
REPORT_FILE = os.path.join(BASE, "report.txt")
AUDIT_FILE = os.path.join(BASE, "audit.txt")

LOG_LINES = [
    "2026-12-18 08:00:01 INFO Server started on port 8080",
    "2026-12-18 08:00:05 INFO Database connection established",
    "2026-12-18 08:03:12 INFO User login successful for user admin",
    "2026-12-18 08:10:45 WARNING High memory usage detected on server node",
    "2026-12-18 08:15:30 INFO Cache cleared successfully",
    "2026-12-18 08:21:09 ERROR Failed to connect to payment gateway",
    "2026-12-18 08:21:40 INFO Retrying connection to payment gateway",
    "2026-12-18 08:22:10 ERROR Failed to connect to payment gateway",
    "2026-12-18 08:30:00 INFO User login successful for user ravi",
    "2026-12-18 08:41:22 WARNING Slow response time detected on database query",
    "2026-12-18 08:55:18 INFO File uploaded successfully by user ravi",
    "2026-12-18 09:02:03 ERROR Disk space low on server node",
    "2026-12-18 09:05:47 WARNING Disk usage above eighty percent",
    "2026-12-18 09:12:31 INFO Backup job started",
    "2026-12-18 09:25:50 INFO Backup job completed successfully",
    "2026-12-18 09:40:11 ERROR Unhandled exception in request handler",
    "2026-12-18 09:41:02 INFO Request handler restarted successfully",
    "2026-12-18 10:05:36 WARNING Invalid login attempt for user guest",
    "2026-12-18 10:06:15 WARNING Invalid login attempt for user guest",
    "2026-12-18 10:07:44 ERROR Account locked for user guest",
    "2026-12-18 10:30:29 INFO User logout successful for user admin",
    "2026-12-18 11:00:00 INFO Scheduled report generated successfully",
    "2026-12-18 11:15:21 INFO Database connection established",
    "2026-12-18 11:59:59 INFO Server health check passed",
]

LINE_PATTERN = re.compile(r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (INFO|WARNING|ERROR) (.*)$")


def create_log():
    with open(LOG_FILE, "w") as f:                    # 'w' mode: create / overwrite
        for line in LOG_LINES:
            f.write(line + "\n")
    print(f"Created {os.path.basename(LOG_FILE)} with {len(LOG_LINES)} lines.")


def analyze():
    total_lines = total_words = total_chars = 0
    severity = Counter()
    words = Counter()
    with open(LOG_FILE, "r") as f:                    # 'r' mode: read
        for line in f:
            total_lines += 1
            total_chars += len(line)
            total_words += len(line.split())
            m = LINE_PATTERN.match(line.strip())
            if m:
                _, level, message = m.groups()
                severity[level] += 1
                for w in re.findall(r"[A-Za-z]+", message.lower()):
                    words[w] += 1
    return total_lines, total_words, total_chars, severity, words.most_common(5)


def write_report(stats):
    lines, words, chars, severity, top5 = stats
    with open(REPORT_FILE, "w") as f:
        f.write("=" * 45 + "\n")
        f.write("        SERVER LOG ANALYSIS REPORT\n")
        f.write("=" * 45 + "\n")
        f.write(f"Source file      : {os.path.basename(LOG_FILE)}\n")
        f.write(f"Total lines      : {lines}\n")
        f.write(f"Total words      : {words}\n")
        f.write(f"Total characters : {chars}\n\n")
        f.write("Severity breakdown:\n")
        for level in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {level:<8}: {severity[level]}\n")
        f.write("\nTop 5 most frequent words (message text):\n")
        for rank, (word, count) in enumerate(top5, start=1):
            f.write(f"  {rank}. {word:<12} {count}\n")
        f.write("=" * 45 + "\n")


def append_audit():
    with open(AUDIT_FILE, "a") as f:                  # 'a' mode: append
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")


def main():
    create_log()
    stats = analyze()
    write_report(stats)
    append_audit()
    with open(REPORT_FILE) as f:
        print(f.read())
    print("report.txt written and audit.txt updated.")


if __name__ == "__main__":
    main()
