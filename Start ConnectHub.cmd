@echo off
cd /d "%~dp0"
py -3 -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>&1
if not errorlevel 1 goto launcher
python -c "import sys; sys.exit(sys.version_info < (3,10))" >nul 2>&1
if not errorlevel 1 goto direct
echo Install Python 3.10 or newer from python.org and enable PATH or the Python launcher.
pause
exit /b 1
:launcher
py -3 server.py
goto done
:direct
python server.py
:done
if errorlevel 1 pause
