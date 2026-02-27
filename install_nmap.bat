@echo off
REM Install nmap on Windows via chocolatey or scoop
REM This script checks if nmap is installed and provides installation instructions

echo.
echo ===== Nmap Installation Check =====
echo.

REM Check if nmap is already installed
WHERE nmap >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    echo [OK] Nmap is installed and available in PATH
    nmap --version
    echo.
    goto end
)

echo [ERROR] Nmap was not found in your system PATH.
echo.
echo Installation Options:
echo.
echo Option 1: Use Chocolatey (recommended if you have it)
echo   Set-ExecutionPolicy AllSigned
echo   choco install nmap
echo.
echo Option 2: Download installer from nmap.org
echo   Visit: https://nmap.org/download.html
echo   Download the Windows installer (e.g., nmap-7.93-setup.exe)
echo   Run the installer and accept default settings
echo.
echo Option 3: Use Scoop (if installed)
echo   scoop install nmap
echo.
echo After installation, restart VS Code to reload the PATH.
echo.

:end
pause
