@echo off
title Spotify Smart Ad Muter - Install
cd /d "%~dp0"

echo Checking for Python...
where python >nul 2>nul
if %errorlevel% neq 0 (
    echo.
    echo Python is not installed or not on PATH.
    echo Install Python from https://www.python.org/downloads/ and tick "Add Python to PATH", then run this file again.
    echo.
    pause
    exit /b 1
)

echo Installing the libraries this tool needs...
python -m pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo.
    echo Something failed while installing libraries. Check your internet connection and try again.
    echo.
    pause
    exit /b 1
)

echo Setting up the ad muter...
python main.py install

echo.
echo Done. Spotify ads will now mute themselves, and the tool will start on every login.
echo To stop it later, run:  python main.py uninstall
echo.
pause
