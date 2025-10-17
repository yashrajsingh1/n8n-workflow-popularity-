@echo off
echo ========================================
echo n8n Workflow Popularity Dashboard
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python 3.8+ and try again
    pause
    exit /b 1
)

REM Check if we're in the right directory
if not exist "main.py" (
    echo Error: Please run this from the project directory
    echo Current directory: %CD%
    pause
    exit /b 1
)

REM Install dependencies if requirements.txt exists
if exist "requirements.txt" (
    echo Installing/updating dependencies...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo Warning: Failed to install some dependencies
        echo You may need to run: pip install -r requirements.txt
        echo.
    )
)

REM Start the application
echo Starting n8n Workflow Popularity Dashboard...
echo.
python start.py

pause
