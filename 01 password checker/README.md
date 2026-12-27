# Password Strength Checker

A Python command-line tool that rates a password as weak, medium or strong.

## Features
- Checks length, uppercase, lowercase, numbers and symbols
- Detects common passwords, even with numbers or symbols added at the end
- Suggests what to improve

## How to run
    python checker.py

## What I learned
Meeting complexity rules does not make a password strong:
Password@123 passes all five checks but is easy to guess.

## Limitations
The common-password list is very small. A real tool would check
against a large breached-password list.