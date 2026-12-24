@echo off
setlocal
cd /d "%~dp0"

if exist ".venv\Scripts\python.exe" (
    set "PY=.venv\Scripts\python.exe"
    goto :run
)

py -3 --version >nul 2>nul
if not errorlevel 1 (
    set "PY=py -3"
    goto :run
)

python --version >nul 2>nul
if not errorlevel 1 (
    set "PY=python"
    goto :run
)

echo Python was not found.
echo Run setup.bat first to set up the environment.
pause
exit /b 1

:run
%PY% "111_Triage_gui.py"
if errorlevel 1 (
    echo.
    echo The application exited with an error.
    pause
)
endlocal
