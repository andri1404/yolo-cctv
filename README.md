# 🎥 CCTV YOLO Detection System

Aplikasi web untuk streaming dan deteksi objek real-time menggunakan YOLO (You Only Look Once) dari feed CCTV.

## ✨ Fitur

- 🔍 **Auto-parsing** CCTV stream dari website
- 🎯 **Deteksi objek real-time** menggunakan YOLOv8
- 📹 **Multi-camera support** - streaming beberapa CCTV sekaligus
- 🌐 **Web interface** yang responsif dan modern
- ⚡ **Real-time streaming** dengan minimal latency
- 🎨 **Visualisasi deteksi** dengan bounding boxes dan labels

## 📋 Prerequisites

- Python 3.8 atau lebih tinggi
- Webcam atau akses ke CCTV stream (RTSP/HTTP/HLS)
- 4GB RAM minimum (8GB direkomendasikan untuk multiple streams)
- GPU (opsional, untuk performa lebih cepat)

## 🚀 Instalasi

### 1. Clone atau download repository ini

```bash
cd C:\Users\Administrator\Downloads\yolo
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

**Catatan:** Instalasi pertama akan memakan waktu karena akan download model YOLOv8. Pastikan koneksi internet stabil.

### 3. Download YOLO model (otomatis saat pertama kali run)

Model YOLOv8 nano (yolov8n.pt) akan otomatis diunduh saat aplikasi pertama kali dijalankan.

## 🎮 Cara Menggunakan

### 1. Jalankan aplikasi

```bash
python app.py
```

### 2. Buka browser

Akses aplikasi di: **http://localhost:5000**

### 3. Tambahkan CCTV Stream

Ada 2 cara menambahkan camera:

#### A. Auto-parsing dari website
1. Masukkan URL website CCTV (contoh: https://cctv.banjarkab.go.id/)
2. Klik tombol **"Parse Website"**
3. Aplikasi akan mencoba mengekstrak URL stream secara otomatis

#### B. Manual input
1. Masukkan nama camera
2. Masukkan URL stream (format yang didukung):
   - RTSP: `rtsp://username:password@ip:port/stream`
   - HTTP/HTTPS: `http://ip:port/stream.mjpg`
   - HLS: `http://ip:port/stream.m3u8`
   - Webcam lokal: `0` (untuk webcam default)
3. Klik **"Tambah Camera"**

### 4. Lihat hasil deteksi

Stream akan muncul dengan bounding boxes dan labels untuk objek yang terdeteksi.

## 🔧 Konfigurasi

### Mengganti Model YOLO

Edit `app.py` pada baris 14:

```python
# Pilihan model:
model = YOLO('yolov8n.pt')  # Nano - paling cepat, akurasi standar
# model = YOLO('yolov8s.pt')  # Small - seimbang
# model = YOLO('yolov8m.pt')  # Medium - lebih akurat, lebih lambat
# model = YOLO('yolov8l.pt')  # Large - sangat akurat, butuh GPU
# model = YOLO('yolov8x.pt')  # Extra Large - akurasi maksimal
```

### Mengatur Port

Edit `app.py` pada baris terakhir:

```python
app.run(debug=True, host='0.0.0.0', port=5000, threaded=True)
```

### Mengatur FPS

Edit `app.py` pada baris 61 dan 111:

```python
time.sleep(0.03)  # ~30 FPS (ubah nilai untuk menyesuaikan)
# time.sleep(0.06)  # ~16 FPS
# time.sleep(0.1)   # ~10 FPS
```

## 📖 Contoh URL Stream CCTV

### Webcam Lokal
```
0
```

### RTSP Stream
```
rtsp://admin:password@192.168.1.100:554/stream1
```

### HTTP/MJPEG Stream
```
http://192.168.1.100:8080/video
```

### HLS Stream
```
http://example.com/live/stream.m3u8
```

## 🔍 Parsing Website CCTV Banjarkab

Website https://cctv.banjarkab.go.id/ menggunakan dynamic loading untuk stream. Untuk mendapatkan URL stream:

1. **Gunakan browser Developer Tools:**
   - Buka website CCTV
   - Tekan F12 untuk membuka DevTools
   - Pilih tab "Network"
   - Filter berdasarkan "Media" atau "XHR"
   - Cari request yang berisi URL stream (biasanya .m3u8 atau .mp4)

2. **Manual extraction:**
   - Inspect elemen video player
   - Cari atribut `src` atau `data-stream`
   - Copy URL tersebut dan paste ke form "Tambah Camera Manual"

## 🎯 Objek yang Dapat Dideteksi

YOLOv8 dapat mendeteksi 80 kelas objek COCO dataset:
- Orang (person)
- Kendaraan (car, motorcycle, bus, truck, bicycle)
- Hewan (dog, cat, bird, dll)
- Dan banyak lagi...

## ⚙️ Troubleshooting

### Stream tidak muncul / Error loading
- Pastikan URL stream benar dan dapat diakses
- Cek firewall atau network restrictions
- Beberapa CCTV memerlukan username/password dalam URL
- Coba ganti format URL atau protokol (RTSP ke HTTP atau sebaliknya)

### Deteksi lambat / lag
- Gunakan model YOLOv8n (nano) untuk performa lebih cepat
- Kurangi jumlah camera yang aktif
- Turunkan FPS di konfigurasi
- Gunakan GPU jika tersedia

### Error saat install
```bash
# Jika error dengan opencv:
pip install opencv-python-headless

# Jika error dengan ultralytics:
pip install --upgrade pip
pip install ultralytics
```

## 📊 System Requirements

### Minimum:
- CPU: Intel Core i3 / AMD Ryzen 3
- RAM: 4GB
- Storage: 2GB free space
- Internet: Untuk download model

### Recommended:
- CPU: Intel Core i5 / AMD Ryzen 5
- RAM: 8GB+
- GPU: NVIDIA GTX 1050 atau lebih tinggi
- Storage: 5GB free space

## 🤝 Kontribusi

Silakan fork repository ini dan ajukan pull request untuk improvement.

## 📝 Lisensi

Project ini untuk keperluan edukasi dan penelitian.

## 🔗 Resources

- [YOLOv8 Documentation](https://docs.ultralytics.com/)
- [OpenCV Documentation](https://docs.opencv.org/)
- [Flask Documentation](https://flask.palletsprojects.com/)

## 📧 Support

Jika ada pertanyaan atau masalah, silakan buat issue di repository ini.

---

**Selamat mencoba! 🚀**
