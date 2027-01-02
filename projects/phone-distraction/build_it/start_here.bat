@echo off
title Get ready for your focus coach
cd /d "%~dp0"
set PYTHONUTF8=1
python --version >nul 2>nul
if errorlevel 1 (
  echo.
  echo   STOP: Python was not found.
  echo   DO THIS: install Python 3.12 from python.org and tick "Add python.exe to PATH". Then double-click this file again.
  if not defined CI start https://www.python.org/downloads/release/python-31210/
  if not defined CI pause
  exit /b 1
)
echo   Installing the packages. The first time it is large: about 5 to 10 minutes.
python -m pip install -q --disable-pip-version-check -r requirements.txt
if errorlevel 1 (
  echo.
  echo   STOP: the packages could not be installed. Read the red lines above.
  echo   DO THIS: check the internet. With Python 3.14 or newer, install Python 3.12.
  if not defined CI pause
  exit /b 1
)
python get_ready.py
set RESULT=%errorlevel%
if not defined CI pause
exit /b %RESULT%
