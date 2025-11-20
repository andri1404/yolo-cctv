================================================================================
  CARA AKSES APLIKASI CCTV YOLO DETECTION DARI DEVICE LAIN
================================================================================

APLIKASI SUDAH RUNNING DI:
- Server: http://0.0.0.0:5000
- Localhost: http://127.0.0.1:5000
- IP Lokal: http://172.31.17.89:5000

================================================================================
  CARA 1: AKSES DARI JARINGAN YANG SAMA (PALING MUDAH)
================================================================================

Untuk device yang TERHUBUNG KE WiFi/JARINGAN YANG SAMA dengan komputer ini:

  1. Pastikan aplikasi Flask sudah running:
     py app.py

  2. Dari HP/laptop/tablet lain di WiFi yang sama, buka browser

  3. Ketik URL:
     http://172.31.17.89:5000

  4. SELESAI! Aplikasi bisa diakses.

KELEBIHAN:
  - Gratis
  - Cepat (tidak ada delay)
  - Unlimited bandwidth
  - Tidak perlu internet
  - PALING MUDAH!

================================================================================
  CARA 2: AKSES DARI INTERNET (NGROK - BUTUH SIGNUP)
================================================================================

Untuk akses dari MANA SAJA via internet (HP pakai data, dari kantor, dll):

STEP 1: SIGNUP NGROK (GRATIS)
  1. Buka: https://dashboard.ngrok.com/signup
  2. Sign up gratis (pakai Google/GitHub)
  3. Setelah login, copy authtoken Anda

STEP 2: INSTALL AUTHTOKEN
  Jalankan di terminal:

  py -m pyngrok config -i ngrok set-config add-authtoken YOUR_AUTHTOKEN_HERE

  (Ganti YOUR_AUTHTOKEN_HERE dengan token Anda)

STEP 3: START NGROK TUNNEL
  1. Pastikan aplikasi Flask sudah running:
     py app.py

  2. Di terminal BARU, jalankan:
     py start_ngrok.py

     ATAU double-click:
     START_NGROK.bat

  3. Copy URL yang muncul (contoh: https://xxxx.ngrok-free.app)

  4. Share URL tersebut ke siapa saja

  5. Akses dari MANA SAJA!

KELEBIHAN:
  - Bisa diakses dari INTERNET
  - Gratis
  - HTTPS secure

KEKURANGAN:
  - Perlu signup (gratis)
  - URL berubah setiap restart (versi gratis)
  - Ada batasan bandwidth (40 requests/minute versi gratis)

================================================================================
  REKOMENDASI
================================================================================

GUNAKAN CARA 1 (IP LOKAL) JIKA:
  - Demo ke teman/client di kantor/tempat yang sama
  - Test dari HP Anda sendiri (connect ke WiFi yang sama)
  - Presentasi di ruangan yang sama

GUNAKAN CARA 2 (NGROK) JIKA:
  - Demo ke client yang berbeda lokasi
  - Share ke banyak orang
  - Akses dari HP pakai data seluler
  - Client di luar negeri

================================================================================
  QUICK TEST - AKSES DARI HP
================================================================================

CARA TERCEPAT:

  1. Sambungkan HP Anda ke WiFi yang SAMA dengan komputer ini

  2. Pastikan aplikasi running:
     py app.py

  3. Buka browser di HP, ketik:
     http://172.31.17.89:5000

  4. DONE! Lihat CCTV detection di HP Anda!

================================================================================
  TROUBLESHOOTING
================================================================================

TIDAK BISA AKSES VIA IP LOKAL?
  1. Pastikan device di WiFi yang sama
  2. Cek firewall Windows (allow port 5000)
  3. Ping dari device lain: ping 172.31.17.89
  4. Pastikan aplikasi Flask running

NGROK ERROR?
  1. Pastikan sudah signup dan install authtoken
  2. Pastikan Flask app running di port 5000
  3. Check error message di console

LAMBAT?
  - Normal jika pakai Ngrok (ada tunnel overhead)
  - Gunakan IP lokal untuk speed maksimal

================================================================================
  FILE REFERENSI
================================================================================

- CARA_AKSES_DARI_LUAR.md  : Dokumentasi lengkap
- start_ngrok.py           : Script untuk start Ngrok
- START_NGROK.bat          : Batch file (double-click)
- app.py                   : Aplikasi utama

================================================================================
  SUMMARY
================================================================================

| Method      | URL                          | Akses Dari      | Kecepatan | Setup      |
|-------------|------------------------------|-----------------|-----------|------------|
| Localhost   | http://127.0.0.1:5000        | Komputer ini    | ***       | None       |
| LAN IP      | http://172.31.17.89:5000     | WiFi sama       | ***       | None       |
| Ngrok       | https://xxxx.ngrok-free.app  | Internet        | **        | Signup     |

REKOMENDASI: Gunakan LAN IP untuk akses lokal (paling mudah dan cepat!)

================================================================================
  SUPPORT
================================================================================

Untuk bantuan lebih lanjut, lihat:
- CARA_AKSES_DARI_LUAR.md
- Ngrok docs: https://ngrok.com/docs

================================================================================
