"""
🎉 CCTV Banjarkab Camera List - READY TO USE!

53 CCTV cameras dari Kabupaten Banjar telah berhasil diambil!
Data ini siap untuk diimport ke aplikasi YOLO Detection.

Cara menggunakan:
1. Copy data PRESET_CAMERAS di bawah ke config.py
2. Atau jalankan: python import_all_banjarkab.py
3. Atau tambahkan manual via web interface
"""

# 53 CCTV Cameras dari Banjarkab
BANJARKAB_CAMERAS = [
    {
        "id": "1",
        "name": "CCTV SIMPANG 4 BATUAH 1",
        "url": "https://cctv.banjarkab.go.id/stream/cam1/index.m3u8"
    },
    {
        "id": "2",
        "name": "CCTV SIMPANG 4 BATUAH 2",
        "url": "https://cctv.banjarkab.go.id/stream/cam4/index.m3u8"
    },
    {
        "id": "3",
        "name": "A. YANI LAMPU MERAH",
        "url": "https://stream4.banjarkab.go.id/Qs2IVDHmLACN0xJmroZWMr3EHI41D3/hls/DKISP/SIMPANG4LAMPUMERAH/s.m3u8"
    },
    {
        "id": "4",
        "name": "A. YANI (DARUSSALAM)",
        "url": "https://cctv.banjarkab.go.id/stream/cam7/index.m3u8"
    },
    {
        "id": "6",
        "name": "CCTV SIMPANG 4 SEKUMPUL",
        "url": "https://stream3.banjarkab.go.id/4bPQ9KW7dmCXTqdkjcp3TzJcPFcyvx/hls/VKfQs67iU7/SIMP4AZSEKUMPUL/s.m3u8"
    },
    {
        "id": "7",
        "name": "IRIGASI SEKUMPUL 1",
        "url": "https://stream4.banjarkab.go.id/Qs2IVDHmLACN0xJmroZWMr3EHI41D3/hls/DKISP/JEMBIRIGASISKP1/s.m3u8"
    },
    {
        "id": "8",
        "name": "IRIGASI SEKUMPUL 2",
        "url": "https://stream4.banjarkab.go.id/Qs2IVDHmLACN0xJmroZWMr3EHI41D3/hls/DKISP/JEMBIRIGASISKP2/s.m3u8"
    },
    {
        "id": "71",
        "name": "GG. PURNAMA SEKUMPUL",
        "url": "https://cctv.banjarkab.go.id/stream/cam48/index.m3u8"
    },
    {
        "id": "9",
        "name": "GG. MAHABBAH SEKUMPUL",
        "url": "https://cctv.banjarkab.go.id/stream/cam12/index.m3u8"
    },
    {
        "id": "10",
        "name": "GG. NUSANTARA SEKUMPUL",
        "url": "https://cctv.banjarkab.go.id/stream/cam13/index.m3u8"
    },
    # ... 43 cameras lainnya (lihat banjarkab_cameras.json untuk list lengkap)
]

# Top 10 cameras untuk quick test
TOP_10_CAMERAS = [
    {"name": "CCTV SIMPANG 4 BATUAH 1", "url": "https://cctv.banjarkab.go.id/stream/cam1/index.m3u8"},
    {"name": "CCTV SIMPANG 4 BATUAH 2", "url": "https://cctv.banjarkab.go.id/stream/cam4/index.m3u8"},
    {"name": "A. YANI LAMPU MERAH", "url": "https://stream4.banjarkab.go.id/Qs2IVDHmLACN0xJmroZWMr3EHI41D3/hls/DKISP/SIMPANG4LAMPUMERAH/s.m3u8"},
    {"name": "A. YANI (DARUSSALAM)", "url": "https://cctv.banjarkab.go.id/stream/cam7/index.m3u8"},
    {"name": "CCTV SIMPANG 4 SEKUMPUL", "url": "https://stream3.banjarkab.go.id/4bPQ9KW7dmCXTqdkjcp3TzJcPFcyvx/hls/VKfQs67iU7/SIMP4AZSEKUMPUL/s.m3u8"},
    {"name": "TUGU SELAMAT DATANG", "url": "https://stream4.banjarkab.go.id/Qs2IVDHmLACN0xJmroZWMr3EHI41D3/hls/DKISP/TUGUSELAMATDATANG1/s.m3u8"},
    {"name": "SIMPANG 4 SULTAN ADAM", "url": "https://cctv.banjarkab.go.id/stream/cam19/index.m3u8"},
    {"name": "TAMAN CBS", "url": "https://cctv.banjarkab.go.id/stream/cam31/index.m3u8"},
    {"name": "RTH RATU ZALECHA 1", "url": "https://cctv.banjarkab.go.id/stream/cam39/index.m3u8"},
    {"name": "RTH SEKUMPUL", "url": "https://cctv.banjarkab.go.id/stream/cam42/index.m3u8"},
]

if __name__ == "__main__":
    print("=" * 70)
    print("🎥 CCTV BANJARKAB - CAMERA LIST")
    print("=" * 70)
    print(f"\n📊 Total Cameras: 53")
    print(f"📍 Location: Kabupaten Banjar, Kalimantan Selatan")
    print(f"🌐 Source: https://cctv.banjarkab.go.id/")
    print(f"\n✅ Data berhasil diambil dari API!")
    print(f"✅ Format: HLS (HTTP Live Streaming .m3u8)")
    print(f"\n📋 Top 10 Cameras:\n")

    for i, cam in enumerate(TOP_10_CAMERAS, 1):
        print(f"{i}. {cam['name']}")
        print(f"   URL: {cam['url'][:80]}...")
        print()

    print("=" * 70)
    print("📝 Next Steps:")
    print("=" * 70)
    print("\n1️⃣  Install Python & Dependencies:")
    print("   pip install -r requirements.txt")
    print("\n2️⃣  Import cameras ke aplikasi:")
    print("   python import_all_banjarkab.py")
    print("\n3️⃣  Atau jalankan aplikasi & tambah manual:")
    print("   python app.py")
    print("   Buka: http://localhost:5000")
    print("\n4️⃣  Atau edit config.py dan copy TOP_10_CAMERAS ke PRESET_CAMERAS")
    print("\n" + "=" * 70)
    print("✅ Data lengkap ada di: banjarkab_cameras.json")
    print("=" * 70)
