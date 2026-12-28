# TCP Port Scanner

A Python tool that finds open TCP ports on a computer.

## Features
- Multithreaded scanning (100 threads)
- Shows the standard service name for each open port
- Reports the time taken

## How to run
    python scanner.py

## What I learned
- Scanning ports one at a time was very slow; with threads,
  1024 ports took 5.6 seconds.
- Used netstat to find which process was listening on port 80.

## Note
Scan only systems you own or have written permission to test.