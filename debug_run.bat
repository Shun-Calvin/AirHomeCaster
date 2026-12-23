@echo off
rem Debug launcher: same app, but pyatv protocol trace at DEBUG level.
rem The trace lands in airhomecaster_pyatv.log next to this file.
setlocal
cd /d "%~dp0"
rem make sure no stale instance holds the single-instance mutex
taskkill /f /im pythonw.exe >nul 2>&1
timeout /t 2 >nul
set AIRHOMECASTER_DEBUG=1
start "AirHomeCaster (debug)" /D "%~dp0" "%~dp0.venv\Scripts\pythonw.exe" launch.py
endlocal
