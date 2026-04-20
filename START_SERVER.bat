@echo off
title Curalis AI Server
color 0A
cls

echo.
echo  ============================================
echo   CURALIS AI - Starting Server
echo  ============================================
echo.

REM Move to project root (wherever this bat file lives)
cd /d "%~dp0"

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo  [ERROR] Python not found. Install Python 3.8+ from python.org
    pause
    exit /b 1
)

REM Install required packages silently
echo  [1/3] Checking dependencies...
pip install fastapi "uvicorn[standard]" python-multipart pydantic-settings "python-jose[cryptography]" python-dotenv pypdf python-docx requests -q 2>nul
echo  [1/3] Dependencies OK

REM Check model file
if not exist "data\cura_model.joblib" (
    echo  [2/3] Training ML model - first time only, please wait 2-3 minutes...
    python train_model.py
    echo  [2/3] Model trained OK
) else (
    echo  [2/3] ML model found - OK
)

echo  [3/3] Starting server...
echo.
echo  ============================================
echo   App is running at: http://localhost:8000
echo   Opening Chrome automatically...
echo  ============================================
echo.
echo  Press Ctrl+C to stop the server
echo.

REM Start from backend/api directory
cd backend\api

REM Open Chrome after 3 seconds (in background)
start /b cmd /c "timeout /t 3 /nobreak >nul && start chrome http://localhost:8000"

REM Start the server (blocking)
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

pause
