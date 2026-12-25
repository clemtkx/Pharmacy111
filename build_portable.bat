@echo off
setlocal
cd /d "%~dp0"

if not exist ".venv\Scripts\python.exe" (
    echo Run setup.bat first to create the build environment.
    pause
    exit /b 1
)

echo [0/3] Checking PyInstaller ...
".venv\Scripts\python.exe" -c "import PyInstaller" >nul 2>nul
if errorlevel 1 (
    ".venv\Scripts\python.exe" -m pip install pyinstaller
    if errorlevel 1 (
        echo Could not install PyInstaller. Check the internet connection.
        pause
        exit /b 1
    )
)

echo [1/3] Building Pharmacy111.exe ...
".venv\Scripts\python.exe" -m PyInstaller --noconfirm --clean --onedir --windowed --name Pharmacy111 --collect-all playwright --distpath dist --workpath build --specpath build "111_Triage_gui.py"
if errorlevel 1 (
    echo Build failed.
    pause
    exit /b 1
)

echo [2/3] Adding README.txt ...
copy /y "portable_README.txt" "dist\Pharmacy111\README.txt" >nul

echo [3/3] Creating dist\Pharmacy111-Portable.zip ...
if exist "dist\Pharmacy111-Portable.zip" del "dist\Pharmacy111-Portable.zip"
powershell -NoProfile -Command "Compress-Archive -Path 'dist\Pharmacy111' -DestinationPath 'dist\Pharmacy111-Portable.zip'"
if errorlevel 1 (
    echo Could not create the zip.
    pause
    exit /b 1
)

echo.
echo Done! Portable app: dist\Pharmacy111\Pharmacy111.exe
echo                      dist\Pharmacy111-Portable.zip
pause
endlocal
