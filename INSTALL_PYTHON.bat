@echo off
echo ========================================
echo   AUTO INSTALL PYTHON + DEPENDENCIES
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if not errorlevel 1 (
    echo [OK] Python sudah terinstall!
    python --version
    goto :install_deps
)

echo [!] Python belum terinstall.
echo.
echo Pilih metode instalasi:
echo.
echo 1. Download otomatis dari python.org (Recommended)
echo 2. Install manual (buka browser)
echo 3. Skip (saya sudah install tapi belum di PATH)
echo.
set /p choice="Pilih (1/2/3): "

if "%choice%"=="1" goto :auto_install
if "%choice%"=="2" goto :manual_install
if "%choice%"=="3" goto :install_deps

:auto_install
echo.
echo [1/3] Downloading Python installer...
powershell -Command "& {Invoke-WebRequest -Uri 'https://www.python.org/ftp/python/3.11.0/python-3.11.0-amd64.exe' -OutFile 'python_installer.exe'}"

echo [2/3] Installing Python...
echo PENTING: Akan membuka installer. PASTIKAN CENTANG 'Add Python to PATH'!
pause
start /wait python_installer.exe

echo [3/3] Cleaning up...
del python_installer.exe

echo.
echo Python sudah terinstall!
echo Silakan RESTART terminal/cmd lalu jalankan script ini lagi.
pause
exit

:manual_install
echo.
echo Opening python.org di browser...
start https://www.python.org/downloads/
echo.
echo CARA INSTALL:
echo 1. Download Python (klik tombol kuning)
echo 2. Jalankan installer
echo 3. CENTANG "Add Python to PATH" !!!
echo 4. Klik Install Now
echo 5. Restart terminal/cmd
echo 6. Jalankan script ini lagi
echo.
pause
exit

:install_deps
echo.
echo ========================================
echo   INSTALLING DEPENDENCIES
echo ========================================
echo.

REM Upgrade pip
echo [1/3] Upgrading pip...
python -m pip install --upgrade pip

REM Install requirements
echo [2/3] Installing requirements...
echo This may take 5-10 minutes...
python -m pip install -r requirements.txt

REM Download YOLO model
echo [3/3] Downloading YOLO model...
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"

echo.
echo ========================================
echo   INSTALLATION COMPLETE!
echo ========================================
echo.
echo All dependencies installed successfully!
echo.
echo NEXT STEPS:
echo 1. Import Banjarkab cameras: python import_all_banjarkab.py
echo 2. Run application: python app.py
echo 3. Open browser: http://localhost:5000
echo.
pause
