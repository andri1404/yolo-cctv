# 📦 Panduan Instalasi Lengkap

Panduan step-by-step untuk menginstall dan menjalankan CCTV YOLO Detection System.

## 📋 System Requirements

### Minimum:
- **OS**: Windows 10/11, Linux (Ubuntu 18.04+), macOS 10.14+
- **CPU**: Intel Core i3 / AMD Ryzen 3
- **RAM**: 4GB
- **Storage**: 3GB free space
- **Internet**: Untuk download dependencies dan model

### Recommended:
- **OS**: Windows 11, Ubuntu 22.04, macOS 13+
- **CPU**: Intel Core i5 / AMD Ryzen 5
- **RAM**: 8GB+
- **GPU**: NVIDIA GTX 1050 atau lebih tinggi (opsional)
- **Storage**: 5GB free space

---

## 🚀 Metode Instalasi

Pilih salah satu metode instalasi di bawah ini:

### **Metode 1: Auto Setup (Recommended)** ⭐

Cara termudah dan tercepat!

#### Windows:
```bash
# 1. Install Python dari https://www.python.org/downloads/
#    PENTING: Centang "Add Python to PATH"!

# 2. Buka Command Prompt di folder project
cd C:\Users\Administrator\Downloads\yolo

# 3. Jalankan setup wizard
python setup.py

# 4. Jalankan aplikasi
python app.py
```

#### Linux/Mac:
```bash
# 1. Install Python (biasanya sudah terinstall)
sudo apt update
sudo apt install python3 python3-pip

# 2. Masuk ke folder project
cd ~/Downloads/yolo

# 3. Jalankan setup wizard
python3 setup.py

# 4. Jalankan aplikasi
python3 app.py
```

---

### **Metode 2: Docker** 🐳

Tidak perlu install Python! Hanya butuh Docker.

#### Install Docker:

**Windows:**
- Download Docker Desktop: https://www.docker.com/products/docker-desktop/
- Install dan restart komputer

**Linux:**
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
sudo usermod -aG docker $USER
```

**macOS:**
- Download Docker Desktop: https://www.docker.com/products/docker-desktop/

#### Jalankan dengan Docker:

```bash
# 1. Masuk ke folder project
cd C:\Users\Administrator\Downloads\yolo

# 2. Build dan jalankan
docker-compose up --build

# Atau manual:
docker build -t cctv-yolo .
docker run -p 5000:5000 cctv-yolo
```

✅ **Aplikasi akan jalan di**: http://localhost:5000

---

### **Metode 3: Manual Installation**

Untuk yang ingin kontrol penuh atas instalasi.

#### Step 1: Install Python

**Windows:**
1. Download dari https://www.python.org/downloads/
2. Run installer
3. ✅ **CENTANG "Add Python to PATH"**
4. Klik "Install Now"
5. Verify: `python --version`

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
python3 --version
```

**macOS:**
```bash
# Using Homebrew
brew install python3
python3 --version
```

#### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### Step 3: Install Dependencies

```bash
# Upgrade pip
pip install --upgrade pip

# Install requirements
pip install -r requirements.txt
```

**Troubleshooting install:**

Jika error saat install OpenCV di Windows:
```bash
pip install opencv-python-headless
```

Jika error di Linux:
```bash
sudo apt install libgl1-mesa-glx libglib2.0-0
pip install -r requirements.txt
```

#### Step 4: Download YOLO Model

Model akan otomatis download saat pertama kali run. Atau download manual:

```bash
python -c "from ultralytics import YOLO; YOLO('yolov8n.pt')"
```

#### Step 5: Run Application

```bash
python app.py
```

---

## 🧪 Verifikasi Instalasi

### Test 1: Check Dependencies
```bash
python -c "import flask, cv2, numpy, ultralytics; print('✅ All dependencies OK!')"
```

### Test 2: Check YOLO
```bash
python -c "from ultralytics import YOLO; m = YOLO('yolov8n.pt'); print('✅ YOLO OK!')"
```

### Test 3: Test Webcam (opsional)
```bash
python test_camera.py 0
```

### Test 4: Run Application
```bash
python app.py
```

Buka browser: http://localhost:5000

Jika muncul interface aplikasi, **instalasi berhasil!** 🎉

---

## 🔧 Troubleshooting

### Problem: `python: command not found`

**Solusi:**
- Pastikan Python sudah terinstall: `python --version`
- Di Linux/Mac, gunakan `python3` bukan `python`
- Di Windows, pastikan "Add to PATH" dicentang saat install

### Problem: `pip: command not found`

**Solusi:**
```bash
# Windows
python -m pip --version

# Linux/Mac
sudo apt install python3-pip
```

### Problem: Permission denied (Linux/Mac)

**Solusi:**
```bash
# Gunakan virtual environment
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Problem: OpenCV error di Windows

**Solusi:**
```bash
pip uninstall opencv-python
pip install opencv-python-headless
```

### Problem: Port 5000 sudah digunakan

**Solusi:**
Edit `app.py` baris terakhir, ganti port:
```python
app.run(debug=True, host='0.0.0.0', port=8080, threaded=True)
```

### Problem: YOLO model tidak terdownload

**Solusi:**
```bash
# Download manual
wget https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt

# Atau
curl -L https://github.com/ultralytics/assets/releases/download/v0.0.0/yolov8n.pt -o yolov8n.pt
```

### Problem: Aplikasi lambat/lag

**Solusi:**
1. Edit `config.py`, set `YOLO_MODEL = 'yolov8n.pt'` (model terkecil)
2. Kurangi FPS: `STREAM_FPS = 15`
3. Kurangi jumlah camera aktif
4. Gunakan GPU jika tersedia

---

## 🎯 Next Steps

Setelah instalasi berhasil:

1. **Baca dokumentasi**: [README.md](README.md)
2. **Pelajari cara pakai**: [USAGE.md](USAGE.md)
3. **Test webcam**: `python test_camera.py 0`
4. **Extract CCTV URLs**: `python extract_cctv_urls.py`
5. **Mulai deteksi**: Buka http://localhost:5000

---

## 💡 Tips

- Gunakan **virtual environment** untuk menghindari konflik dependencies
- Gunakan **Docker** jika tidak mau ribet install Python
- Gunakan **GPU** untuk performa lebih cepat (butuh CUDA)
- Backup file `config.py` sebelum update aplikasi

---

## 📞 Bantuan

Jika masih ada masalah:
1. Cek [README.md](README.md) untuk dokumentasi
2. Cek [USAGE.md](USAGE.md) untuk cara penggunaan
3. Buat issue di repository

**Selamat menggunakan! 🚀**
