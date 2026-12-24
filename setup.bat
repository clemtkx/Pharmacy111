@echo off
setlocal
cd /d "%~dp0"

echo === Honicknowle 111 Self-Triage: first-time setup ===
echo.

if exist ".venv\Scripts\python.exe" (
    ".venv\Scripts\python.exe" -c "import playwright" >nul 2>nul
    if not errorlevel 1 (
        echo [1/3] Using existing virtual environment in .venv ...
        goto :install
    )
)

if exist ".venv" (
    echo [1/3] Recreating virtual environment in .venv ...
    rmdir /s /q .venv
) else (
    echo [1/3] Creating virtual environment in .venv ...
)
py -3 -m venv .venv >nul 2>nul
if not errorlevel 1 goto :install
python -m venv .venv >nul 2>nul
if not errorlevel 1 goto :install

echo.
echo Python 3 was not found.
echo Install Python from https://www.python.org/downloads/ and tick "Add python.exe to PATH".
pause
exit /b 1

:install
echo [2/3] Installing Python packages ...
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo.
    echo Failed to install the Python packages. Check the internet connection and try again.
    pause
    exit /b 1
)

echo [3/3] Installing the Playwright Chromium browser (one-time download) ...
".venv\Scripts\python.exe" -m playwright install chromium
if errorlevel 1 (
    echo.
    echo Failed to install the Chromium browser. Check the internet connection and try again.
    pause
    exit /b 1
)

echo.
echo Setup complete! Double-click launch_gui.bat to start the program.
pause
endlocal
