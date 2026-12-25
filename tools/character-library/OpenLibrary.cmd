@echo off
cd /d "%~dp0..\.."
".venv\Scripts\python.exe" scripts\character_vault.py dashboard
if errorlevel 1 (
  echo Refresh failed. Check the registry before continuing.
  pause
  exit /b 1
)
start "" "%~dp0index.html"
