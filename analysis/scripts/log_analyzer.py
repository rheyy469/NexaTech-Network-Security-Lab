#!/usr/bin/env python3
"""
NexaTech Security Log Analyzer
Detects unauthorized SSH login attempts and HTTP reconnaissance activity (4xx).
"""

import re
import subprocess
from collections import Counter
from datetime import datetime


def analyze_ssh_logs():
    print("[1] SSH Log Analysis (journalctl -u ssh)")
    try:
        output = subprocess.check_output(
            ["journalctl", "-u", "ssh", "--no-pager"],
            text=True,
            stderr=subprocess.DEVNULL
        )
    except Exception as e:
        print(f"    Failed to read SSH logs: {e}")
        return

    # Match AllowUsers denial or failed authentication patterns
    pattern = re.compile(r"User (\S+) from (\S+) not allowed|Failed \S+ for (?:invalid user )?(\S+) from (\S+)")
    attempts = Counter()

    for line in output.splitlines():
        match = pattern.search(line)
        if match:
            user = match.group(1) or match.group(3)
            ip = match.group(2) or match.group(4)
            attempts[(user, ip)] += 1

    if not attempts:
        print("    No suspicious SSH login attempts detected.")
        return

    for (user, ip), count in attempts.most_common():
        level = "ALERT" if count >= 3 else "INFO"
        print(f"    [{level}] IP {ip} -> user '{user}' denied {count}x")


def analyze_nginx_logs(log_path="/var/log/nginx/access.log"):
    print("\n[2] Nginx Web Log Analysis (HTTP 4xx Reconnaissance)")
    try:
        with open(log_path, "r") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"    Log file not found: {log_path}")
        return
    except PermissionError:
        print(f"    Permission denied reading {log_path}. Run with sudo.")
        return

    # Standard Nginx log format: IP - - [timestamp] "METHOD PATH PROTO" STATUS ...
    pattern = re.compile(r'^(\S+) .* "(GET|POST|HEAD) (\S+) HTTP/[^"]+" (4\d\d) ')
    suspicious = Counter()

    for line in lines:
        match = pattern.search(line)
        if match:
            ip, method, path, status = match.groups()
            suspicious[(ip, method, path, status)] += 1

    if not suspicious:
        print("    No suspicious HTTP 4xx activity detected.")
        return

    for (ip, method, path, status), count in suspicious.most_common():
        print(f"    [WARN] IP {ip} -> {method} {path} (HTTP {status}) {count}x")


if __name__ == "__main__":
    print("==============================================")
    print("     NEXATECH AUTOMATED LOG ANALYZER          ")
    print(f"     Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("==============================================")
    analyze_ssh_logs()
    analyze_nginx_logs()
    print("==============================================")
