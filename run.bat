@echo off
rem AirHomeCaster launcher - streams Windows audio to AirPlay devices.
rem
rem We deliberately start python.exe (not pythonw.exe): on some systems
rem pythonw.exe never receives the reply to the second RTSP SETUP, so AirPlay
rem audio setup hangs forever and every device looks unreachable. python.exe
rem plus a hidden window behaves correctly.
rem
rem The bundled venv (.venv next to this script) is tried first. To pin a
rem specific interpreter, set PYEXE_OVERRIDE below.

setlocal enabledelayedexpansion

rem --- 1. explicit override (edit this line if needed) ---
set "PYEXE_OVERRIDE="
if defined PYEXE_OVERRIDE goto :launch

rem --- 2. collect candidate interpreters ---
set "CANDIDATES="
for %%D in (
    "%~dp0.venv\Scripts"
    "%USERPROFILE%\anaconda3"
    "%USERPROFILE%\miniconda3"
    "%ProgramData%\anaconda3"
    "%ProgramData%\miniconda3"
    "%LOCALAPPDATA%\Programs\Python\Python312"
    "%LOCALAPPDATA%\Programs\Python\Python311"
    "%LOCALAPPDATA%\Programs\Python\Python310"
) do (
    if exist "%%~D\python.exe" (
        set "CANDIDATES=!CANDIDATES! "%%~D\python.exe""
    ) else if exist "%%~D\pythonw.exe" (
        set "CANDIDATES=!CANDIDATES! "%%~D\pythonw.exe""
    )
)
where python.exe >nul 2>nul && set "CANDIDATES=!CANDIDATES! python.exe"

rem --- 3. pick the first candidate that can import the required packages ---
for %%P in (%CANDIDATES%) do (
    "%%~P" -c "import pyatv, soundcard, scipy" >nul 2>&1
    if not errorlevel 1 (
        set "PYEXE_OVERRIDE=%%~P"
        goto :launch
    )
)

echo.
echo  [AirHomeCaster] No Python found with the required packages.
echo  Install them with:
echo      pip install pyatv soundcard scipy numpy pycaw comtypes pystray pillow
echo  Then edit run.bat and set PYEXE_OVERRIDE to your python.exe.
echo.
pause
exit /b 1

:launch
cd /d "%~dp0"
powershell -NoProfile -WindowStyle Hidden -Command "Start-Process -WindowStyle Hidden -FilePath '!PYEXE_OVERRIDE!' -ArgumentList '%~dp0launch.py' -WorkingDirectory '%~dp0'"
if errorlevel 1 start "AirHomeCaster" /min /D "%~dp0" "!PYEXE_OVERRIDE!" launch.py
exit /b 0
