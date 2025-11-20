# ⚡ Quick Start Guide

Panduan super cepat untuk langsung mulai menggunakan aplikasi!

---

## 🚀 Instalasi Cepat

### Windows (1 menit)

1. **Install Python**: https://www.python.org/downloads/
   - ✅ Centang "Add Python to PATH"

2. **Double-click**: `run.bat`

3. **Buka browser**: http://localhost:5000

**SELESAI!** 🎉

---

### Linux/Mac (1 menit)

```bash
# 1. Install dependencies
python3 setup.py

# 2. Run
python3 app.py
```

**Buka browser**: http://localhost:5000

---

### Docker (30 detik)

```bash
docker-compose up
```

**Buka browser**: http://localhost:5000

---

## 🎥 Tambah Camera (3 cara)

### 1️⃣ Webcam (paling mudah)

Di web interface:
- Nama: `My Webcam`
- URL: `0`
- Klik **Tambah Camera**

### 2️⃣ URL Stream

Di web interface:
- Nama: `Camera 1`
- URL: `rtsp://admin:password@192.168.1.100:554/stream1`
- Klik **Tambah Camera**

### 3️⃣ Parse Website

Di web interface:
- Masukkan URL: `https://cctv.banjarkab.go.id/`
- Klik **Parse Website**

---

## 🔍 Dapat URL Stream CCTV

### Cara termudah:

1. Buka website CCTV di browser
2. Tekan **F12**
3. Tab **Network** → Filter **Media**
4. Refresh halaman (F5)
5. Cari file `.m3u8` atau `.mp4`
6. Copy URL → Paste ke aplikasi

### Atau gunakan script:

```bash
python extract_cctv_urls.py
```

Lihat hasil di `cameras_found.json`

---

## ⚙️ Settings Cepat

Edit `config.py`:

```python
# Model (pilih salah satu)
YOLO_MODEL = 'yolov8n.pt'  # Cepat (recommended)
YOLO_MODEL = 'yolov8m.pt'  # Akurat (butuh GPU)

# FPS
STREAM_FPS = 30  # Smooth
STREAM_FPS = 15  # Balanced
STREAM_FPS = 10  # Hemat

# Port
FLASK_PORT = 5000  # Default
FLASK_PORT = 8080  # Alternative
```

---

## 🧪 Test Camera

```bash
# Test webcam
python test_camera.py 0

# Test URL
python test_camera.py rtsp://192.168.1.100:554/stream1
```

---

## 🛑 Troubleshooting Cepat

### Stream tidak muncul?
```bash
python test_camera.py <url>
```

### Aplikasi lambat?
```python
# Edit config.py
YOLO_MODEL = 'yolov8n.pt'
STREAM_FPS = 10
```

### Port 5000 dipakai?
```python
# Edit config.py
FLASK_PORT = 8080
```

---

## 📚 Dokumentasi Lengkap

- [README.md](README.md) - Overview
- [INSTALL.md](INSTALL.md) - Instalasi detail
- [USAGE.md](USAGE.md) - Cara pakai lengkap

---

## 🎯 Format URL Stream

```bash
# Webcam
0, 1, 2

# RTSP
rtsp://username:password@ip:port/stream
rtsp://192.168.1.100:554/stream1

# HTTP
http://192.168.1.100:8080/video
http://example.com/stream.m3u8

# HTTPS
https://example.com/live/camera.mjpg
```

---

## ✅ Checklist

- [ ] Python terinstall
- [ ] Dependencies terinstall (`pip install -r requirements.txt`)
- [ ] Aplikasi jalan (`python app.py`)
- [ ] Browser buka http://localhost:5000
- [ ] Camera ditambahkan
- [ ] Deteksi berjalan

---

**Sudah jalan? Selamat! 🎉**

**Masih error? Baca**: [INSTALL.md](INSTALL.md)
