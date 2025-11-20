# 🔍 Manual CCTV URL Extraction Guide

Panduan lengkap untuk mengekstrak URL stream CCTV dari https://cctv.banjarkab.go.id/

---

## 📋 Metode 1: Browser DevTools (Paling Mudah & Efektif)

### Step-by-Step:

#### 1. **Buka Website CCTV**
   - Buka browser (Chrome/Firefox/Edge)
   - Kunjungi: https://cctv.banjarkab.go.id/

#### 2. **Buka Developer Tools**
   - Tekan **F12** pada keyboard
   - Atau klik kanan → **Inspect** → Tab **Network**

#### 3. **Filter Network Requests**
   - Di tab **Network**, klik dropdown filter
   - Pilih **Media** atau ketik di search box: `m3u8`, `mp4`, `stream`

#### 4. **Activate Camera Stream**
   - Refresh halaman (tekan **F5** atau **Ctrl+R**)
   - Atau klik pada camera di website untuk play
   - Tunggu sampai video loading

#### 5. **Lihat Network Requests**
   Cari request dengan pattern:
   ```
   ✅ *.m3u8       (HLS stream)
   ✅ *.mp4        (MP4 stream)
   ✅ *.mjpg       (MJPEG stream)
   ✅ stream*      (Generic stream)
   ✅ rtsp://*     (RTSP protocol)
   ```

#### 6. **Copy URL**
   - Klik kanan pada request
   - Pilih **Copy** → **Copy URL** atau **Copy link address**

#### 7. **Paste ke Aplikasi**
   - Buka aplikasi YOLO (http://localhost:5000)
   - Paste URL di form "Tambah Camera Manual"
   - Klik **Tambah Camera**

---

## 📋 Metode 2: View Page Source

### Step-by-Step:

#### 1. **View Source**
   - Di website CCTV, tekan **Ctrl+U**
   - Atau klik kanan → **View Page Source**

#### 2. **Search for Patterns**
   - Tekan **Ctrl+F** untuk search
   - Cari keyword:
     ```
     m3u8
     rtsp://
     stream
     video
     camera
     src=
     ```

#### 3. **Copy URLs**
   - Jika ditemukan, copy URL lengkapnya
   - Contoh:
     ```
     https://stream.example.com/live/camera1.m3u8
     rtsp://192.168.1.100:554/stream1
     ```

---

## 📋 Metode 3: Inspect Element

### Step-by-Step:

#### 1. **Inspect Video Player**
   - Klik kanan pada video player
   - Pilih **Inspect Element**

#### 2. **Find Video Tag**
   - Cari tag HTML:
     ```html
     <video>
       <source src="URL_STREAM_DISINI">
     </video>
     ```
   - Atau:
     ```html
     <iframe src="URL_STREAM_DISINI">
     ```

#### 3. **Copy src Attribute**
   - Copy nilai dari `src="..."`

---

## 📋 Metode 4: Menggunakan Script Python

### Jika Python sudah terinstall:

```bash
# Jalankan parser khusus
python parse_banjarkab_cctv.py
```

Script akan:
- ✅ Mencari API endpoints
- ✅ Analyze JavaScript files
- ✅ Extract stream URLs
- ✅ Save ke `banjarkab_cameras.json`

---

## 🎯 Format URL Stream yang Umum

### HLS (HTTP Live Streaming):
```
http://example.com/live/camera1/index.m3u8
https://stream.example.com/hls/camera1.m3u8
```

### RTSP (Real Time Streaming Protocol):
```
rtsp://username:password@192.168.1.100:554/stream1
rtsp://admin:admin123@cctv.server.com:554/live
```

### MJPEG (Motion JPEG):
```
http://192.168.1.100:8080/video
http://camera.example.com/mjpeg/stream.mjpg
```

### HTTP/HTTPS Video:
```
http://example.com/camera1/stream
https://server.com/live/video.mp4
```

---

## 🔍 Contoh Real untuk Banjarkab CCTV

### Kemungkinan Pattern URL:

Berdasarkan common practice pemerintah daerah, URL kemungkinan seperti:

```
# Kemungkinan 1: HLS
https://cctv.banjarkab.go.id/stream/camera1/index.m3u8
https://cctv.banjarkab.go.id/hls/cam1.m3u8

# Kemungkinan 2: API Endpoint
https://cctv.banjarkab.go.id/api/cameras
https://cctv.banjarkab.go.id/api/streams

# Kemungkinan 3: Subdomain
https://stream.banjarkab.go.id/camera1.m3u8
http://video.banjarkab.go.id/live/cam1

# Kemungkinan 4: IP Local (jika di kantor)
rtsp://10.x.x.x:554/stream
http://192.168.x.x:8080/video
```

---

## 🎬 Screenshot Tutorial DevTools

### Langkah Visual:

```
1. Buka Website
   ┌─────────────────────────────────────┐
   │ https://cctv.banjarkab.go.id/       │
   └─────────────────────────────────────┘

2. Tekan F12
   ┌─────────────────────────────────────┐
   │ Website                             │
   ├─────────────────────────────────────┤
   │ DevTools (kanan/bawah)              │
   │ ┌─────────────────────────────────┐ │
   │ │ Elements | Console | Network   │ │
   │ └─────────────────────────────────┘ │
   └─────────────────────────────────────┘

3. Tab Network → Filter: Media
   ┌─────────────────────────────────────┐
   │ Network                             │
   │ [All] [XHR] [JS] [CSS] [*Media*]   │
   │                                     │
   │ Name          Type    Size          │
   │ camera1.m3u8  media   125KB  ← INI! │
   │ stream.mp4    media   2.5MB         │
   └─────────────────────────────────────┘

4. Klik Kanan → Copy → Copy URL

5. Paste ke Aplikasi!
```

---

## 🚨 Troubleshooting

### ❌ Problem: Tidak ada request di Network tab

**Solusi:**
1. Pastikan filter **Media** aktif
2. Refresh halaman (F5)
3. Klik play pada camera
4. Tunggu beberapa detik

### ❌ Problem: URL tidak bisa dibuka

**Solusi:**
1. URL mungkin require authentication
2. Coba akses dari IP yang sama dengan server
3. Cek apakah ada parameter atau token di URL

### ❌ Problem: Stream error di aplikasi

**Solusi:**
1. Test dulu dengan:
   ```bash
   python test_camera.py "URL_STREAM"
   ```
2. Pastikan format URL benar
3. Coba ganti protocol (http ke https atau sebaliknya)

---

## 💡 Tips & Tricks

### ✅ Clear Browser Cache
Sebelum inspect, clear cache dulu:
- **Ctrl+Shift+Delete** → Clear cache
- Atau di DevTools: klik kanan refresh → **Empty Cache and Hard Reload**

### ✅ Use Incognito Mode
- **Ctrl+Shift+N** (Chrome)
- **Ctrl+Shift+P** (Firefox)
- Untuk menghindari cache dan cookies

### ✅ Check Console Tab
- Tab **Console** di DevTools
- Lihat error messages
- Mungkin ada info tentang stream URLs

### ✅ Check Application/Storage Tab
- Tab **Application** (Chrome) atau **Storage** (Firefox)
- Lihat **Local Storage** atau **Session Storage**
- Kadang URL disimpan disini

---

## 📞 Jika Masih Stuck

### Option 1: Contact Admin CCTV
- Hubungi Dinas terkait Kabupaten Banjar
- Minta akses atau dokumentasi API

### Option 2: Use Alternative
- Gunakan webcam lokal (URL: `0`)
- Test dengan camera lain dulu
- Atau gunakan public CCTV streams

### Option 3: Advanced (Selenium)

Jika perlu render JavaScript:

```bash
# Install selenium
pip install selenium webdriver-manager

# Script akan di-provide jika dibutuhkan
```

---

## 📝 Template untuk Mencatat

Saat menemukan stream URL, catat dengan format:

```
Camera Name: _________________________
URL: _________________________________
Protocol: ____________________________
Working: Yes / No
Notes: _______________________________
```

---

## ✅ Checklist

- [ ] Buka website CCTV
- [ ] Tekan F12 (DevTools)
- [ ] Tab Network
- [ ] Filter Media
- [ ] Refresh halaman
- [ ] Klik play pada camera
- [ ] Lihat request .m3u8 atau .mp4
- [ ] Copy URL
- [ ] Paste ke aplikasi
- [ ] Test stream

---

**Good luck! Jika berhasil menemukan URL, share ke team! 🚀**
