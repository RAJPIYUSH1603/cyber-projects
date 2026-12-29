# Simple Honeypot

A Python honeypot that listens on a fake service port and records connections.

## Features
- Listens on port 2222 and shows a fake login prompt
- Logs time, source address and data sent
- Saves all records to honeypot.log

## How to run
    python honeypot.py

## Testing
My TCP port scanner (project 02) found port 2222 open, and the
honeypot logged the scan. It also captured a request sent with curl.

## Limitations
Runs only on localhost, handles one connection at a time and does not
imitate a real service in depth.