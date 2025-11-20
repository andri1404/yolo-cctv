@echo off
chcp 65001 >nul
color 0A
cls

echo.
echo ========================================
echo   🎥 CCTV YOLO DETECTION SYSTEM
echo   53 CCTV Banjarkab Siap Digunakan!
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    goto :no_python
)

REM Python found, check dependencies
echo ✅ Python terdeteksi!
python --version
echo.

REM Check if Flask installed
python -c "import flask" >nul 2>&1
if errorlevel 1 (
    echo [!] Dependencies belum terinstall
    echo.
    echo Installing dependencies...
    echo Tunggu 3-5 menit...
    echo.
    python -m pip install --upgrade pip --quiet
    python -m pip install -r requirements.txt
    if errorlevel 1 (
        echo.
        echo ❌ ERROR: Gagal install dependencies
        echo.
        echo Coba manual:
        echo   pip install -r requirements.txt
        echo.
        pause
        exit /b 1
    )
    echo.
    echo ✅ Dependencies terinstall!
    echo.
)

REM Start the application
echo ========================================
echo   🚀 STARTING APPLICATION
echo ========================================
echo.
echo Server akan jalan di: http://localhost:5000
echo.
echo CARA IMPORT CAMERAS:
echo 1. Biarkan ini tetap jalan
echo 2. Buka CMD baru
echo 3. Ketik: python import_all_banjarkab.py
echo.
echo Atau tambah manual via web interface
echo.
echo ========================================
echo Press Ctrl+C untuk stop server
echo ========================================
echo.

python app.py

goto :end

:no_python
cls
echo.
echo ========================================
echo   ⚠️  PYTHON BELUM TERINSTALL
echo ========================================
echo.
echo Python diperlukan untuk menjalankan aplikasi ini.
echo.
echo PILIHAN:
echo.
echo [1] Download Python Otomatis (Recommended)
echo [2] Buka website python.org (Manual)
echo [3] Exit
echo.
set /p choice="Pilih (1/2/3): "

if "%choice%"=="1" goto :download_python
if "%choice%"=="2" goto :open_website
if "%choice%"=="3" goto :end

goto :no_python

:download_python
echo.
echo Downloading Python 3.11...
echo.
powershell -Command "& {Write-Host 'Downloading...'; Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.11.0/python-3.11.0-amd64.exe' -OutFile '%TEMP%\python_installer.exe'; Write-Host 'Download complete!'; Start-Process '%TEMP%\python_installer.exe' -Wait; Remove-Item '%TEMP%\python_installer.exe'}"
echo.
echo ========================================
echo PENTING! Saat instalasi:
echo ✅ CENTANG "Add Python to PATH"
echo ✅ Pilih "Install Now"
echo ========================================
echo.
echo Setelah install selesai:
echo 1. RESTART Command Prompt ini
echo 2. Jalankan file ini lagi
echo.
pause
exit

:open_website
echo.
echo Membuka python.org...
start https://www.python.org/downloads/
echo.
echo ========================================
echo CARA INSTALL:
echo ========================================
echo 1. Download Python (tombol kuning)
echo 2. Jalankan installer
echo 3. ✅ CENTANG "Add Python to PATH"
echo 4. Klik "Install Now"
echo 5. Tunggu sampai selesai
echo 6. RESTART Command Prompt
echo 7. Jalankan file ini lagi
echo ========================================
echo.
pause
exit

:end
