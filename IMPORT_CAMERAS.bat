@echo off
chcp 65001 >nul
color 0B
cls

echo.
echo ========================================
echo   📥 IMPORT 53 CCTV BANJARKAB
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python belum terinstall!
    echo.
    echo Jalankan dulu: JALANKAN_SEKARANG.bat
    echo.
    pause
    exit /b 1
)

REM Check if app is running
echo Checking if app is running...
curl -s http://localhost:5000/list_cameras >nul 2>&1
if errorlevel 1 (
    echo.
    echo ❌ Aplikasi belum running!
    echo.
    echo Jalankan dulu di CMD lain:
    echo   JALANKAN_SEKARANG.bat
    echo.
    echo Atau:
    echo   python app.py
    echo.
    pause
    exit /b 1
)

echo ✅ App detected!
echo.

REM Import cameras
echo ========================================
echo   🚀 IMPORTING CAMERAS
echo ========================================
echo.
echo Ini akan import 53 cameras dari Banjarkab
echo Tunggu beberapa detik...
echo.

python import_all_banjarkab.py

echo.
echo ========================================
echo DONE!
echo ========================================
echo.
echo Buka browser: http://localhost:5000
echo.
pause
