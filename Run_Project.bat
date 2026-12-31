@echo off
title Password Strength Checker
python --version >nul 2>&1
if errorlevel 1 (
    echo Python was not found. Install Python 3 from https://www.python.org/downloads/
    echo During installation, select "Add Python to PATH".
    pause
    exit /b 1
)
python password_checker.py
if errorlevel 1 pause
