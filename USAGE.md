# 📖 Panduan Penggunaan

Panduan lengkap cara menggunakan CCTV YOLO Detection System.

---

## 🚀 Quick Start

### 1. Jalankan Aplikasi

```bash
# Windows
python app.py
# atau double-click: run.bat

# Linux/Mac
python3 app.py
# atau: ./run.sh

# Docker
docker-compose up
```

### 2. Akses Web Interface

Buka browser ke: **http://localhost:5000**

---

## 🎥 Menambahkan CCTV Camera

Ada 3 cara untuk menambahkan camera:

### **Cara 1: Auto-Parse Website CCTV** 🔍

Untuk website CCTV yang sudah ada:

1. **Di web interface:**
   - Masukkan URL website CCTV (contoh: https://cctv.banjarkab.go.id/)
   - Klik tombol **"Parse Website"**
   - Tunggu proses parsing
   - Camera yang ditemukan akan otomatis ditambahkan

2. **Atau gunakan script:**
   ```bash
   python extract_cctv_urls.py
   ```
   - Script akan mencari semua URL stream
   - Hasil disimpan di `cameras_found.json`
   - Copy URL dari file JSON ke web interface

---

### **Cara 2: Input Manual** ✍️

Jika Anda sudah punya URL stream:

1. **Di web interface:**
   - Masukkan **Nama Camera** (contoh: "Bundaran HI")
   - Masukkan **Stream URL**
   - Klik **"Tambah Camera"**

2. **Format URL yang didukung:**

   **RTSP (paling umum):**
   ```
   rtsp://username:password@192.168.1.100:554/stream1
   rtsp://192.168.1.100:554/stream1
   ```

   **HTTP/HTTPS (MJPEG/HLS):**
   ```
   http://192.168.1.100:8080/video
   http://example.com/live/stream.m3u8
   https://example.com/live/camera1.mjpg
   ```

   **Webcam Lokal:**
   ```
   0    # Webcam default
   1    # Webcam kedua
   ```

---

### **Cara 3: Preset di Config** ⚙️

Untuk camera yang sering digunakan:

1. **Edit file `config.py`:**
   ```python
   PRESET_CAMERAS = [
       {
           'name': 'Bundaran HI',
           'url': 'rtsp://admin:pass@192.168.1.100:554/stream1'
       },
       {
           'name': 'Gerbang Tol',
           'url': 'http://192.168.1.101:8080/video'
       },
   ]
   ```

2. **Restart aplikasi**
3. Camera akan otomatis ditambahkan saat startup

---

## 🔍 Mendapatkan URL Stream CCTV

### Metode 1: Browser Developer Tools (Recommended)

1. **Buka website CCTV** di browser (contoh: https://cctv.banjarkab.go.id/)

2. **Buka DevTools:**
   - Tekan **F12** atau
   - Klik kanan → **Inspect** → Tab **Network**

3. **Filter traffic:**
   - Pilih filter **Media** atau **XHR**
   - Atau ketik di search: `m3u8`, `mp4`, `rtsp`, `mjpeg`

4. **Refresh halaman** (Ctrl+R atau F5)

5. **Lihat request yang muncul:**
   - Cari request dengan extension: `.m3u8`, `.mp4`, `.mjpg`
   - Atau URL yang mengandung kata: `stream`, `video`, `camera`

6. **Copy URL:**
   - Klik kanan pada request → **Copy** → **Copy URL**
   - Paste URL tersebut ke aplikasi

**Contoh yang dicari:**
```
✅ https://example.com/live/camera1/index.m3u8
✅ http://192.168.1.100:8080/stream.mjpg
✅ rtsp://192.168.1.100:554/stream1
```

---

### Metode 2: Inspect Element

1. **Klik kanan pada video player** di website
2. Pilih **Inspect Element**
3. **Cari tag HTML:**
   ```html
   <video src="...">
   <iframe src="...">
   <source src="...">
   ```
4. **Copy nilai dari atribut `src`**

---

### Metode 3: View Page Source

1. **Di website CCTV**, tekan **Ctrl+U**
2. **Search (Ctrl+F)** untuk:
   - `rtsp://`
   - `m3u8`
   - `stream`
   - `video`
3. **Copy URL yang ditemukan**

---

### Metode 4: Gunakan Extract Script

```bash
python extract_cctv_urls.py
```

Script akan otomatis:
- Mencari semua iframe, video, dan link
- Menganalisa JavaScript untuk URL
- Menyimpan hasil ke `cameras_found.json`

---

## 🎯 Menggunakan Deteksi YOLO

### Objek yang Dapat Dideteksi

YOLOv8 dapat mendeteksi **80 jenis objek** (COCO dataset):

**Kendaraan:**
- car, motorcycle, bus, truck, bicycle, boat, train, airplane

**Orang & Hewan:**
- person, dog, cat, bird, horse, sheep, cow, elephant, bear, zebra, giraffe

**Objek Umum:**
- backpack, umbrella, handbag, suitcase, bottle, cup, fork, knife, spoon
- chair, couch, bed, dining table, toilet, tv, laptop, cell phone
- Dan 50+ objek lainnya...

**Lihat daftar lengkap di `config.py`**

---

### Filter Deteksi Tertentu

Jika hanya ingin detect objek tertentu, edit `config.py`:

```python
# Hanya detect kendaraan
DETECT_CLASSES = ['car', 'motorcycle', 'bus', 'truck', 'bicycle']

# Hanya detect orang
DETECT_CLASSES = ['person']

# Detect semua (default)
DETECT_CLASSES = None
```

---

### Atur Confidence Threshold

Edit `config.py`:

```python
# Hanya tampilkan deteksi dengan confidence > 50%
CONFIDENCE_THRESHOLD = 0.5

# Lebih strict (hanya yang sangat yakin)
CONFIDENCE_THRESHOLD = 0.8

# Lebih loose (tampilkan lebih banyak)
CONFIDENCE_THRESHOLD = 0.3
```

---

## 🎨 Kustomisasi Tampilan

### Mengubah Port

Edit `config.py`:
```python
FLASK_PORT = 8080  # Ganti dari 5000 ke 8080
```

Atau edit `app.py` baris terakhir:
```python
app.run(debug=True, host='0.0.0.0', port=8080, threaded=True)
```

### Mengubah Model YOLO

Edit `config.py`:
```python
# Pilih salah satu:
YOLO_MODEL = 'yolov8n.pt'  # Nano - tercepat (recommended)
YOLO_MODEL = 'yolov8s.pt'  # Small - seimbang
YOLO_MODEL = 'yolov8m.pt'  # Medium - lebih akurat
YOLO_MODEL = 'yolov8l.pt'  # Large - sangat akurat (butuh GPU)
YOLO_MODEL = 'yolov8x.pt'  # XLarge - paling akurat (butuh GPU kuat)
```

**Catatan:** Model lebih besar = lebih akurat tapi lebih lambat

### Mengubah FPS

Edit `config.py`:
```python
STREAM_FPS = 30  # 30 FPS (smooth)
STREAM_FPS = 15  # 15 FPS (hemat resource)
STREAM_FPS = 10  # 10 FPS (sangat hemat)
```

### Tampilan Bounding Box

Edit `config.py`:
```python
SHOW_LABELS = True          # Tampilkan nama objek
SHOW_CONFIDENCE = True      # Tampilkan confidence score
BOX_THICKNESS = 2           # Ketebalan garis box (1-5)
FONT_SIZE = 0.5            # Ukuran font (0.3-1.0)
```

---

## 🧪 Testing & Debugging

### Test Camera Sebelum Digunakan

```bash
# Test webcam
python test_camera.py 0

# Test RTSP stream
python test_camera.py rtsp://admin:pass@192.168.1.100:554/stream1

# Test HTTP stream
python test_camera.py http://192.168.1.100:8080/video
```

Script akan:
- ✅ Cek apakah stream bisa dibuka
- 📊 Tampilkan resolution dan FPS
- 📈 Test read 10 frames dan hitung success rate

---

### Check Logs

Aplikasi akan print logs di terminal:

```
INFO: Stream opened successfully: Camera 1
INFO: Detection running on Camera 1
WARNING: Failed to read frame from Camera 2
ERROR: Failed to open stream: Camera 3
```

---

### Debug Mode

Edit `config.py`:
```python
FLASK_DEBUG = True   # Development
LOG_LEVEL = 'DEBUG'  # Verbose logging
```

---

## 📊 Performance Tips

### Untuk Multiple Cameras

1. **Gunakan model nano:**
   ```python
   YOLO_MODEL = 'yolov8n.pt'
   ```

2. **Kurangi FPS:**
   ```python
   STREAM_FPS = 15  # atau lebih rendah
   ```

3. **Limit jumlah camera:**
   ```python
   MAX_CAMERAS = 4  # Maksimal 4 camera sekaligus
   ```

### Untuk Laptop/PC Terbatas

```python
# config.py
YOLO_MODEL = 'yolov8n.pt'
STREAM_FPS = 10
DEFAULT_RESOLUTION = (480, 360)  # Resolusi lebih kecil
```

### Untuk High-End PC/Server

```python
# config.py
YOLO_MODEL = 'yolov8m.pt'  # atau 'yolov8l.pt' dengan GPU
STREAM_FPS = 30
USE_GPU = True
THREAD_POOL_SIZE = 8
```

---

## 🔌 Akses dari Devices Lain

### Dari HP/Tablet di Network yang Sama

1. **Cari IP address PC:**
   ```bash
   # Windows
   ipconfig

   # Linux/Mac
   ifconfig
   ```

2. **Di HP, buka browser:**
   ```
   http://192.168.1.XXX:5000
   ```
   (Ganti XXX dengan IP address PC Anda)

### Akses dari Internet (Advanced)

**Opsi 1: Port Forwarding** (di router)

**Opsi 2: Ngrok** (tunneling):
```bash
# Install ngrok
# Download dari https://ngrok.com/

# Run ngrok
ngrok http 5000

# Akan dapat URL public, contoh:
# https://abc123.ngrok.io
```

**⚠️ Warning:** Jangan expose ke internet jika ada camera sensitif!

---

## 🛑 Menghapus Camera

1. **Di web interface**, klik tombol **"Hapus"** di camera card
2. Atau restart aplikasi untuk reset semua camera

---

## 💾 Menyimpan Konfigurasi

Edit `config.py` untuk menyimpan settings secara permanen:

```python
# Camera favorites
PRESET_CAMERAS = [
    {'name': 'My Camera 1', 'url': 'rtsp://...'},
    {'name': 'My Camera 2', 'url': 'http://...'},
]

# Settings
YOLO_MODEL = 'yolov8n.pt'
STREAM_FPS = 20
CONFIDENCE_THRESHOLD = 0.6
```

---

## ❓ FAQ

**Q: Stream tidak muncul / error loading?**
- Cek URL stream benar
- Test dulu pakai `python test_camera.py <url>`
- Pastikan network bisa akses ke camera

**Q: Deteksi lambat?**
- Gunakan model `yolov8n.pt`
- Kurangi FPS
- Kurangi jumlah camera aktif

**Q: Tidak detect objek tertentu?**
- Cek `DETECT_CLASSES` di config.py
- Turunkan `CONFIDENCE_THRESHOLD`

**Q: Aplikasi crash?**
- Cek logs di terminal
- Pastikan dependencies terinstall semua
- Restart aplikasi

---

## 🎓 Advanced Usage

### Custom Model Training

Jika ingin train model sendiri:

```bash
# Install ultralytics
pip install ultralytics

# Train dengan dataset custom
yolo train data=custom.yaml model=yolov8n.pt epochs=100

# Gunakan model hasil training
# Edit config.py:
YOLO_MODEL = 'runs/detect/train/weights/best.pt'
```

---

## 📞 Support

Butuh bantuan? Cek:
- [README.md](README.md) - Overview
- [INSTALL.md](INSTALL.md) - Installation guide
- [config.py](config.py) - All settings

---

**Selamat menggunakan! 🚀**
