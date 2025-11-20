#!/bin/bash

echo "========================================"
echo "   CCTV YOLO Detection System"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python3 tidak ditemukan!"
    echo "Silakan install Python terlebih dahulu"
    exit 1
fi

echo "[1/3] Checking Python installation..."
python3 --version

echo
echo "[2/3] Checking dependencies..."
if ! pip3 show flask &> /dev/null; then
    echo "Installing dependencies..."
    pip3 install -r requirements.txt
else
    echo "Dependencies already installed."
fi

echo
echo "[3/3] Starting application..."
echo
echo "========================================"
echo "Server akan berjalan di: http://localhost:5000"
echo "Tekan Ctrl+C untuk stop server"
echo "========================================"
echo

python3 app.py
