# HTTP Security Header Checker

A Python tool that checks which security headers a website sends.

## Features
- Checks 5 common security headers
- Explains what each missing header does
- Gives a score out of 5

## Setup
    python -m pip install truststore

## How to run
    python checker.py

## Sample results
- github.com: 5/5
- example.com: 0/5

## What I learned
I hit a certificate verification error and fixed it using truststore,
without disabling verification.

## Limitations
It only checks that a header exists, not whether its value is strong.