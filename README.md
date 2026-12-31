# Cybersecurity Capstone: Password Strength Checker

## Project overview
This beginner-friendly Windows desktop application checks password characteristics and gives a simple strength rating: Weak, Medium, Strong, or Very weak.

## Features
- Checks length, uppercase/lowercase letters, numbers, and special characters.
- Warns about a small list of commonly used passwords.
- Gives suggestions for improvement.
- Includes show/hide and clear controls.
- Works offline and does not save or transmit entered passwords.

## Requirements
- Windows 10 or Windows 11
- Python 3.9 or later
- Tkinter (included with most standard Windows Python installations)
- No third-party Python packages

## How to run
1. Install Python 3 from https://www.python.org/downloads/ if it is not already installed.
2. During installation, enable **Add Python to PATH**.
3. Extract the ZIP file.
4. Open the project folder.
5. Double-click `Run_Project.bat`, or open Command Prompt in this folder and run:
   `python password_checker.py`

## How to test
Try sample passwords such as:
- `123456` (common password warning)
- `hello` (weak)
- `Hello123` (medium)
- `River!Cloud2026` (strong)

Do not use your real personal password for a classroom demonstration.

## Project limitations
This is an educational password-strength indicator, not a guarantee that a password is secure. It does not check passwords against live breach databases, estimate cracking time, or replace a password manager or multi-factor authentication. The common-password list is intentionally small. Use long, unique passwords or passphrases for real accounts.

## Privacy
The application evaluates the text locally in memory. It does not write passwords to files, print them, or send them over a network.
