# 🚀 START HERE - CCTV YOLO Detection System

Panduan cepat untuk memulai menggunakan aplikasi dengan CCTV Banjarkab.

---

## ⚡ Quick Start (3 Langkah)

### **Langkah 1: Install & Setup**

```bash
# Install dependencies
pip install -r requirements.txt

# Atau gunakan setup wizard
python setup.py
```

---

### **Langkah 2: Parse CCTV Banjarkab**

```bash
# Parse website untuk ekstrak stream URLs
python parse_banjarkab_cctv.py
```

**Jika tidak menemukan URLs:** Gunakan metode manual → Lihat [MANUAL_CCTV_EXTRACTION.md](MANUAL_CCTV_EXTRACTION.md)

---

### **Langkah 3: Jalankan Aplikasi**

```bash
# Start aplikasi
python app.py

# Di terminal lain, import cameras (optional)
python auto_import_banjarkab.py
```

**Buka browser:** http://localhost:5000

---

## 📚 Dokumentasi Lengkap

| File | Deskripsi |
|------|-----------|
| **BANJARKAB_GUIDE.md** | 🎯 Panduan khusus CCTV Banjarkab |
| **MANUAL_CCTV_EXTRACTION.md** | 🔍 Cara manual ekstrak URL (DevTools) |
| **QUICKSTART.md** | ⚡ Quick start umum |
| **INSTALL.md** | 📦 Instalasi detail |
| **USAGE.md** | 📖 Cara penggunaan lengkap |
| **README.md** | 📄 Overview project |

---

## 🛠️ Tools & Scripts

### **Core Application:**
- `app.py` - Main Flask application
- `config.py` - Configuration settings
- `templates/index.html` - Web interface

### **CCTV Banjarkab Tools:**
- `parse_banjarkab_cctv.py` - Parse website otomatis
- `auto_import_banjarkab.py` - Import cameras ke app
- `extract_cctv_urls.py` - Generic URL extractor

### **Utilities:**
- `setup.py` - Setup wizard
- `test_camera.py` - Test camera streams
- `run.bat` / `run.sh` - Launchers

---

## 🎯 Workflow

```
1. Setup
   └─> pip install -r requirements.txt

2. Parse CCTV Banjarkab
   ├─> python parse_banjarkab_cctv.py
   │   └─> Hasil: banjarkab_cameras.json
   │
   └─> Atau manual via DevTools
       └─> Lihat: MANUAL_CCTV_EXTRACTION.md

3. Test URLs (optional)
   └─> python test_camera.py "URL_STREAM"

4. Start App
   └─> python app.py

5. Import Cameras
   ├─> Auto: python auto_import_banjarkab.py
   └─> Manual: Via web interface

6. Enjoy!
   └─> http://localhost:5000
```

---

## 🔍 Ekstrak URL CCTV Banjarkab

### **Metode 1: Parsing Otomatis** ⭐

```bash
python parse_banjarkab_cctv.py
```

Script akan:
- Analyze JavaScript files
- Cari API endpoints
- Extract stream URLs
- Save ke `banjarkab_cameras.json`

---

### **Metode 2: Manual via Browser DevTools** ⭐⭐⭐

**Paling efektif jika otomatis gagal!**

1. Buka: https://cctv.banjarkab.go.id/
2. Tekan **F12**
3. Tab **Network** → Filter **Media**
4. Refresh halaman (F5)
5. Cari request `.m3u8` atau `.mp4`
6. Copy URL
7. Paste ke aplikasi

📖 **Tutorial lengkap:** [MANUAL_CCTV_EXTRACTION.md](MANUAL_CCTV_EXTRACTION.md)

---

## 📋 Checklist

### Setup:
- [ ] Python terinstall
- [ ] Dependencies installed (`pip install -r requirements.txt`)

### Parse CCTV:
- [ ] Run parser (`python parse_banjarkab_cctv.py`)
- [ ] Atau ekstrak manual via DevTools
- [ ] Punya minimal 1 stream URL

### Test:
- [ ] Test URL (`python test_camera.py "URL"`)
- [ ] URL bisa dibuka

### Run App:
- [ ] Start app (`python app.py`)
- [ ] Buka http://localhost:5000
- [ ] Camera berhasil ditambahkan
- [ ] Deteksi YOLO berjalan

---

## 🚨 Troubleshooting

### ❌ Parser tidak menemukan URLs

**Solusi:**
- Website menggunakan dynamic loading
- **Gunakan metode manual** → [MANUAL_CCTV_EXTRACTION.md](MANUAL_CCTV_EXTRACTION.md)

---

### ❌ Stream tidak bisa dibuka

**Test:**
```bash
python test_camera.py "URL_STREAM"
```

**Kemungkinan:**
- URL salah / typo
- Perlu authentication
- Network/firewall blocking

---

### ❌ Aplikasi error

**Check:**
```bash
# Cek dependencies
python -c "import flask, cv2, ultralytics; print('OK')"

# Jalankan setup
python setup.py
```

---

## 💡 Tips

### ✅ Gunakan Webcam untuk Testing
Jika CCTV Banjarkab belum bisa, test dulu dengan webcam:

```
Nama: My Webcam
URL: 0
```

### ✅ Save URLs ke Config
Edit `config.py`:

```python
PRESET_CAMERAS = [
    {
        'name': 'Camera Banjarkab 1',
        'url': 'https://stream.banjarkab.go.id/cam1.m3u8'
    },
]
```

### ✅ Batch Import
Edit `banjarkab_cameras.json` dan import sekaligus:

```bash
python auto_import_banjarkab.py
```

---

## 🎓 Belajar Lebih Lanjut

### Untuk Pemula:
1. [QUICKSTART.md](QUICKSTART.md) - Mulai cepat
2. [INSTALL.md](INSTALL.md) - Instalasi detail
3. [BANJARKAB_GUIDE.md](BANJARKAB_GUIDE.md) - Khusus Banjarkab

### Untuk Advanced:
1. [USAGE.md](USAGE.md) - Customization
2. [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Technical details
3. `config.py` - All settings

---

## 📞 Need Help?

### Dokumentasi:
- **Banjarkab khusus:** [BANJARKAB_GUIDE.md](BANJARKAB_GUIDE.md)
- **Manual extraction:** [MANUAL_CCTV_EXTRACTION.md](MANUAL_CCTV_EXTRACTION.md)
- **Usage:** [USAGE.md](USAGE.md)

### Common Issues:
- Parser gagal → Use manual method (DevTools)
- Stream error → Run `test_camera.py`
- App error → Run `setup.py`

---

## ✅ Kesimpulan

**Project ini sudah LENGKAP dengan:**

✅ Core application (Flask + YOLO)
✅ Parser khusus Banjarkab
✅ Auto-import tools
✅ Manual extraction guide
✅ Complete documentation
✅ Docker support
✅ Test utilities

**Yang perlu Anda lakukan:**

1. Install Python & dependencies
2. Parse CCTV (otomatis atau manual)
3. Run aplikasi
4. Enjoy YOLO detection! 🎉

---

**Mulai sekarang!** 🚀

```bash
# Install
pip install -r requirements.txt

# Parse
python parse_banjarkab_cctv.py

# Run
python app.py

# Open
http://localhost:5000
```

**Good luck!** 🎉
