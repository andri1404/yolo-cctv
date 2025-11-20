@echo off
echo ========================================
echo   CCTV YOLO Detection System
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python tidak ditemukan!
    echo Silakan install Python terlebih dahulu dari https://www.python.org/
    pause
    exit /b 1
)

echo [1/3] Checking Python installation...
python --version

echo.
echo [2/3] Checking dependencies...
pip show flask >nul 2>&1
if errorlevel 1 (
    echo Installing dependencies...
    pip install -r requirements.txt
) else (
    echo Dependencies already installed.
)

echo.
echo [3/3] Starting application...
echo.
echo ========================================
echo Server akan berjalan di: http://localhost:5000
echo Tekan Ctrl+C untuk stop server
echo ========================================
echo.

python app.py

pause
