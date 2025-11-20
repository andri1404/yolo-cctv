# 🎥 Panduan Khusus CCTV Banjarkab

Panduan lengkap untuk menggunakan CCTV dari https://cctv.banjarkab.go.id/ dengan aplikasi YOLO Detection.

---

## 🚀 Quick Start

### **Metode Otomatis (Recommended)**

```bash
# 1. Parse website untuk ekstrak URLs
python parse_banjarkab_cctv.py

# 2. Import otomatis ke aplikasi (jika app sudah running)
python auto_import_banjarkab.py
```

### **Metode Manual**

Jika parsing otomatis tidak menemukan URLs, ikuti panduan lengkap di: [MANUAL_CCTV_EXTRACTION.md](MANUAL_CCTV_EXTRACTION.md)

---

## 📋 Step-by-Step

### Step 1: Parse Website

```bash
python parse_banjarkab_cctv.py
```

Script ini akan:
- ✅ Analyze JavaScript files
- ✅ Cari API endpoints
- ✅ Extract stream URLs
- ✅ Save ke `banjarkab_cameras.json`

**Output:**
```
🎥 PARSER CCTV BANJARKAB
======================================================================
Target: https://cctv.banjarkab.go.id/

📡 Fetching main page...
🔍 Analyzing JavaScript files...
  ✓ Found API endpoint: /api/cameras

📊 HASIL: 5 camera ditemukan
======================================================================

📋 Daftar Camera:

1. Camera Bundaran
   URL: https://stream.example.com/cam1.m3u8
   Source: api

2. Camera Pasar
   URL: https://stream.example.com/cam2.m3u8
   Source: api

...

💾 Data disimpan ke: banjarkab_cameras.json
```

---

### Step 2A: Import Otomatis (Jika App Running)

```bash
# Pastikan app sudah running
python app.py

# Di terminal lain, import cameras
python auto_import_banjarkab.py
```

**Output:**
```
📥 AUTO-IMPORT CAMERAS TO APP
======================================================================

📋 Loaded 5 cameras from banjarkab_cameras.json
✅ Aplikasi running di http://localhost:5000

[1/5] Adding: Camera Bundaran
  URL: https://stream.example.com/cam1.m3u8
  ✅ Success!

[2/5] Adding: Camera Pasar
  URL: https://stream.example.com/cam2.m3u8
  ✅ Success!

...

📊 IMPORT SUMMARY
======================================================================
✅ Success: 5
❌ Failed: 0
📋 Total: 5

🎉 5 cameras berhasil ditambahkan!
🌐 Buka browser: http://localhost:5000
```

---

### Step 2B: Import Manual via Web Interface

Jika auto-import tidak bisa:

1. **Buka file JSON:**
   ```bash
   notepad banjarkab_cameras.json
   # atau
   cat banjarkab_cameras.json
   ```

2. **Copy URL dari JSON**

3. **Buka aplikasi:**
   ```
   http://localhost:5000
   ```

4. **Tambah camera manual:**
   - Nama: Copy dari JSON
   - URL: Copy dari JSON
   - Klik **Tambah Camera**

---

## 🔍 Jika Parsing Tidak Menemukan URLs

Website Banjarkab kemungkinan menggunakan **dynamic loading** dengan JavaScript. Gunakan metode manual:

### **Browser DevTools (Paling Efektif)**

1. **Buka website:**
   ```
   https://cctv.banjarkab.go.id/
   ```

2. **Buka DevTools:**
   - Tekan **F12**
   - Tab **Network**
   - Filter: **Media**

3. **Activate stream:**
   - Refresh halaman (F5)
   - Atau klik play pada camera

4. **Cari request:**
   - Lihat request dengan extension:
     - `.m3u8` (HLS)
     - `.mp4` (MP4)
     - `.mjpg` (MJPEG)

5. **Copy URL:**
   - Klik kanan request
   - Copy → Copy URL

6. **Paste ke aplikasi**

📖 **Panduan lengkap:** [MANUAL_CCTV_EXTRACTION.md](MANUAL_CCTV_EXTRACTION.md)

---

## 🎯 Format URL yang Umum

Berdasarkan common practice untuk website CCTV pemerintah:

### HLS (Paling Umum):
```
https://cctv.banjarkab.go.id/stream/camera1/index.m3u8
https://stream.banjarkab.go.id/hls/cam1.m3u8
```

### RTSP:
```
rtsp://cctv.banjarkab.go.id:554/stream1
rtsp://10.x.x.x:554/live
```

### HTTP Stream:
```
http://cctv.banjarkab.go.id/video/camera1
http://192.168.x.x:8080/stream.mjpg
```

---

## 🛠️ Tools & Scripts

### 1. **parse_banjarkab_cctv.py**
Parser otomatis untuk ekstrak URLs

**Usage:**
```bash
python parse_banjarkab_cctv.py
```

**Output:** `banjarkab_cameras.json`

---

### 2. **auto_import_banjarkab.py**
Import otomatis ke aplikasi

**Usage:**
```bash
# Default
python auto_import_banjarkab.py

# Custom file
python auto_import_banjarkab.py my_cameras.json

# Custom app URL
python auto_import_banjarkab.py banjarkab_cameras.json http://localhost:8080
```

---

### 3. **test_camera.py**
Test stream sebelum import

**Usage:**
```bash
# Test URL yang didapat
python test_camera.py "https://stream.example.com/cam1.m3u8"
```

---

## 📊 Workflow Lengkap

```
┌─────────────────────────────────────┐
│ 1. Parse Website                    │
│    python parse_banjarkab_cctv.py   │
└─────────────┬───────────────────────┘
              │
              ▼
┌─────────────────────────────────────┐
│ URLs ditemukan?                     │
└─────────┬───────────────┬───────────┘
          │ Yes           │ No
          ▼               ▼
┌──────────────────┐  ┌──────────────────────┐
│ banjarkab_       │  │ Manual Extraction    │
│ cameras.json     │  │ (DevTools)           │
└─────────┬────────┘  └──────────┬───────────┘
          │                      │
          └──────────┬───────────┘
                     ▼
          ┌──────────────────────┐
          │ Test URLs            │
          │ (test_camera.py)     │
          └──────────┬───────────┘
                     ▼
          ┌──────────────────────┐
          │ Start App            │
          │ (python app.py)      │
          └──────────┬───────────┘
                     ▼
          ┌──────────────────────┐
          │ Import Cameras       │
          │ (auto or manual)     │
          └──────────┬───────────┘
                     ▼
          ┌──────────────────────┐
          │ ✅ YOLO Detection!   │
          │ http://localhost:5000│
          └──────────────────────┘
```

---

## 🚨 Troubleshooting

### ❌ Parser tidak menemukan URLs

**Kemungkinan:**
- Website menggunakan dynamic loading
- Perlu authentication
- URLs di-obfuscate

**Solusi:**
- Gunakan metode manual (DevTools)
- Lihat [MANUAL_CCTV_EXTRACTION.md](MANUAL_CCTV_EXTRACTION.md)

---

### ❌ Stream tidak bisa dibuka

**Test dulu:**
```bash
python test_camera.py "URL_STREAM"
```

**Kemungkinan:**
- URL salah
- Perlu authentication
- Firewall blocking

**Solusi:**
- Cek format URL
- Test dari browser dulu
- Cek network access

---

### ❌ Auto-import gagal

**Check:**
```bash
# Pastikan app running
curl http://localhost:5000/list_cameras

# Atau
python -c "import requests; print(requests.get('http://localhost:5000/list_cameras').json())"
```

**Solusi:**
- Pastikan `python app.py` sudah running
- Cek port tidak conflict (5000)
- Import manual via web interface

---

## 💡 Tips

### ✅ Batch Import
Jika punya banyak URLs, edit `banjarkab_cameras.json`:

```json
[
  {
    "name": "Camera Bundaran",
    "url": "https://stream.example.com/cam1.m3u8",
    "source": "manual"
  },
  {
    "name": "Camera Pasar",
    "url": "https://stream.example.com/cam2.m3u8",
    "source": "manual"
  }
]
```

Lalu import:
```bash
python auto_import_banjarkab.py
```

---

### ✅ Preset Cameras
Tambahkan ke `config.py` untuk auto-load saat startup:

```python
PRESET_CAMERAS = [
    {
        'name': 'Camera Bundaran Banjar',
        'url': 'https://stream.banjarkab.go.id/cam1.m3u8'
    },
    {
        'name': 'Camera Pasar Banjar',
        'url': 'https://stream.banjarkab.go.id/cam2.m3u8'
    },
]
```

---

### ✅ Test Multiple URLs
Buat script untuk test bulk:

```bash
# test_all.sh
for url in $(cat urls.txt); do
    echo "Testing: $url"
    python test_camera.py "$url"
done
```

---

## 📞 Support

Jika masih ada masalah:

1. **Cek dokumentasi:**
   - [MANUAL_CCTV_EXTRACTION.md](MANUAL_CCTV_EXTRACTION.md)
   - [USAGE.md](USAGE.md)
   - [INSTALL.md](INSTALL.md)

2. **Contact admin CCTV:**
   - Hubungi Dinas terkait Kabupaten Banjar
   - Minta dokumentasi atau akses

3. **Use alternatives:**
   - Test dengan webcam lokal dulu
   - Gunakan public CCTV untuk testing

---

## ✅ Checklist

- [ ] Install dependencies (`pip install -r requirements.txt`)
- [ ] Run parser (`python parse_banjarkab_cctv.py`)
- [ ] Check hasil (`cat banjarkab_cameras.json`)
- [ ] Test URLs (`python test_camera.py "URL"`)
- [ ] Start app (`python app.py`)
- [ ] Import cameras (`python auto_import_banjarkab.py`)
- [ ] Open browser (http://localhost:5000)
- [ ] Verify detection works

---

**Selamat mencoba! 🚀**

Jika berhasil mendapatkan URLs, silakan share untuk komunitas! 🎉
