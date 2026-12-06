@echo off
cd /d "%~dp0"
title BloomPath - Starting...
echo.
echo ========================================
echo   BloomPath - Adaptive Learning Platform
echo ========================================
echo.

:: Check if python is available
where python >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH.
    echo Please install Python from https://python.org
    echo.
    pause
    exit /b 1
)

:: Only start a new server if one isn't already running on port 8000
netstat -ano | findstr ":8000" | findstr "LISTENING" >nul 2>&1
if errorlevel 1 (
    echo Starting local server on port 8000...
    start "BloomPath Server" /min cmd /c "python -m http.server 8000"
    timeout /t 2 >nul
) else (
    echo Server already running on port 8000.
)

echo Opening BloomPath in your default browser...
start "" "http://localhost:8000"

echo.
echo BloomPath is running at http://localhost:8000
echo To stop the server, close the "BloomPath Server" window.
echo.
timeout /t 3 >nul
