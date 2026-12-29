import re
from collections import Counter

THRESHOLD = 5
pattern = re.compile(r"(Failed|Accepted) password for (?:invalid user )?(\S+) from (\S+)")

failed = Counter()
compromised = []

with open("auth.log") as log:
    for line in log:
        match = pattern.search(line)
        if not match:
            continue
        result, user, ip = match.groups()
        if result == "Failed":
            failed[ip] += 1
        elif failed[ip] >= THRESHOLD:
            compromised.append((ip, user))

report = ["=== Login Analysis Report ==="]
for ip, count in failed.most_common():
    status = "ALERT: possible brute force" if count >= THRESHOLD else "ok"
    report.append(f"{ip}: {count} failed attempts - {status}")

for ip, user in compromised:
    report.append(f"CRITICAL: {ip} logged in as '{user}' after repeated failures")

text = "\n".join(report)
print(text)

with open("report.txt", "w") as f:
    f.write(text + "\n")