# Failed Login Log Analyser

A Python tool that reads SSH login logs and flags suspicious activity.

## Features
- Counts failed logins for each IP address
- Alerts on 5 or more failures (possible brute force)
- Flags a successful login after repeated failures
- Saves the results to report.txt

## How to run
    python analyser.py

## What I learned
Using regular expressions to pull data from logs, and why a success
after many failures is more serious than the failures alone.

## Limitations
Counts failures over the whole file, not within a time window.
The sample log is made-up data.