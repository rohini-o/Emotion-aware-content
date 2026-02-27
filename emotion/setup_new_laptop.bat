@echo off
setlocal
echo ====================================================
echo   EduSense AI - New Laptop Setup Tool
echo ====================================================
echo.

:: 1. Check for Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH.
    echo Please install Python from python.org and try again.
    pause
    exit /b
)

:: 2. Create Virtual Environment
echo [1/3] Creating virtual environment (.venv)...
python -m venv .venv
if %errorlevel% neq 0 (
    echo [ERROR] Failed to create virtual environment.
    pause
    exit /b
)

:: 3. Install Requirements
echo [2/3] Installing dependencies (this may take a few minutes)...
.venv\Scripts\python.exe -m pip install --upgrade pip
.venv\Scripts\pip.exe install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies. Check your internet connection.
    pause
    exit /b
)

:: 4. Check for .env
echo [3/3] Checking for .env file...
if not exist .env (
    echo [WARNING] .env file not found! 
    echo Please create a .env file with your GEMINI_API_KEY.
    echo Example: GEMINI_API_KEY=your_key_here > .env
) else (
    echo [OK] .env file found.
)

echo.
echo ====================================================
echo   SETUP COMPLETE!
echo   You can now run the app using 'run_app.bat'
echo ====================================================
pause
