import re

import pandas as pd

LOG_PATTERN = re.compile(r'^(\S+) .*? \[(.*?)\] "(\S+) (\S+).*?" (\d+)')
FAILED_LOGIN_THRESHOLD = 10

SAMPLE_LOGS = """
192.168.1.50 - - [12/Jun/2026:17:00:01 +0300] "POST /login HTTP/1.1" 401 532
192.168.1.50 - - [12/Jun/2026:17:00:02 +0300] "POST /login HTTP/1.1" 401 532
192.168.1.50 - - [12/Jun/2026:17:00:03 +0300] "POST /login HTTP/1.1" 401 532
192.168.1.50 - - [12/Jun/2026:17:00:04 +0300] "POST /login HTTP/1.1" 401 532
192.168.1.50 - - [12/Jun/2026:17:00:05 +0300] "POST /login HTTP/1.1" 401 532
192.168.1.50 - - [12/Jun/2026:17:00:06 +0300] "POST /login HTTP/1.1" 401 532
192.168.1.50 - - [12/Jun/2026:17:00:07 +0300] "POST /login HTTP/1.1" 401 532
192.168.1.50 - - [12/Jun/2026:17:00:08 +0300] "POST /login HTTP/1.1" 401 532
192.168.1.50 - - [12/Jun/2026:17:00:09 +0300] "POST /login HTTP/1.1" 401 532
192.168.1.50 - - [12/Jun/2026:17:00:10 +0300] "POST /login HTTP/1.1" 401 532
192.168.1.50 - - [12/Jun/2026:17:00:11 +0300] "POST /login HTTP/1.1" 401 532
192.168.1.55 - - [12/Jun/2026:17:05:00 +0300] "GET /index.html HTTP/1.1" 200 2326
10.0.3.15 - - [12/Jun/2026:17:06:12 +0300] "GET /images/logo.png HTTP/1.1" 200 4512
"""


def parse_logs(raw_text):
    records = []
    for line in raw_text.strip().splitlines():
        match = LOG_PATTERN.match(line)
        if match:
            records.append(match.groups())
    return pd.DataFrame(
        records, columns=["ip", "timestamp", "method", "url", "status"]
    )


def find_brute_force(df, threshold=FAILED_LOGIN_THRESHOLD):
    counts = df["ip"].value_counts()
    return counts[counts > threshold]


if __name__ == "__main__":
    logs = parse_logs(SAMPLE_LOGS)
    suspects = find_brute_force(logs)
    if suspects.empty:
        print("No suspicious IPs found.")
    else:
        for ip, count in suspects.items():
            print(f"Suspicious IP {ip}: {count} requests")
